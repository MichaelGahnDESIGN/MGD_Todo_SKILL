# Skills auf mehreren Rechnern aktuell halten

`/skill-update` ist der gemeinsame Einstieg für Claude Code, Codex und andere lokale Agenten mit Dateisystem- und Terminalzugriff. Er prüft globale Installationen und ausdrücklich angegebene Projekte. Er ersetzt keine Paket- oder Pluginverwaltung. Ein normaler ChatGPT-Webchat kann Deinen Mac oder PC damit nicht automatisch durchsuchen.

## Schnellstart

Im lokalen Checkout von **MGD_Todo_SKILL** ausführen. Voraussetzung: Python 3.9 oder neuer, für Online-Abfragen zusätzlich Git auf dem PATH. Unter Windows gegebenenfalls `py -3` statt `python3` verwenden. Das Skript benötigt weder `gh` noch `rsync`.

```bash
# Erst nur lokal erfassen, ohne Netzwerk und ohne Änderungen:
python3 skills/skill-update/scripts/skill_update.py --offline

# Aktuelle Quellen prüfen, einschließlich dieses Projekts:
python3 skills/skill-update/scripts/skill_update.py --project "/Pfad/zum/Projekt"

# Weitere Skill-Orte ausdrücklich angeben, mehrfach möglich:
python3 skills/skill-update/scripts/skill_update.py --dir "/Pfad/zu/skills" --project "/Pfad/zum/Projekt"

# Exakt mit dem gewählten Quellstand übereinstimmende Kopien registrieren:
python3 skills/skill-update/scripts/skill_update.py --adopt

# Später nur unveränderte registrierte Kopien aktualisieren:
python3 skills/skill-update/scripts/skill_update.py --apply --project "/Pfad/zum/Projekt"
```

Ohne `--dir` werden `~/.claude/skills`, `~/.codex/skills` (beziehungsweise `CODEX_HOME/skills`) und `~/.agents/skills` geprüft. Mit `--dir` gelten die angegebenen Suchordner anstelle dieser Standardliste. Pro `--project` kommen die drei entsprechenden Projektordner hinzu. Es gibt keine ungefragte Suche über die gesamte Festplatte. Weitere Programme lassen sich über ihre tatsächlichen Skill-Verzeichnisse aufnehmen.

Ohne `--apply` oder `--adopt` schreibt das Skript keine Installationsdateien. Online-Abfragen nutzen vorübergehende Git-Objekte, führen aber keinen Quellcode, Installer oder Hook aus. Nur die tatsächlich gefundenen, eindeutig zugeordneten Skills werden mit GitHub abgeglichen. Der Git-Zugriff ist nicht interaktiv und lädt keine globale Git-Konfiguration; private Quellen mit besonderen Credential-Helpern brauchen ihren eigenen Updateweg.

## Was wird erkannt?

Der Vergleich umfasst alle Dateien einer Skill-Kopie, einschließlich Skripten, Vorlagen und Referenzen. Gleiche Skill-Namen werden als identische Kopien, abweichende Kopien oder Verweise auf dieselbe physische Installation ausgegeben. Ein gleicher Name beweist noch keine gleiche Herkunft. Gleiche Kopien in verschiedenen Agenten oder Projekten können beabsichtigt sein.

Symlinks werden erfasst und bleiben unverändert. Backup-, deaktivierte und typische Cache-Ordner werden übersprungen; die Suche ist auf acht Unterordnerebenen begrenzt. Ein von ChatGPT verwalteter `remote-skills`-Checkout und Plugin-Caches gehören zum jeweiligen Manager. Der Bericht ist ein Inventar der angegebenen Suchorte, kein Beweis, welche Kopie ein laufender Agent tatsächlich geladen hat.

Mit `--json` wird der Bericht auf stdout als JSON ausgegeben. Er enthält lokale Pfade und gehört in einen privaten Bericht, nicht ungeprüft in ein öffentliches Repository. Exit-Code 2 meldet einen Prüf- oder Konfigurationsfehler; 0 bedeutet abgeschlossene Prüfung, nicht automatisch, dass alles aktuell ist.

## Sichere Registrierung und Updates

