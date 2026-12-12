#!/usr/bin/env python3
"""Portable skill inventory and conservative, backed-up copy updates (Python 3.9+)."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tempfile

STATE = '.mgd-skill-update.json'
SKIP = {'.git', '.github', 'node_modules', '__pycache__', '.venv', 'uninstalled',
        '.backup-skill-update', '.mgd-skill-backups', 'remote-skills'}
MAX_FILES, MAX_BYTES = 2000, 24 * 1024 * 1024


def manifest(root):
    """Hash the whole skill, including references/scripts and unexpected local files."""
    result, total = {}, 0
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d != '.git')
        for d in dirs:
            if (Path(base) / d).is_symlink():
                raise ValueError('Symlink im Skill: ' + str(Path(base) / d))
        for name in sorted(files):
            p = Path(base) / name
            rel = p.relative_to(root).as_posix()
            if rel == STATE:
                if p.is_symlink():
                    raise ValueError('Statusdatei ist ein Symlink')
                continue
            if p.is_symlink() or not p.is_file():
                raise ValueError('Keine reguläre Datei: ' + str(p))
            total += p.stat().st_size
            if total > MAX_BYTES or len(result) >= MAX_FILES:
                raise ValueError('Größenlimit überschritten')
            result[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return result


def identity(path):
    content = (path / 'SKILL.md').read_text(encoding='utf-8-sig')
    header = content.split('---', 2)
    if len(header) < 3 or header[0].strip():
        raise ValueError('SKILL.md ohne YAML-Frontmatter')
    match = re.search(r'^name:\s*[\'\"]?([a-z0-9][a-z0-9-]*)[\'\"]?\s*$', header[1], re.M)
    if not match:
        raise ValueError('Skill-Name fehlt oder ist ungültig')
    return match[1]


def sources(config, family):
    result = []
    if family.is_file():
        data = json.loads(family.read_text(encoding='utf-8'))
        for row in data['repos']:
            result.append({'repo': data['owner'] + '/' + row['repo'],
                           'path': row.get('skill_path', 'dev' if row['repo'] == 'MGD_DEV_SKILL' else '.'),
                           'names': row['lokal'], 'ref': 'HEAD'})
    result.append({'repo': 'MichaelGahnDESIGN/MGD-Plattform-Builder',
                   'path': 'platform', 'names': ['platform', 'mgd-platform'], 'ref': 'HEAD'})
    for item in config.get('sources', []):
        result = [s for s in result if (s['repo'], s['path']) != (item['repo'], item.get('path', '.'))]
        result.append(dict(item, path=item.get('path', '.'), ref=item.get('ref', 'HEAD')))
    for item in result:
        if not isinstance(item.get('names'), list) or not all(isinstance(n, str) for n in item['names']):
            raise ValueError('names muss eine Liste von Skill-Namen sein')
        if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', item['repo']):
            raise ValueError('Ungültiges GitHub-Repository')
        p = PurePosixPath(item['path'])
        if p.is_absolute() or '..' in p.parts or '\\' in item['path']:
            raise ValueError('Ungültiger Quellpfad')
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_./-]*', item['ref']):
            raise ValueError('Ungültiger Git-Ref')
    return result


def git(*args, cwd=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_TERMINAL_PROMPT='0', GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull,
               NoDefaultCurrentDirectoryInExePath='1')
    call = subprocess.run(['git', '-c', 'core.hooksPath=' + os.devnull,
                           '-c', 'protocol.file.allow=never', *args], cwd=cwd,
                          env=env, capture_output=True, timeout=60)
    if call.returncode:
        raise ValueError('Git-Abfrage fehlgeschlagen (Quelle/Netzwerk/Zugriff prüfen)')
    return call.stdout


def fetch(source, temp):
    """Read blobs without checkout, hooks, LFS filters or executing upstream code."""
    repo = temp / 'git'
    repo.mkdir()
    git('init', '-q', cwd=repo)
    git('fetch', '-q', '--depth=1', '--no-tags',
        'https://github.com/' + source['repo'] + '.git', source['ref'], cwd=repo)
    commit = git('rev-parse', 'FETCH_HEAD^{commit}', cwd=repo).decode().strip()
    spec = commit + (':' + source['path'] if source['path'] != '.' else '')
    listing = git('ls-tree', '-r', '-z', spec, cwd=repo)
    dest, total, count = temp / 'snapshot', 0, 0
    dest.mkdir()
    for record in listing.split(b'\0'):
        if not record:
            continue
        meta, rawpath = record.split(b'\t', 1)
        mode, kind, oid = meta.split()
        rel = rawpath.decode('utf-8')
        parts = PurePosixPath(rel).parts
        if (mode not in (b'100644', b'100755') or kind != b'blob' or
                not parts or PurePosixPath(rel).is_absolute() or
                any(p in ('.', '..', '.git') for p in parts) or '\\' in rel or
                ':' in rel or any(ord(c) < 32 for c in rel)):
            raise ValueError('Unsicherer Quellpfad oder nicht reguläre Datei')
        if rel == STATE:
            raise ValueError('Quelle darf keine lokale Statusdatei enthalten')
        size = int(git('cat-file', '-s', oid.decode(), cwd=repo))
        total, count = total + size, count + 1
        if total > MAX_BYTES or count > MAX_FILES:
            raise ValueError('Quelle überschreitet Größenlimit')
        content = git('cat-file', 'blob', oid.decode(), cwd=repo)
        p = dest / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(content)
        p.chmod(0o755 if mode == b'100755' else 0o644)
    identity(dest)
    return dest, commit


def inventory(roots):
    items, seen = [], set()
    for root in roots:
        if not root.is_dir():
            continue
        for base, dirs, files in os.walk(root, followlinks=False):
            path = Path(base)
            # Inspect directory links, but never recurse or mutate their targets.
            for name in list(dirs):
                link = path / name
                if link.is_symlink() and (link / 'SKILL.md').is_file():
                    if str(link) not in seen:
                        seen.add(str(link)); items.append(link)
            dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith(('.backup-', '.skill-update-'))
                             and not (path / d).is_symlink()
                             and len((path / d).relative_to(root).parts) <= 8)
            if 'SKILL.md' in files and str(path) not in seen:
                seen.add(str(path)); items.append(path)
    return items


def protected(path):
    if path.resolve() != path.absolute():
        return 'Symlink/umgeleiteter Pfad: nur prüfen'
    for p in (path, *path.parents):
        if (p / '.git').exists():
            return 'Git-Checkout: über Git mit sauberem Arbeitsbaum und --ff-only aktualisieren'
        if p.name in {'remote-skills', 'plugins', '.system'}:
            return 'Von einem Skill-/Plugin-Manager verwaltet: dessen Updateweg verwenden'
    installation = path / 'INSTALLATION.json'
    if installation.exists():
        return 'INSTALLATION.json vorhanden: bestehender Installer/Projekt-Pin hat Vorrang'
    return None


def record(source, commit, files, pinned=False):
    return {'schema': 1, 'source': {'repo': source['repo'], 'path': source['path']},
            'commit': commit, 'files': files, 'pinned': pinned}


def update_copy(path, source, upstream, commit, apply=False, adopt=False, pinned=False):
    if not (apply or adopt) or protected(path):
        return _update_copy(path, source, upstream, commit, apply, adopt, pinned)
    lock = path.parent / ('.mgd-skill-update-' + path.name + '.lock')
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        return 'gesperrt', 'Anderer Update-Lauf oder verwaiste Sperre; Installation unverändert'
    try:
        os.close(fd)
        return _update_copy(path, source, upstream, commit, apply, adopt, pinned)
    finally:
        lock.unlink()


def _update_copy(path, source, upstream, commit, apply=False, adopt=False, pinned=False):
    reason = protected(path)
    if reason:
        return 'geschützt', reason
    before = manifest(path)
    fresh = manifest(upstream)
    if identity(path) != identity(upstream):
        return 'Konflikt', 'Upstream hat einen anderen Skill-Namen'
    statepath = path / STATE
    state = json.loads(statepath.read_text(encoding='utf-8')) if statepath.exists() else None
    if state is not None and not isinstance(state, dict):
        raise ValueError('Ungültige lokale Statusdatei')
    if pinned or (state and state.get('pinned')):
        return 'fixiert', 'Projektversion bleibt unverändert'
    origin = {'repo': source['repo'], 'path': source['path']}
    if state and (state.get('schema') != 1 or state.get('source') != origin):
        return 'Konflikt', 'Herkunft oder Statusformat stimmt nicht überein'
    if state and state.get('files') != before:
        return 'lokal geändert', 'Dateien weichen von der erfassten Basis ab; nichts überschreiben'
    if before == fresh:
        if adopt and not state:
            statepath.write_text(json.dumps(record(source, commit, fresh), indent=2) + '\n', encoding='utf-8')
            return 'registriert', commit
        return 'aktuell', commit
    if not state:
        return 'Basis unbekannt', 'Erst mit nachweislich passendem Quellstand registrieren; kein --force'
    if not apply:
        return 'Update verfügbar', commit
    # Sibling staging, same-volume rename and rollback; preserve the complete old copy.
    backupbase = path.parent / '.mgd-skill-backups'
    if backupbase.is_symlink():
        raise ValueError('Backup-Verzeichnis ist ein Symlink')
    backupbase.mkdir(exist_ok=True)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    backup = backupbase / (path.name + '-' + stamp)
    staging = Path(tempfile.mkdtemp(prefix='.skill-update-', dir=path.parent))
    moved = False
    try:
        shutil.copytree(upstream, staging, dirs_exist_ok=True)
        (staging / STATE).write_text(json.dumps(record(source, commit, fresh), indent=2) + '\n', encoding='utf-8')
        if manifest(path) != before or (statepath.exists() and json.loads(statepath.read_text(encoding='utf-8')) != state):
            raise ValueError('Installation während der Prüfung geändert')
        path.rename(backup)
        moved = True
        staging.rename(path)
    except Exception:
        if moved and not path.exists():
            backup.rename(path)
        raise
    finally:
        if staging.exists():
            shutil.rmtree(staging)
    return 'aktualisiert', 'Commit ' + commit + '; Sicherung: ' + str(backup)


def run(args):
    config = json.loads(Path(args.config).expanduser().read_text(encoding='utf-8')) if args.config else {}
    family = Path(__file__).resolve().parents[2] / 'repo-update' / 'family.json'
    registry = sources(config, family)
    home = Path.home()
    default = [home / '.claude/skills',
               Path(os.environ.get('CODEX_HOME', str(home / '.codex'))).expanduser() / 'skills',
               home / '.agents/skills']
    roots = [Path(p).expanduser().absolute() for p in (args.dir or config.get('roots', default))]
    for project in args.project + config.get('projects', []):
        for directory in ('.claude', '.codex', '.agents'):
            roots.append(Path(project).expanduser().absolute() / directory / 'skills')
    pins = {str(Path(p).expanduser().absolute()) for p in config.get('pinned_paths', [])}
    results, groups, cache = [], {}, {}
    with tempfile.TemporaryDirectory(prefix='mgd-skill-update-') as td:
        for path in inventory(roots):
            row = {'path': str(path), 'realpath': str(path.resolve())}
            try:
                name = identity(path)
                row['name'] = name
                hashes = manifest(path)
                groups.setdefault(name, []).append((row, hashes))
                matches = [s for s in registry if name in s['names'] or path.name in s['names']]
                if len(matches) != 1:
                    row.update(status='Quelle unbekannt' if not matches else 'Quellkonflikt',
                               detail='Quelle in der Konfiguration eindeutig zuordnen')
                elif args.offline:
                    row.update(status='offline erfasst', detail=protected(path) or 'Upstream nicht geprüft')
                else:
                    source = matches[0]
                    key = (source['repo'], source['path'], source['ref'])
                    if key not in cache:
                        tmp = Path(td) / str(len(cache)); tmp.mkdir()
                        try:
                            cache[key] = fetch(source, tmp)
                        except (ValueError, OSError, subprocess.SubprocessError) as error:
                            cache[key] = error
                    if isinstance(cache[key], Exception):
                        raise ValueError(str(cache[key]))
                    upstream, commit = cache[key]
                    status, detail = update_copy(path, source, upstream, commit,
                                                 args.apply, args.adopt, str(path) in pins)
                    row.update(status=status, detail=detail, repo=source['repo'], commit=commit)
                    if status == 'aktualisiert':
                        groups[name][-1] = (row, manifest(path))
            except (ValueError, OSError, subprocess.SubprocessError) as error:
                row.update(status='Prüffehler', detail=str(error))
            results.append(row)
    duplicates = []
    for name, members in groups.items():
        if len(members) > 1:
            physical = {r['realpath'] for r, _ in members}
            duplicates.append({'name': name,
                               'kind': 'Verweise auf dieselbe Installation' if len(physical) == 1 else
                               'identische Kopien' if all(members[0][1] == m[1] for m in members) else
                               'abweichende Kopien: Version/Herkunft/Scope prüfen',
                               'paths': [r['path'] for r, _ in members]})
    return {'schema': 1, 'roots': [str(p) for p in roots], 'skills': results,
            'duplicates': duplicates,
            'manager_review': 'ECC und andere Plugins separat mit dem installierenden Manager prüfen; '
                              'Caches sind kein Nachweis aktiver Plugins. Keine automatische Löschung. '
                              'Neue Sitzung bzw. dokumentierten Reload der jeweiligen Anwendung nutzen.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true', help='nur unveränderte registrierte Kopien aktualisieren')
    parser.add_argument('--adopt', action='store_true', help='exakt passende Kopien registrieren (schreibt Statusdatei)')
    parser.add_argument('--offline', action='store_true', help='nur lokales Inventar, kein Netzwerk')
    parser.add_argument('--dir', action='append', default=[], help='Skill-Suchordner, mehrfach möglich')
    parser.add_argument('--project', action='append', default=[], help='Projektwurzel, mehrfach möglich')
    parser.add_argument('--config', help='JSON-Konfiguration: roots, projects, sources, pinned_paths')
    parser.add_argument('--json', action='store_true', help='JSON-Bericht auf stdout')
    args = parser.parse_args()
    if args.offline and (args.apply or args.adopt):
        parser.error('--offline kann nicht mit Schreiboptionen kombiniert werden')
    try:
        report = run(args)
    except (ValueError, OSError, KeyError) as error:
        parser.exit(2, 'Konfigurationsfehler: ' + str(error) + '\n')
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for item in report['skills']:
            print(item['path'] + ': ' + item['status'] + ' | ' + item['detail'])
        for duplicate in report['duplicates']:
            print(duplicate['name'] + ': ' + duplicate['kind'] + ' | ' + ', '.join(duplicate['paths']))
        print(report['manager_review'])
    return 2 if any(s['status'] == 'Prüffehler' for s in report['skills']) else 0


if __name__ == '__main__':
    raise SystemExit(main())
