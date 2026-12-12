---
name: skill-update
description: Prüfe und aktualisiere globale und projektbezogene MGD- und Drittanbieter-Skills, ECC-Plugins und lokale Skill-Kopien. Erkenne Dubletten, Versionskonflikte, lokale Anpassungen und Projekt-Pins. Für /skill-update und Skill-Updater-Aufträge.
---

# /skill-update

Arbeite im tatsächlich erreichbaren Dateisystem. Ohne lokalen Agenten-/Terminalzugriff keinen Scan des Nutzerrechners behaupten. Den vollständigen Ablauf in [docs/skill-update.md](../../docs/skill-update.md) lesen.

## Ablauf

1. Tatsächliche Agenten, Skill-Orte, gewünschte Projekte und installierende Manager erfassen. Vorhandene Projekt-Pins, Lock-Dateien, `INSTALLATION.json` und Anpassungen prüfen. Projekt-Pins in der lokalen Updater-Konfiguration hinterlegen; fremde Lock-Dateien interpretiert das Skript nicht automatisch. Keine Festplattenvollsuche.
2. Inventar und Dublettenprüfung ohne Änderungen: `python3 skills/skill-update/scripts/skill_update.py --offline --project "<Projekt>"`. Ohne `--dir` gelten die globalen Standardorte. Weitere Suchorte/Projekte explizit mit `--dir`/`--project` hinzufügen; `--dir` ersetzt die Standardliste.
3. Online-Abgleich ohne Schreiboptionen. Vollständigen Inhalt, Quelle, Ref/Commit und Status auswerten. Unbekannte Quellen ausdrücklich konfigurieren, keine Herkunft aus gleichem Namen ableiten. Bei fehlgeschlagener Abfrage nicht „aktuell“ melden.
4. Bei einem beauftragten Update unveränderte registrierte Kopien mit `--apply` aktualisieren. `--adopt` schreibt eine Basis nur bei vollständiger Übereinstimmung zum gewählten Quellstand. Unbekannte alte Basis oder lokale Änderungen inhaltlich prüfen, nicht erzwingen. Es gibt kein `--force`. Neue Statusdateien/Backups privat behandeln.
5. Git-Checkouts über Git aktualisieren: Herkunft/Tracking-Branch und sauberen Arbeitsbaum prüfen, Rückfallpunkt sichern, nur Fast-Forward. Bei Konflikten Anpassungen erhalten. Native ECC-/Superpowers-/Hallmark-Installationen über ihren tatsächlichen Manager und Scope aktualisieren, nie Plugin-Caches direkt überschreiben. Aktuelle offizielle Anleitung prüfen. Keine doppelte Vollinstallation oder neue Hooks/MCP-/Vertrauensfreigaben allein wegen des Updates.
6. Dubletten nach Herkunft, Scope und realem Pfad beurteilen. Getrennte Agenten-/Projektkopien können beabsichtigt sein. Bestätigte überzählige Einträge nur mit Rückfallmöglichkeit aus dem aktiven Suchpfad nehmen oder über den Manager deaktivieren. Niemals pauschal nach Namen löschen. Der Python-Updater meldet Dubletten, bereinigt sie nicht automatisch.
7. Zielstand und betroffene Funktionen kontrollieren, erneut inventarisieren. Kurz berichten: Suchorte, Änderungen, alte/neue Version oder Commit, Sicherung und verbleibende Konflikte. Falls laufende Sitzungen alten Skilltext halten, dokumentierten Reload oder neue Sitzung nutzen.

Die bekannten MGD-Quellen stehen in `skills/repo-update/family.json`; Dev liegt in `dev/`, Platform in `platform/`. Weitere Quellen lassen sich konfigurieren. Der Python-Updater benötigt Python 3.9+ und für Online-Abfragen Git; kein `gh`, kein `rsync`. Ohne Schreiboptionen werden Installationen nicht verändert.