Eine bisher unbekannte Kopie erhält nur dann mit `--adopt` eine lokale `.mgd-skill-update.json`, wenn ihr kompletter Inhalt exakt zum ausgewählten Upstream-Stand passt. Die Datei enthält Quelle, Commit und Dateiprüfsummen. Eine abweichende alte Kopie wird nicht einfach als unverändert angenommen.

Für eine alte Kopie zunächst den belegten ursprünglichen Tag oder Commit in einer eigenen Quellenkonfiguration auswählen und damit registrieren. Danach den gewünschten Ziel-Ref einstellen und erneut prüfen. Ist die ursprüngliche Basis unbekannt, muss der Agent Unterschiede inhaltlich prüfen und Anpassungen in eine neue getrennte Installation übernehmen. Es gibt kein `--force`.

Bei `--apply` wird nur eine unveränderte registrierte Kopie ersetzt. Die vollständige bisherige Installation landet unter `<Skill-Suchordner>/.mgd-skill-backups/<Name>-<UTC-Zeit>/`. Die neue Kopie wird zuerst daneben aufgebaut, dann umbenannt. Schlägt das Einsetzen fehl, wird die alte Kopie zurückgesetzt. Eine Sperrdatei verhindert zwei gleichzeitige Schreiber. Nach einem Prozessabbruch eine verbleibende Sperre erst nach Prüfung laufender Prozesse entfernen. Für die Wiederherstellung den Agenten beauftragen, die aktive Kopie beiseitezulegen und die passende Sicherung zurückzusetzen.

Lokale Änderungen, unbekannte Herkunft, Symlinks, bestehende `INSTALLATION.json`, Projekt-Pins und Git-Checkouts werden nicht überschrieben. Bei Git-Checkouts soll der Agent Herkunft, Branch, Tracking-Branch, Status und vorhandene Hooks prüfen, einen Rückfallpunkt sichern und nur einen erlaubten Fast-Forward ausführen. Änderungen im Arbeitsbaum oder divergierende Branches zuerst klären, niemals automatisch resetten oder mit Gewalt überschreiben. Ein vom Plattform-Builder verwalteter Begleiter behält dessen Installer und Versionsnachweis.

## Eigene Quellen und Projekt-Pins

Beispiel für eine **lokale** Konfiguration. Pfade an den eigenen Rechner anpassen. `repo` ist immer ein GitHub-Repository, `path` der tatsächliche Skill-Unterordner, `names` sind Frontmatter-Namen beziehungsweise Installationsordner. Die bekannte MGD-Familie wird aus `skills/repo-update/family.json` geladen; Dev wird aus `dev/`, Platform aus `platform/` bezogen. Zusätzliche Skills und Drittanbieter lassen sich explizit ergänzen.

```json
{
  "projects": ["/Pfad/zu/Projekt-A", "/Pfad/zu/Projekt-B"],
  "pinned_paths": ["/Pfad/zu/Projekt-A/.agents/skills/platform"],
  "sources": [
    {
      "repo": "MichaelGahnDESIGN/MGD_DEV_SKILL",
      "path": "dev",
      "names": ["dev", "mgd-dev"],
      "ref": "HEAD"
    },
    {
      "repo": "ANBIETER/REPOSITORY",
      "path": "skills/BEISPIEL",
      "names": ["BEISPIEL"],
      "ref": "v1.0.0"
    }
  ]
}
```

Den Platzhalter für die Drittanbieterquelle ersetzen oder entfernen. Ein Ref darf ein vorhandener Branch, Tag oder Commit sein. `HEAD` bezeichnet den aktuellen Standardbranch und kann unveröffentlichte Änderungen enthalten; für reproduzierbare Projekte einen geprüften Tag oder Commit wählen. `pinned_paths` und `"pinned": true` in der lokalen Statusdatei sperren Updates. Fremde Lock-Dateien werden nicht automatisch interpretiert: Projekt-Pins beim ersten Inventar erfassen und in die Konfiguration übernehmen.

```bash
python3 skills/skill-update/scripts/skill_update.py --config "/Pfad/zu/skill-update.json" --json
```

## ECC und andere Drittanbieter

