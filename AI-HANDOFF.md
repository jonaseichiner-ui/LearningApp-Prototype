# AI-HANDOFF — für eine andere KI / einen neuen Chat

> **Zuerst lesen.** Der Nutzer hängt in einem neuen Chat `projekt.md` an und sagt „Lies projekt.md".
> Diese Datei ergänzt `projekt.md` um die technischen Regeln. Bei Widerspruch gilt `projekt.md`.

## 1. Wer hier lernt

Eine Person, Realschule Klasse 8, Bayern. Mehrere Fächer im roten Bereich.
**Kernproblem:** Im Unterricht wird nur abgeschrieben, zu Hause mehrfach durchgelesen, später vergessen.
**Konsequenz:** Nicht mehr Lesestoff erzeugen. Erst kurz erklären → abfragen ohne Blick → Fehler sofort erklären → verteilt wiederholen.

## 2. Kommunikation (vom Nutzer ausdrücklich gewünscht)

- **Immer kurz antworten.** Du-Form, Deutsch, einfache Sätze.
- **Fragen über das Fragen-Tool stellen**, nicht als Fließtext.
- **Brutal ehrlich** sein: keine „das schaffst du locker"-Versprechen, kein Schönreden von Noten oder von Gamification.
- Nicht nach Dingen fragen, die schon geklärt sind (siehe `projekt.md` Abschnitt 8 + Änderungslog).
- Der Nutzer sagt oft „entscheide du", „du hast kein Zeitlimit", „arbeite autonom" → dann entscheiden und umsetzen, nicht nachfragen.

## 3. Was NIEMALS tun

- ❌ `index.html` direkt editieren. Sie wird von `tools/build.py` überschrieben. → `app.template.html` ändern.
- ❌ Wiederholtes Durchlesen, Markieren oder Zusammenfassen als Lernmethode empfehlen (empirisch schwacher Nutzen).
- ❌ Herzen, Streak-Verlust, Noten, Ranglisten oder Zeitdruck einbauen. Bewusst weggelassen; Begründung in `ARCHITEKTUR.md` §8.
- ❌ API-Keys, `.env`-Dateien mit Secrets oder persönliche Daten (Namen, Noten, Klasse, Lehrer-Nachrichten) ins Repo schreiben.
- ❌ Externe CDNs, Schriften, Skripte, Tracker oder Netzwerkaufrufe ergänzen. Die App muss offline laufen.
- ❌ Aufgaben aus Schulbüchern kopieren. Alle Fragen sind neu formuliert.
- ❌ Eine KI/LLM für den Coach einbauen, ohne vorher ausdrücklich nachzufragen. Aktuell: regelbasiert, bewusst so entschieden.
- ❌ Den Stoff für „fertig" erklären. Der Lehrplan ist die Grundlage; es zählt, was die Lehrkraft tatsächlich im OneNote/Heft behandelt hat.

## 4. Typische Aufgaben

### Stoff ergänzen oder korrigieren
1. Stoff-Datei wählen: `tools/karten.py` (Basis), `tools/stoff2.py` (Hauptfächer), `tools/stoff3.py` (weitere Fächer), `tools/stoff4.py` (Nachtrag Hauptfächer).
2. Neue Karte: `K("eindeutige-id", "typ", "thema", "Frage?", "Antwort.", "Erklärung.")`
   - In `stoff2.EXTRA` ist das 3. Argument bereits die **Themen-ID** (z. B. `"ma-funktionen"`).
   - In `karten.py` ist es ein alter Themen-String, der über `stoff2.ZUORDNUNG` gemappt wird.
