<!-- MGD-HEADER -->
<p align="center"><a href="https://Michael-Gahn.de"><img src="assets/mgd-logo.png" alt="Michael Gahn DESIGN" width="48"></a></p>

<p align="center"><img src="assets/banner.svg" alt="MGD Todo" width="100%"></p>

<p align="center">
  <img alt="Lizenz" src="https://img.shields.io/github/license/MichaelGahnDESIGN/MGD_Todo_SKILL?label=Lizenz">
  <a href="https://github.com/MichaelGahnDESIGN/MGD_Todo_SKILL/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/MichaelGahnDESIGN/MGD_Todo_SKILL?label=Release"></a>
  <img alt="Sprache" src="https://img.shields.io/badge/Sprache-HTML-2f6fed">
  <a href="https://Michael-Gahn.de"><img alt="by Michael Gahn DESIGN" src="https://img.shields.io/badge/by-Michael%20Gahn%20DESIGN-cd1616"></a>
</p>
<!-- /MGD-HEADER -->

# 🗂️ MGD ToDo SKILL

**Eine Aufgabenliste, die sich selbst pflegt. Dazu ein Message-Board für alle deine KI-Threads, Wissenspflege und Updates auf Knopfdruck.**
Für Claude Code und ChatGPT Codex. Aufgaben und Board funktionieren ohne Datenbank, Server oder Internet-Dienste. Online-Updates fragen die hinterlegten GitHub-Quellen ab.

<p align="center">
  <b>/todo</b> · <b>/board</b> · <b>/wissen</b> · <b>/fragenkatalog</b> · <b>/prozesse</b> · <b>/skill-update</b> · <b>/MGD-update</b>
</p>

> [!TIP]
> **Neu in 1.6.0:** `/board` (Message-Board und Dashboard), `/fragenkatalog`, `/prozesse` und neun Update-Befehle. Alles in einem Skill.

---

## ✨ Was kann der Skill?

| | Befehl | Was passiert |
|---|---|---|
| ✅ | `/todo` | Alle Aufgaben in **einer** HTML-Datei: sortierbar, durchsuchbar, mit Kategorien. Nichts wird gelöscht, nur auf „erledigt" gesetzt. |
| 📊 | `/board` | **Message-Board und Dashboard.** Mehrere KI-Threads schreiben in ein gemeinsames Protokoll. Du siehst alles auf einer Seite mit Ampeln. |
| 🧠 | `/wissen` | Zieht TODO, Wissensgraph und Living Documentation nach einem Arbeitsblock nach. |
| 👀 | `/wissen-ansehen` | Öffnet die vorhandene Projektdokumentation, ohne etwas zu ändern. |
| ❓ | `/fragenkatalog` | Durchsuchbarer Fragenkatalog mit KI-Antworten aus Experten-Sicht und Feld für deine eigene Antwort. |
| 🔧 | `/prozesse` | Prüft Hintergrundprozesse: Was läuft wirklich, was ist eine Karteileiche? |

### 🔄 Die Update-Befehle

| Befehl | Was passiert |
|---|---|
| `/dashboard-update` | Dashboard neu erzeugen und öffnen |
| `/messageboard-update` | Neue Chat-Meldungen lesen, Status nachziehen, Dashboard erneuern |
| `/wissen-update` | `/wissen` und danach Dashboard |
| `/todo-update` | TODO-Datei aktualisieren (Erledigtes schließen, Neues eintragen) |
| `/living-doku-update` | Living Documentation aktualisieren |
| `/skill-update` | Globale und projektbezogene Skills prüfen, Dubletten erkennen, unveränderte registrierte Kopien mit Sicherung aktualisieren |
| `/repo-update` (= `/github-update`) | README, Wiki, Skill-Empfehlungen, neue Release-Version und bei Bedarf ZIP-Paket |
| `/repo-check` | Repo prüfen: README, Lizenz, Impressum, Links |
| `/related-update` | „Skill-Empfehlungen" in allen MGD-Repos gleich halten |
| `/MGD-update` | **Alles in beide Richtungen:** GitHub → lokal und lokal → GitHub |