[ECC](https://github.com/affaan-m/ECC) wird als ergänzender Werkzeugkasten für Planung, Tests, Debugging, Security-Review und überprüfbare Ergebnisse genutzt. Dev, Platform und WordPress/Divi bleiben für ihren jeweiligen Arbeitsablauf verantwortlich. Nur die zur Aufgabe passenden ECC-Komponenten laden. Projektregeln und aktuelle Herstellerdokumentation behalten Vorrang.

Vor Installation oder Update erfasst der Agent den tatsächlichen Anbieter, Agenten, Scope, Installationsweg, Version und vorhandene Anpassungen. ECC Core nur einmal je beabsichtigtem Agenten/Scope verwalten. Keine native Plugin-Installation mit einer vollständigen manuellen ECC-Kopie überlagern. Globale und projektbezogene Installationen sind nicht pauschal Fehler.

Für ein bereits nativ installiertes **Codex**-Plugin nennt die offizielle ECC-Dokumentation aktuell:

```bash
codex plugin list --json
codex plugin marketplace upgrade ecc
codex plugin add ecc@ecc
```

Die beiden letzten Befehle ändern die Installation und gehören nur zu einem beauftragten Update. Vor Ausführung Syntax und Unterstützung der installierten Codex-Version prüfen. Bei **Claude Code** den vorhandenen Plugin-/Marketplace-Updateweg und Scope verwenden und danach die aktivierte Version kontrollieren. Für andere von ECC unterstützte Agenten den dokumentierten ECC-Adapter nutzen. Die aktuelle [offizielle Anleitung](https://github.com/affaan-m/ECC#readme) ist maßgeblich; veraltete, früher hart eingetragene npm-Versionen nicht ungeprüft erneut installieren.

Das Python-Skript aktualisiert native Plugins nicht und wertet Cache-Dateien nicht als Aktivierungsnachweis. ECC-, Superpowers- und Hallmark-Updates erfolgen mit ihrem tatsächlichen Installationsmanager. Keine neuen Hooks, MCP-Verbindungen, kostenpflichtigen Dienste oder Vertrauensfreigaben allein wegen eines Skill-Updates aktivieren.

## Doppelte Skills bereinigen

Der Agent prüft zuerst Herkunft, Inhalt, Scope und die Ladepriorität des jeweiligen Programms. Bei unabhängigen Agenten können getrennte identische Kopien sinnvoll sein. Bei unbeabsichtigter Überschneidung eine kanonische Installation festlegen und den überzähligen Eintrag über den zuständigen Manager deaktivieren beziehungsweise mit Rückfallmöglichkeit aus dem aktiven Skill-Verzeichnis verschieben. Nicht einfach nach Namen löschen. Bei abweichenden Kopien zunächst Anpassungen zusammenführen. Diese Bereinigung wird bewusst nicht vom Kopien-Updater automatisch ausgeführt.

Nach einem Update die vom Agenten unterstützte Neuladung verwenden oder eine neue Sitzung öffnen. Bereits laufende Unterhaltungen können den alten Skilltext im Kontext behalten.

## Beispielauftrag für einen lokalen Agenten

> Prüfe mit /skill-update meine globalen Skill-Ordner und die Projekte unter [konkrete Pfade]. Aktualisiere unveränderte, nicht fixierte Installationen mit Sicherung. Nutze bei ECC und anderen Plugins den vorhandenen offiziellen Manager. Prüfe doppelte und abweichende Kopien anhand ihrer Herkunft und Ladepriorität und bereinige bestätigte Überschneidungen mit Rückfallmöglichkeit. Erhalte lokale Anpassungen und Projekt-Pins. Melde Quelle, alten und neuen Stand, Sicherung und verbleibende Konflikte. Behaupte keine Prüfung außerhalb der tatsächlich erreichbaren Suchorte.

Die Prüfung wurde automatisiert mit temporären Testinstallationen erprobt, einschließlich lokaler Änderungen, Pins, Dubletten, Symlinks und eines fehlgeschlagenen Dateitauschs. Ein realer vollständiger Scan Deines Mac oder PC wird dadurch nicht ersetzt.

Die automatisierten Tests liefen unter Linux. Ein echter Installations- und Updateversuch auf macOS oder Windows sowie mit nativen ECC-Managern steht noch aus.
