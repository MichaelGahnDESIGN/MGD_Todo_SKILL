import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).with_name('skill_update.py')
if not SCRIPT.exists():
    SCRIPT = Path(__file__).resolve().parents[1] / 'skills/skill-update/scripts/skill_update.py'
SPEC = importlib.util.spec_from_file_location('skill_update', SCRIPT)
su = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(su)


class SkillUpdates(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.local = self.root / 'skills' / 'demo'
        self.upstream = self.root / 'upstream'
        for path in (self.local, self.upstream):
            path.mkdir(parents=True)
            (path / 'SKILL.md').write_text('---\nname: demo\ndescription: Test\n---\nTest\n')
            (path / 'reference.txt').write_text('old')
        self.source = {'repo': 'example/demo', 'path': '.', 'ref': 'HEAD'}

    def register(self):
        return su.update_copy(self.local, self.source, self.upstream, 'a' * 40, adopt=True)

    def changed(self):
        self.register()
        (self.upstream / 'reference.txt').write_text('new')

    def test_default_is_read_only_and_compares_references(self):
        self.changed()
        before = su.manifest(self.local)
        self.assertEqual('Update verfügbar', su.update_copy(self.local, self.source, self.upstream, 'b')[0])
        self.assertEqual(before, su.manifest(self.local))

    def test_apply_and_complete_backup(self):
        self.changed()
        (self.local / 'obsolete.txt').write_text('gone upstream')
        # A previously managed file removed upstream must disappear from the active copy.
        state = json.loads((self.local / su.STATE).read_text())
        state['files'] = su.manifest(self.local)
        (self.local / su.STATE).write_text(json.dumps(state))
        result = su.update_copy(self.local, self.source, self.upstream, 'b', apply=True)
        self.assertEqual('aktualisiert', result[0])
        self.assertEqual('new', (self.local / 'reference.txt').read_text())
        self.assertFalse((self.local / 'obsolete.txt').exists())
        backups = list((self.local.parent / '.mgd-skill-backups').iterdir())
        self.assertEqual(1, len(backups))
        self.assertEqual('old', (backups[0] / 'reference.txt').read_text())
        self.assertTrue((backups[0] / 'obsolete.txt').exists())

    def test_local_modification_and_untracked_file_block_apply(self):
        self.changed()
        (self.local / 'notes.txt').write_text('user data')
        self.assertEqual('lokal geändert', su.update_copy(self.local, self.source, self.upstream, 'b', apply=True)[0])
        self.assertTrue((self.local / 'notes.txt').exists())

    def test_unknown_baseline_cannot_be_forced(self):
        (self.upstream / 'reference.txt').write_text('new')
        self.assertEqual('Basis unbekannt', su.update_copy(self.local, self.source, self.upstream, 'b', apply=True, adopt=True)[0])
        self.assertFalse((self.local / su.STATE).exists())

    def test_pins_and_existing_installer(self):
        self.changed()
        self.assertEqual('fixiert', su.update_copy(self.local, self.source, self.upstream, 'b', apply=True, pinned=True)[0])
        (self.local / 'INSTALLATION.json').write_text('{"local_overlay":true}')
        self.assertEqual('geschützt', su.update_copy(self.local, self.source, self.upstream, 'b', apply=True)[0])

    def test_record_pin(self):
        self.changed()
        p = self.local / su.STATE
        data = json.loads(p.read_text()); data['pinned'] = True; p.write_text(json.dumps(data))
        self.assertEqual('fixiert', su.update_copy(self.local, self.source, self.upstream, 'b', apply=True)[0])

    def test_source_conflict(self):
        self.changed()
        other = dict(self.source, repo='other/demo')
        self.assertEqual('Konflikt', su.update_copy(self.local, other, self.upstream, 'b', apply=True)[0])

    def test_git_checkout_is_never_replaced(self):
        (self.local / '.git').mkdir()
        self.assertEqual('geschützt', self.register()[0])

    def test_symlinks_are_inventory_only(self):
        alias = self.local.parent / 'alias'
        alias.symlink_to(self.local, target_is_directory=True)
        self.assertIn(alias, su.inventory([self.local.parent]))
        self.assertIsNotNone(su.protected(alias))
        (self.local / 'link.txt').symlink_to(self.upstream / 'reference.txt')
        with self.assertRaises(ValueError):
            su.manifest(self.local)

    def test_unsafe_registry_paths(self):
        for path in ('../outside', '/absolute', 'folder\\..\\outside'):
            with self.assertRaises(ValueError):
                su.sources({'sources': [dict(self.source, path=path, names=['demo'])]}, self.root / 'missing')

    def test_failed_swap_rolls_back(self):
        self.changed()
        original = Path.rename

        def rename(path, dest):
            if path.name.startswith('.skill-update-'):
                raise OSError('simulated interrupted swap')
            return original(path, dest)

        with patch.object(Path, 'rename', rename), self.assertRaises(OSError):
            su.update_copy(self.local, self.source, self.upstream, 'b', apply=True)
        self.assertEqual('old', (self.local / 'reference.txt').read_text())

    def test_backup_symlink_blocked(self):
        self.changed()
        (self.local.parent / '.mgd-skill-backups').symlink_to(self.upstream, target_is_directory=True)
        with self.assertRaises(ValueError):
            su.update_copy(self.local, self.source, self.upstream, 'b', apply=True)

    def test_existing_lock_blocks_second_writer(self):
        self.changed()
        (self.local.parent / '.mgd-skill-update-demo.lock').write_text('')
        self.assertEqual('gesperrt', su.update_copy(self.local, self.source, self.upstream, 'b', apply=True)[0])
        self.assertEqual('old', (self.local / 'reference.txt').read_text())

    def test_duplicate_different_versions_and_offline(self):
        other = self.local.parent / 'other'
        su.shutil.copytree(self.local, other)
        (other / 'reference.txt').write_text('different')
        args = su.argparse.Namespace(config=None, dir=[str(self.local.parent)], project=[],
                                    offline=True, apply=False, adopt=False)
        with patch.object(su, 'fetch', side_effect=AssertionError('network forbidden')):
            report = su.run(args)
        self.assertIn('abweichende Kopien', report['duplicates'][0]['kind'])
        self.assertEqual(2, len(report['skills']))

    def test_unsafe_upstream_symlink_is_rejected_without_writing(self):
        listing = b'120000 blob ' + b'a' * 40 + b'\tlink\0'
        (self.root / 'fetch').mkdir()
        with patch.object(su, 'git', side_effect=[b'', b'', b'b' * 40, listing]):
            with self.assertRaises(ValueError):
                su.fetch(self.source, self.root / 'fetch')

    def test_upstream_blob_snapshot_preserves_script_mode(self):
        (self.root / 'fetch').mkdir()
        skill = b'---\nname: demo\ndescription: Test\n---\n'
        listing = (b'100644 blob ' + b'a' * 40 + b'\tSKILL.md\0' +
                   b'100755 blob ' + b'b' * 40 + b'\tscripts/check.py\0')
        responses = [b'', b'', b'c' * 40, listing, str(len(skill)).encode(), skill, b'4', b'test']
        with patch.object(su, 'git', side_effect=responses):
            path, commit = su.fetch(self.source, self.root / 'fetch')
        self.assertEqual('demo', su.identity(path))
        self.assertEqual(b'test', (path / 'scripts/check.py').read_bytes())
        self.assertEqual('c' * 40, commit)

    def test_network_failure_is_not_reported_as_current(self):
        config = self.root / 'config.json'
        config.write_text(json.dumps({'sources': [dict(self.source, names=['demo'])]}))
        args = su.argparse.Namespace(config=str(config), dir=[str(self.local.parent)], project=[],
                                    offline=False, apply=True, adopt=False)
        with patch.object(su, 'fetch', side_effect=ValueError('network unavailable')):
            report = su.run(args)
        self.assertEqual('Prüffehler', report['skills'][0]['status'])
        self.assertEqual('old', (self.local / 'reference.txt').read_text())


if __name__ == '__main__':
    unittest.main()