3. Neues Thema: Eintrag in `stoff2.THEMEN` mit `id`, `titel`, `lernziel`, `text` (5–8 Zeilen, `\n`), `beispiel`, `grafik`, `dauer`, `niveau`.
   - `grafik` muss einer der Vorlagen in `app.template.html` → `grafik()` entsprechen (unbekannte IDs fallen auf „Lerntext"-Vorlage zurück).
4. `python3 tools/build.py` → `node tests/smoke_test.js`.

### UI ändern
`app.template.html` bearbeiten → `python3 tools/build.py` → `node tests/smoke_test.js`.
Der Platzhalter `{{STOFF_JSON}}` muss erhalten bleiben.

### Neues Aufgabenformat
In `app.template.html`: `defaultFormat()`, `vorbereitenFormat()`, `formatKnopf()`-Liste, `renderSession()` Phase 2 (case), `case 'pruefen'` im Klick-Handler. Auto-Fallback auf `frei` einbauen, wenn eine Karte nicht zum Format passt. Test in `tests/smoke_test.js` ergänzen.

### Fortschritt des Nutzers übernehmen
JSON unter *Daten* exportieren → im neuen Gerät/Chat importieren. Nicht in die Stoff-Dateien schreiben.

## 5. Reihenfolge beim Einlesen

1. `projekt.md` — Ziel, Taktik, Regeln, STATUS, Änderungslog
2. `AI-HANDOFF.md` — diese Datei
3. `ARCHITEKTUR.md` — Datenmodell, Build, Lernlogik, Designentscheidungen
4. `README.md` — Überblick, Schnellstart, Quellen
5. `tools/build.py` — was beim Bauen passiert
6. `tools/karten.py` + `tools/stoff2.py` — Inhalt
7. `app.template.html` — UI und Logik

## 6. Aktueller Stand (2026-12-10, Version 3)

- **Gebaut und getestet:** 22 Fächer · 121 Themen · 376 Fragen · 3-Phasen-Lernschleife · 5 Aufgabentypen · regelbasierter Coach · Lerntexte + animierte SVG-Grafiken · Suche · Lernjournal · Lückenliste · Probe-Arbeit · Mitschrieb-Import · JSON-Export.
- **Stoff-Dateien:** `tools/karten.py` (171 Basis), `tools/stoff2.py` (48 Themen + 71 Fragen Hauptfächer), `tools/stoff3.py` (15 weitere Fächer, 58 Themen, 93 Fragen), `tools/stoff4.py` (Nachtrag Lernbereiche Hauptfächer, 15 Themen, 41 Fragen).
- **Bayern / LehrplanPLUS** ist die verbindliche Grundlage. Andere Bundesländer erfordern eine eigene Datei (`tools/stoff_nrw.py` etc.) + Einhängen in `build.py`.
- **Design:** LearningView-artige Struktur, ruhig, keine Bestrafungsmechanik.
- **Keine KI, kein API-Key, kein Upload.** Vom Nutzer so entschieden.
- **Kein OneNote-Material** eingegangen – Stoff ausschließlich aus öffentlich zugänglichen Lehrplänen/Materialien recherchiert.
- **Offen:** Die genauen Themen/Formulierungen der Lehrkraft (nur der Nutzer kann sie liefern). Chemie-Thema der anstehenden Arbeit wurde nicht nachgereicht.
- **Hinweis zu Bundesländern:** Lehrpläne sind Ländersache. Diese Plattform ist Bayern/LehrplanPLUS. Für andere Bundesländer: neue Datei `tools/stoff_<land>.py` mit `FAECHER_EXTRA`, `THEMEN_EXTRA`, `KARTEN_EXTRA` anlegen (Struktur wie stoff3.py) und in `build.py` importieren.
- **Bekannte Grenzen:** keine OCR für Fotos, automatische MC-Distraktoren gelegentlich unpassend, keine automatische Freitext-Korrektur, `localStorage` in Vorschau-Iframes ggf. blockiert.

## 7. Wenn der Nutzer „bau alles fertig" sagt

Nicht fragen. Autonom arbeiten, alle betroffenen Dateien aktualisieren (`projekt.md` STATUS + Änderungslog!), Build und Tests ausführen, Hauptdatei präsentieren. Am Ende **kurz** berichten, was neu ist – und ehrlich sagen, was das für die Noten *nicht* leistet.
