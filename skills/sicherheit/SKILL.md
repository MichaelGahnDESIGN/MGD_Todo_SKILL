---
name: sicherheit
description: Prüft auf Wunsch autorisierte Projektstände defensiv auf Code-, Abhängigkeits- und Lieferkettenrisiken; inventarisiert Skill-Updates, ohne sie ungefragt auszurollen.
---

# /sicherheit – Projekt und Werkzeuge prüfen

Prüfe standardmäßig lesend. Ermittle Projekt, erlaubten Umfang, aktuelle lokale Revision und relevante GitHub-Revision. Trenne lokalen Arbeitsstand, GitHub und ausgerollten Stand; behaupte keine Prüfung eines nicht erreichbaren Hosts. Halte uncommittete Änderungen unangetastet.

1. **Code und GitHub:** Prüfe den relevanten Code defensiv, etwa Berechtigungsprüfungen, Umgang mit Zugangsdaten, Fehlerprotokollierung, GitHub-Workflow-Berechtigungen und Abhängigkeiten. Lies vorhandene Dependabot- und Code-Scanning-Meldungen, soweit zugänglich. Kein Alert-Zugriff ist nicht dasselbe wie keine Alerts. Secrets niemals ausgeben oder in Berichte kopieren.
2. **Claude Security Audit:** Führe die bereits eingerichtete Claude-Sicherheitsprüfung für den autorisierten Scope aus, wenn sie für die installierte Umgebung dokumentiert, freigegeben und ohne Zusatzkosten verfügbar ist. Prüfe vorab, welche Daten an den Dienst gehen dürfen. Keine zusätzlichen Zugänge, Integrationen oder Abrechnungswege aktivieren. Wenn nicht ausführbar, markiere sie als nicht durchgeführt und liefere die eigene statische Prüfung getrennt. Prüfe Claude-Befunde im Quellcode, statt sie ungeprüft zu übernehmen.
3. **Laufzeiten, Pakete und Warnungen:** Ermittle aus Laufzeitabfragen, Versionsdateien, Manifesten und Lockfiles die tatsächlich verwendeten PHP-, Node.js- und sonstigen Versionen, inklusive relevanter npm-/Composer-Abhängigkeiten. Gleiche sie zum Prüfdatum mit offiziellen Supporttabellen, Herstellerwarnungen und der GitHub Advisory Database ab. Nutze vorhandene, nicht schreibende Paket-Audits nur, wenn dafür keine nicht freigegebenen Projektdaten übertragen werden. Unterscheide „Update verfügbar“, „Support ausgelaufen“ und „bekannte Warnung gilt für diese Version“. Prüfe betroffene Version, sichere Zielversion und ob die Komponente im vorgesehenen Einsatz überhaupt genutzt wird. Keine automatische Paketinstallation.
4. **Playtest bei Bedarf:** Nutze eine vorhandene isolierte Testumgebung mit synthetischen Konten und Daten. Prüfe normale Bedienabläufe, Rollenansichten und erwartetes Verhalten mit vorhandenen defensiven Tests. Kein Exploitcode oder Nachstellen von Angriffen, keine Angriffssimulation oder aktiven Scans gegen erreichbare Dienste. Keine Produktionsdaten oder Live-Nebenwirkungen.
5. **Skills:** Verwende den vorhandenen [Skill-Updater](https://github.com/MichaelGahnDESIGN/MGD_Todo_SKILL/blob/main/skills/skill-update/SKILL.md) zuerst nur zur Bestandsaufnahme und zum Versionsvergleich, ohne Schreiboptionen. Erfasse ausdrücklich erlaubte und erreichbare globale Installationen, Projektkopien und Rechner getrennt. Offene Quellen, nicht erreichbare Geräte, Abweichungen und lokale Pins einzeln kennzeichnen. Keine Vollsuche, kein Kopieren zwischen Geräten und keine neuen Zugriffe.

## Updates getrennt freigeben

Zeige erst pro Ziel den betroffenen Pfad oder Manager, Ist- und Zielversion, Herkunft, Änderungen, nötige Rechte und Rückweg. Nur mit Freigabe für die konkrete Liste den vorhandenen /skill-update ausführen. Unveränderte registrierte Kopien aus verifizierter Quelle sichern und aktualisieren; Git-Installationen und Plugins über ihren vorgesehenen Updateweg behandeln. Lokale Änderungen, unbekannte Herkunft, Versionspins, neue Hooks oder Berechtigungen bei der normalen Aktualisierung überspringen und einzeln klären. Zuerst eine freigegebene Kopie prüfen, erst dann weitere freigegebene Ziele. Danach Versionen erneut erfassen und den Start des aktualisierten Skills prüfen; bei Abweichung nicht weiter ausrollen.

## Bericht

Nenne geprüfte Projekte, Revisionen, Geräte, Zeitpunkt und Prüfgrenzen. Pro Befund: Priorität, Status (bestätigt, Hinweis oder nicht geprüft), konkrete Fundstelle, betroffene Version, offizielle Quelle und empfohlene Maßnahme. Weise separat aus, ob Claude-Prüfung, Playtest und Skill-Inventar tatsächlich liefen. Nenne blockierte Ziele und unterscheide vorgeschlagene von verifizierten Updates. Eine unauffällige Prüfung ist kein Sicherheitsnachweis für das gesamte System.