---

## 🚀 In 3 Schritten starten

1. **Skill installieren** (Claude Code):
   ```bash
   git clone https://github.com/MichaelGahnDESIGN/MGD_Todo_SKILL.git ~/.claude/skills/todo
   ```
   Für Codex: in `~/.codex/skills/todo` ablegen.
2. **Befehl eingeben:** `/todo` und sagen, wo die Datei liegen soll, z. B. `TODO/TODO.html`.
3. **Aufgabe hinzufügen:** `/todo add "Erste Aufgabe"`. Fertig.

Für das Message-Board: `/board` eingeben. Die genaue Anleitung steht in [docs/board.md](docs/board.md).

---

## 📊 Das Message-Board in einem Satz

Arbeiten viele KI-Threads gleichzeitig, schreiben sie in **ein gemeinsames Protokoll**. Das Dashboard macht daraus eine Seite mit **Fortschrittsbalken, Thread-Ampeln, offenen Fragen an dich und den letzten Nachrichten**. Nur lesend, offline, ohne Fremdbibliothek. Mit `/board live` erneuert es sich alle 5 Minuten, ohne Tokens.

---

## 📚 Dokumentation

- [Einsteiger-Anleitung zu /todo](docs/anleitung.md): alles Schritt für Schritt
- [Board und Dashboard](docs/board.md)
- [Skill-Updater, Projektkopien und ECC](docs/skill-update.md)
- [Wissenspflege mit /wissen](docs/wissen.md)
- [Projektdokumentation und Links](docs/project-documentation.md)
- [Fragenkatalog](docs/fragenkatalog/Home.md)
- [Wiki auf GitHub](https://github.com/MichaelGahnDESIGN/MGD_Todo_SKILL/wiki)
- [Änderungen (CHANGELOG)](CHANGELOG.md)

## 🛡️ Sicherheit

- Keine Passwörter, Tokens oder personenbezogenen Daten in Aufgaben oder im Chat-Protokoll.
- Aufgaben werden **nie gelöscht**, nur als erledigt markiert.
- Aufgaben und Board funktionieren offline, ohne CDN oder Tracking. Online-Updates benötigen Zugriff auf die angegebenen GitHub-Quellen.
- Skill-Updates sichern vor dem Ersetzen und schützen lokale Anpassungen, unbekannte Herkunft und Projekt-Pins.

## 🔄 Skills und ECC aktuell halten

`/skill-update` aus [MGD Todo](https://github.com/MichaelGahnDESIGN/MGD_Todo_SKILL) prüft globale Skill-Ordner und ausdrücklich ausgewählte Projekte. Er erkennt identische oder abweichende Kopien und schützt lokale Anpassungen sowie festgelegte Projektversionen. Unveränderte registrierte Kopien lassen sich mit Sicherung aktualisieren. Git-Checkouts und native Plugins wie ECC bleiben bei ihrem eigenen Updateverfahren.

ECC Core ergänzt Planung, Tests, Fehlersuche und Security-Review. Vor Einrichtung und Updates Agent, Scope und vorhandenen Manager prüfen; keine native Plugin-Installation mit einer vollständigen manuellen Kopie überlagern. Laufende Sitzungen können alte Anweisungen behalten. Ein normaler Webchat ohne lokalen Zugriff kann Deinen Rechner nicht durchsuchen.

[Anleitung, Konfiguration, Dublettenprüfung und ECC-Updates](https://github.com/MichaelGahnDESIGN/MGD_Todo_SKILL/blob/main/docs/skill-update.md)

<!-- MGD-RELATED:START -->
## Skill-Empfehlungen

Passt gut dazu:

| Skill | Befehl | Wofür |
|---|---|---|
| [MGD_Living-Documentation](https://github.com/MichaelGahnDESIGN/MGD_Living-Documentation) | `/doku` | Lebendige Dokumentation: keine Entscheidung geht verloren |
| [MGD_DEV_SKILL](https://github.com/MichaelGahnDESIGN/MGD_DEV_SKILL) | `/dev` | Release, Sync, Backup, Cleanup, Tests und Wissensdokumentation |
| [MGD_AI-Thread](https://github.com/MichaelGahnDESIGN/MGD_AI-Thread) | `/thread` | Ehrliche Übergabe, bevor das Kontextfenster voll ist |
| [MGD_Autopilot_SKILL](https://github.com/MichaelGahnDESIGN/MGD_Autopilot_SKILL) | `/autopilot` | Projektziele sicher unbeaufsichtigt abarbeiten |
| [MGD_ProjectClean_SKILL](https://github.com/MichaelGahnDESIGN/MGD_ProjectClean_SKILL) | `/projectclean` | Abschluss und Aufräumen: Version, Tests, Commit, Doku, Backup |

## Verwandte MGD Projekte

<details><summary>Alle MGD-Skills und Werkzeuge anzeigen</summary>

| Projekt | Befehl | Wofür |
|---|---|---|
| [MGD_DEV_SKILL](https://github.com/MichaelGahnDESIGN/MGD_DEV_SKILL) | `/dev` | Release, Sync, Backup, Cleanup, Tests und Wissensdokumentation |
| [MGD_Autopilot_SKILL](https://github.com/MichaelGahnDESIGN/MGD_Autopilot_SKILL) | `/autopilot` | Projektziele sicher unbeaufsichtigt abarbeiten |
| [MGD_Backup_SKILL](https://github.com/MichaelGahnDESIGN/MGD_Backup_SKILL) | `/backup` | Backups lokal, NAS und Cloud mit Prüfsummen |
| [MGD_AI-Thread](https://github.com/MichaelGahnDESIGN/MGD_AI-Thread) | `/thread` | Ehrliche Übergabe, bevor das Kontextfenster voll ist |
| [MGD_ProjectClean_SKILL](https://github.com/MichaelGahnDESIGN/MGD_ProjectClean_SKILL) | `/projectclean` | Abschluss und Aufräumen: Version, Tests, Commit, Doku, Backup |
| [MGD_Living-Documentation](https://github.com/MichaelGahnDESIGN/MGD_Living-Documentation) | `/doku` | Lebendige Dokumentation: keine Entscheidung geht verloren |
| [MGD_BugReport_SKILL](https://github.com/MichaelGahnDESIGN/MGD_BugReport_SKILL) | `/bugreport` | Handbuch für Bug-Reports, Feedback und QA in Apps |
| [MGD_AI-PlayTest_SKILL](https://github.com/MichaelGahnDESIGN/MGD_AI-PlayTest_SKILL) | `/playtest` | Test aus Nutzerperspektive für KI-gebaute Funktionen |
| [MGD_AI-Testaccount_SKILL](https://github.com/MichaelGahnDESIGN/MGD_AI-Testaccount_SKILL) | `/testaccount` | Testkonten per Plus-Adresse mit klaren Sicherheitsregeln |
| [MGD_Software-Updater_SKILL](https://github.com/MichaelGahnDESIGN/MGD_Software-Updater_SKILL) | `/software-updater` | Update-Systeme planen und umsetzen |
| [MGD_Divi5-Dev_SKILL](https://github.com/MichaelGahnDESIGN/MGD_Divi5-Dev_SKILL) | `/divi` | WordPress und Divi 5: Animationen, Plugins, Child-Themes |
| [MGD_JTL-OPC_SKILL](https://github.com/MichaelGahnDESIGN/MGD_JTL-OPC_SKILL) | `/jtl-opc` | JTL-Shop-5-Seiten im OnPage Composer automatisch befüllen |
| [MGD-SEO](https://github.com/MichaelGahnDESIGN/MGD-SEO) | `/seo` | SEO-Skill mit lokalem Prüfkern |
| [MGD-Motion-Graphics-Video-Skill](https://github.com/MichaelGahnDESIGN/MGD-Motion-Graphics-Video-Skill) | `/mgd-video` | Reels, YouTube, Werbefilme und Animationen |
| [MGD-Foundry-VTT_Skill](https://github.com/MichaelGahnDESIGN/MGD-Foundry-VTT_Skill) | `/vttl-notizbuch` | Foundry VTT und D&D-Notizbücher |
| [MGD_AI-Basic-Projektordner_TOOL](https://github.com/MichaelGahnDESIGN/MGD_AI-Basic-Projektordner_TOOL) | `Vorlage` | Projektordner für ChatGPT Codex, Cowork und Claude Code |
| [MGD_Docker_Projektbuilder](https://github.com/MichaelGahnDESIGN/MGD_Docker_Projektbuilder) | `Generator` | Docker-Plattform-Gerüste aus sechs Fragen |
| [MGD_Claude-Codex_MCP](https://github.com/MichaelGahnDESIGN/MGD_Claude-Codex_MCP) | `MCP` | Lokales MCP für Aufgaben, Chat und Übergaben zwischen KI-Agenten |

</details>

Mit `/skill-update` (im Todo-Skill) prüfst du globale und projektbezogene Installationen und aktualisierst unveränderte registrierte Kopien mit Sicherung. Git-Checkouts und Plugins behalten ihren eigenen Updateweg.
<!-- MGD-RELATED:END -->

<!-- MGD-USAGE-SUPPORT:START -->
> [!CAUTION]
> **Nutzung auf eigene Gefahr**
>
> Die Nutzung dieses Projekts erfolgt auf eigene Verantwortung. Prüfe Funktionen, Anleitungen und Ergebnisse für deinen konkreten Einsatzzweck und sichere betroffene Daten vor Änderungen. Tests und Beispiele können nicht alle Systemumgebungen und Anwendungsfälle abdecken.

> [!TIP]
> **Support durch Michael Gahn DESIGN**
>
> Unterstützung bei Einrichtung, individuellen Anpassungen und Fehleranalyse erhältst du bei [Michael Gahn DESIGN](https://michael-gahn.de/kontakt/) oder per E-Mail an [Anfrage@Michael-Gahn.de](mailto:Anfrage@Michael-Gahn.de). Der Support kann kostenpflichtig sein; Umfang und Kosten werden vorab abgestimmt.
<!-- MGD-USAGE-SUPPORT:END -->

<!-- MGD-LEGAL -->
---

## Lizenz

Dieses Projekt steht unter der [MIT-Lizenz](https://opensource.org/license/mit). Den vollständigen Text enthält die Datei [LICENSE](LICENSE).

## Impressum

**Angaben gemäß § 5 DDG (Digitale-Dienste-Gesetz)**

Michael Gahn DESIGN  
Michael Gahn  
Dr.-Theodor-Brugsch Str. 12  
08529 Plauen  
Sachsen  
Deutschland

Tel.: +49 (0) 151 59156639  
E-Mail: Anfrage@Michael-Gahn.de

Umsatzsteuer-Identifikationsnummer gemäß § 27 a Umsatzsteuergesetz:  
Ust-ID: DE288143343

Wir sind zur Teilnahme an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle weder verpflichtet noch bereit.

**Redaktionell verantwortlich:**

Michael Gahn DESIGN  
Michael Gahn  
Dr.-Theodor-Brugsch Str. 12  
08529 Plauen  
Sachsen  
Deutschland

Tel.: +49 (0) 151 59156639  
E-Mail: Anfrage@Michael-Gahn.de
<!-- /MGD-LEGAL -->

## Begleitbefehle zu /wissen

- [`/idee`](skills/idee/SKILL.md) sammelt und priorisiert Verbesserungen. Einträge entstehen erst nach Auswahl.
- [`/sicherheit`](skills/sicherheit/SKILL.md) prüft Code, Abhängigkeiten und Skills defensiv. Installationen ändern sich erst nach gesonderter Freigabe.
