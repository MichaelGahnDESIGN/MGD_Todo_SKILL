---
name: todo
description: Verwalte Projekt-Aufgaben in einer Datei — alle an einem Ort, sortierbar, immer aktuell.
---

# /todo — Deine Aufgabenliste

Alle deine Projekt-Aufgaben in einer Datei, die sich selbst organisiert. Nicht vergessen, nicht doppelt, immer aktuell.

## Erste Schritte

**Erstellen:**
```
/todo
```

Claude fragt: "Wo soll die Datei sein?" Du sagst z.B. `TODO/TODO.html` — fertig.

Die Datei wird angelegt, und du kannst sofort Aufgaben hinzufügen.

## Was du tun kannst

| Befehl | Macht |
|---|---|
| `/todo add "Aufgabe schreiben"` | Neue Aufgabe hinzufügen |
| `/todo done 5` | Aufgabe #5 als fertig markieren |
| `/todo list` | Alle Aufgaben anzeigen |
| `/todo search "Login"` | Aufgaben durchsuchen |
| `/todo category "Bug" "Login funktioniert nicht"` | In Kategorie "Bug" ablegen |

## Beispiel

```
/todo add "Datenbankverbindung prüfen"
→ Aufgabe #1 hinzugefügt

/todo add "Benutzer-Login schreiben"
→ Aufgabe #2 hinzugefügt

/todo add "Tests für Login"
→ Aufgabe #3 hinzugefügt

Nach einer Stunde:
/todo done 1
→ Aufgabe #1 ✓ fertig

/todo list
→ 2 offen, 1 fertig
   [ ] #2 Benutzer-Login schreiben
   [ ] #3 Tests für Login
   [✓] #1 Datenbankverbindung prüfen
```

## Dokumentation synchron halten

Für zusammenhängende Änderungen an der kanonischen Living Documentation,
TODO.html und dem lokalen Graphify-Index den Agentenbefehl `/todo-doku
[Thema]` verwenden. Die vollständige Anleitung sowie die Claude-/Codex-
Befehlsdateien liegen unter [`skills/todo-doku/SKILL.md`](skills/todo-doku/SKILL.md).
Der Befehl erhält Nutzeränderungen, erfindet keine Entscheidungen und führt
keine Veröffentlichung oder Live-Änderung aus.

## Kategorien

Ordne Aufgaben nach Typ:

- **Feature** — neue Funktion
- **Bug** — Fehler
- **Doku** — Dokumentation
- Eigene Kategorien? Kein Problem

```
/todo category "Bug" "Startseite lädt langsam"
```

## Häufig gefragt

**F: Wo landen die Aufgaben?**  
A: In einer HTML-Datei, die du einmal festlegst. Lokal, nicht in der Cloud.

**F: Kann ich die bearbeiten ohne `/todo`?**  
A: Ja. Die Datei ist normales HTML. Aber `/todo` ist schneller.

**F: Was passiert mit erledigten Aufgaben?**  
A: Sie bleiben in der Liste, sind aber markiert. Du kannst sie ausblenden oder löschen.

## Antwort- und Dokumentations-Stil (verbindlich)

- **Einfach schreiben:** so verständlich wie möglich, kurze Sätze, keine unerklärten Fachwörter.
- **Marker benutzen:**
  - ❓ Frage an den Nutzer
  - ⚠️ wichtiger Hinweis
  - ✅ erledigt
  - ☑️ noch offen
  - weitere erlaubt: 🔎 geprüft, 🚫 geht nicht, ➕ neu
- **READMEs und Wikis für den DAU** (dümmster anzunehmender User) schreiben: Schritt für Schritt, mit Beispiel, ohne Abkürzungen ohne Erklärung.
- Diese Regeln gelten für alle Texte, die der Skill erzeugt (Doku, TODO, Berichte, Übergaben).

## Abgestimmte Wissenspflege mit `/wissen`

Nach einem zusammenhängenden Arbeitsblock kann `/wissen` die wirklich
betroffenen Aufgaben, die vorhandene Graphify-Karte und die Living
Documentation aufeinander abstimmen. `/todo` bleibt dabei für konkrete Arbeit
zuständig; Entscheidungen, Risiken und Testnachweise bleiben in der Living
Documentation. Der Begleit-Skill liegt unter `skills/wissen/SKILL.md` und ist
auch als `/wissen` für Codex und Claude vorbereitet.

## Weitere Befehle in diesem Skill (ab 1.6.0)

| Befehl | Macht | Skill |
|---|---|---|
| `/board` | Message-Board und Dashboard der Threads erzeugen und öffnen | `skills/board/SKILL.md` |
| `/fragenkatalog` | Fragenkatalog als HTML erstellen, beantworten, exportieren | `skills/fragenkatalog/SKILL.md` |
| `/prozesse` | Hintergrundprozesse prüfen und aufräumen | `skills/prozesse/SKILL.md` |
| `/wissen`, `/wissen-ansehen`, `/todo-doku` | Wissenspflege und Dokumentation | `skills/wissen*/`, `skills/todo-doku/` |

Diese Befehle laufen unabhängig von `/todo`, gehören aber zum selben Werkzeugkasten.

## Skill-Installationen prüfen und aktualisieren

Für `/skill-update`, lokale Skill-Updates, Projektkopien und ECC-/Drittanbieter-Abgleich den Ablauf in [skills/skill-update/SKILL.md](skills/skill-update/SKILL.md) verwenden. Erst tatsächliche Suchorte, Herkunft und Projekt-Pins erfassen. Unveränderte registrierte Kopien mit Sicherung aktualisieren; Git-Checkouts und native Plugins behalten ihren eigenen Manager. Lokale Anpassungen erhalten und Dubletten anhand Quelle und Scope beurteilen.
