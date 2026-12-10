# Architektur

Stand: 2026-12-10 · Version 2

## 1. Grundsatz

**Eine Datei, keine Abhängigkeiten.** `index.html` enthält CSS, JavaScript und den gesamten Stoff als inline-JSON. Sie funktioniert per Doppelklick (`file://`), auf einem statischen Server und auf GitHub Pages. Es gibt kein npm, kein Framework, keinen Build zur Laufzeit und keine Netzwerkaufrufe.

Der Build ist bewusst *simpel*: ein Python-Skript setzt JSON in ein HTML-Template ein. Das macht das Projekt für einen neuen Chat / eine andere KI ohne Einarbeitung in ein Framework veränderbar.

```
tools/karten.py   ─┐
tools/stoff2.py   ─┤
tools/stoff3.py   ─┼─→ tools/build.py ─→ data/karten.json
tools/stoff4.py   ─┤                   ├─→ stoff/<fach>.md
app.template.html ┘                   ├─→ docs/stoff-uebersicht.md
                                       └─→ index.html   (Template + inline JSON)
```

`index.html` ist **generiert**. Nie direkt bearbeiten.

**Stoff-Dateien:**
- `karten.py`: 171 Basis-Karten der 7 Hauptfächer (3. Argument = alter Themen-String, wird über `ZUORDNUNG` gemappt).
- `stoff2.py`: 48 Themen mit Lerntexten + 71 Zusatzkarten für die 7 Hauptfächer (3. Argument = Themen-ID).
- `stoff3.py`: 15 weitere Fächer (Englisch bis Sport) mit `FAECHER_EXTRA`, `THEMEN_EXTRA`, `KARTEN_EXTRA`.
- `stoff4.py`: Nachtrag fehlender Lernbereiche der Hauptfächer (Physik Mechanik/Elektrizität/Astronomie/Akustik, Mathe Dreiecke, Deutsch szenisch/Grammatik, Geschichte Kriege, Geo aktuell, Bio Evolution, Chemie Atom/Stoffumsatz).

**Andere Bundesländer:** eigene Datei `tools/stoff_<land>.py` mit der Struktur von `stoff3.py` anlegen und in `build.py` importieren.

---

## 2. Datenmodell (`data/karten.json`)

```jsonc
{
  "meta": { "version": "1.0", "stand": "…", "schulart": "…", "taktik": "…" },
  "faecher": [
    {
      "id": "physik", "name": "Physik", "farbe": "#3b6ea5",
      "thema": "Thermodynamik I …", "hinweis": "…",
      "quellen": ["https://…"],
      "themen": [
        { "id": "ph-teilchen", "titel": "Teilchenmodell & Temperatur",
          "lernziel": "…", "text": "…\n…", "beispiel": "…",
          "grafik": "teilchen", "dauer": 8, "niveau": 1 }
      ],
      "karten": [
        { "id": "p02", "typ": "definition", "thema": "Teilchenmodell & Temperatur",
          "topic": "ph-teilchen", "unterthema": "1 Temperatur",
          "frage": "…", "antwort": "…", "erklaerung": "…" }
      ]
    }
  ]
}
```

**Wichtig für Erweiterungen:**
- `topic` verknüpft jede Karte mit genau einem Thema. `tools/stoff2.py` → `ZUORDNUNG` mappt die älteren `thema`-Strings; `DEFAULT` fängt Reste ab. Neue Karten setzen `topic` direkt.
- `typ` steuert das Standard-Aufgabenformat: `definition|merksatz|fehler|anwendung` → Auswahl, `warum` → Freitext, `versuch|rechnen|methode` → Reihenfolge.
- Karten-IDs müssen **projektweit eindeutig** sein; `build.py` bricht bei Duplikaten ab.
- `text` eines Themas ist ein kurzer Lerntext mit `\n` als Absatztrenner. Nicht länger machen: er soll einmal gelesen, nicht studiert werden.

---

## 3. App-State (`localStorage`, Key `lernpfad.v2`)

```jsonc
{
  "fortschritt": { "<kartenId>": { "level":0, "due":"2026-12-11", "richtig":0, "falsch":0 } },
  "luecken":     [ { "cardId":"…", "fach":"…", "frage":"…", "seit":"…", "geschlossen":false } ],
  "eigene":      [ { … Karte aus Mitschreib-Import … } ],
  "tage":        { "2026-12-10": 3 },
  "journal":     [ { "d":"…", "z":"18:42", "fach":"…", "frage":"…", "ok":true } ],
  "xp": 0,
  "bewegung": true
}
```

- `level` 0–5 → Wiederholabstände `[1, 3, 7, 14, 30]` Tage.
- „Wusste ich": `level + 1`, `due = heute + STUFEN[level-1]`, offene Lücke wird geschlossen.
- „Wusste ich nicht": `level = 0`, `due = morgen`, Lücke wird angelegt (falls nicht offen), Journaleintrag.
- `xp` und „Tage dabei" zählen nur mit. **Keine Strafe bei Lücken, kein Streak-Verlust, kein Sperren.**
- `laden()`/`speichern()` sind gegen blockiertes `localStorage` abgesichert (Fallback auf `memState`).

---

## 4. Lern-Schleife (3 Phasen)

| Phase | Inhalt | Lernprinzip |
|---|---|---|
| 1 | Lerntext des Themas + SVG-Grafik + Beispiel + optional „in eigenen Worten" | kurze Erst-Erklärung, **einmal** |
| 2 | Frage, ohne Blick beantworten. Format wählbar: Auswahl / Wortbank / Reihenfolge / Skizze / Freitext | **Retrieval Practice** |
| 3 | Eigene Antwort, Lösung, Erklärung, Coach-Spruch, ehrliche Selbsteinschätzung | **sofortiges Feedback** |
| ⟳ | Einplanung an Tag 1 / 3 / 7 / 14 / 30 | **Distributed Practice** |

`„Ich weiß gar nichts"` springt direkt zu Phase 3 und vermerkt eine Lücke – verhindert Frust, ohne die Lücke zu beschönigen.

**Toleranter Antwortvergleich** (`vergleicheAntwort`, ohne KI): eingegebene Freitext-Antworten werden mit der Musterlösung verglichen – Zahlen **numerisch** (5,0 == 5, „12.5" == "12,5"), Text **normalisiert** (Groß/Klein, Umlaute, Satzzeichen, cm²→cm2), Rest per Levenshtein-Distanz. Ergebnis: „Passt" (Vorschlag *Wusste ich*), „Fast richtig" mit Detailhinweis (z. B. „nur 1 Zeichen Unterschied", „Zahl stimmen – Einheit prüfen", „kleiner Zahlenfehler: 5,1 statt 5,0") oder kein Urteil (offene Frage). Der Vorschlag ist genau das – die Selbsteinschätzung bleibt beim Nutzer.

**„Fast (kleiner Fehler)"** ist ein eigener Ausgang: **keine Lücke**, keine Stufen-Zurücksetzung, Wiederholung in 2 Tagen, +12 XP. Ein Tippfehler oder Dezimalversehen zählt damit nicht als „falsch".

**Queue-Bau** (`bauQueue(n, fachId, themaId)`): fällige Karten (älteste zuerst) → offene Lücken → neue Karten → Auffüllen aus dem Pool. So kommt Schwaches automatisch zuerst dran.

---

## 5. Aufgabentypen (alle ohne KI erzeugt)

| Format | Erzeugung | Grenze |
|---|---|---|
| Auswahl | richtige Antwort + 2 zufällige Antworten aus demselben Fach, ähnliche Länge | Distraktoren können unpassend klingen → „Selbst schreiben" als Alternative |
| Wortbank | `antwort` in 3–14 Wörter zerlegt, gemischt, antippen | bei langen Antworten automatisch Freitext |
| Reihenfolge | `antwort` an `→`, `\|`, `;`, `. ` in 2–7 Schritte zerlegt | bei < 2 Schritten automatisch Freitext |
| Skizze | HTML-Canvas, Maus/Touch, Vergleich mit Themen-Grafik | keine automatische Bewertung, Selbsteinschätzung |
| Freitext | Textarea | **toleranter Vergleich** (Zahlen/Text, s. §4) – Vorschlag, keine automatische Endwertung |

---

## 6. Lernbegleiter (regelbasiert)

`coach(text)` erzeugt eine Sprechblase. `spruchCoach()` wählt rein zustandsbasiert:

- Phase 1: normal / „hattest du schon mal falsch"
- Phase 2: „ohne Blick, Erklärung zeigen ist okay"
- Phase 3: richtig → Ankündigung des nächsten Abstands; fast → „kleiner Fehler, keine Lücke, in 2 Tagen"; falsch → Lücke notiert, morgen wieder
- Abschluss: kein Druck

**Bewusst keine KI.** Gründe: Ein API-Key in einer statischen HTML-Datei oder einem Repo ist öffentlich; Cloud-KI bricht die Offline-/Privatsphären-Zusage; lokale 7–8B-Modelle wären auf 8 GB VRAM lauffähig, bräuchten aber Ollama als zweiten Prozess und liefern bei Prüfungsstoff schwächere Erklärungen. Der regelbasierte Coach nutzt stattdessen die recherchierten Erklärtexte – deterministisch, kostenlos, github-sicher. Optional später als bewusst zugeschaltetes Modul möglich (Key nur zur Laufzeit, nie im Repo).

---

## 7. Grafiken & Animation

`grafik(id, titel)` liefert Inline-SVG aus 10 Vorlagen (Teilchen, Kreislauf, Messung, Schritte, Koordinaten, Zeitstrahl, Text, …). Themen verweisen über `grafik` auf eine Vorlage. Animationen sind CSS-Keyframes mit der Klasse `.anim`; `body.bewegung-aus .anim` und `@media (prefers-reduced-motion)` schalten sie ab. Kein Canvas-Framework, keine Bilddateien, kein CDN.

---

## 8. Designentscheidungen (ehrlich dokumentiert)

| Entscheidung | Warum |
|---|---|
| LearningView-artige Struktur (Sidebar, Themen, Lernziele, Status, Journal) | gewünschtes Vorbild; Übersicht statt Spielerei |
| Duolingo-artige Bedienelemente bleiben teilweise (XP, Lernpfad, Farben) | früherer Wunsch, aber deutlich ruhiger als ein Spiel |
| **Keine Herzen, kein Streak-Verlust, keine Noten** | Bei Motivationslücken und mehreren schwachen Fächern sind Bestrafungsmechaniken der häufigste Abbruchgrund |
| Kein Schulbuch kopiert | Urheberrecht; außerdem kennt die App nicht die Formulierungen der Lehrkraft |
| Keine OneNote-Inhalte eingebaut | Nutzer hat entschieden, nichts zu schicken; Stoff kommt aus öffentlichen Quellen |
| Eine HTML-Datei | Funktioniert überall, auch ohne Installation – wichtiger als ein „professionelles" Build-Setup |
| `.gitignore` sperrt Keys & Cache | Repo soll gefahrlos teilbar sein |

**Ehrliche Einordnung:** Das Design ändert keine Note. Wirksam ist nur die tägliche Anwendung der Lern-Schleife. Alles andere ist Deko.

---

## 9. Tests & CI

`tests/smoke_test.js` startet die App in einem minimalen Node-DOM-Harness und prüft alle Views, die komplette Lern-Schleife, alle Aufgabentypen, Suche, Lücken, Journal, Probe-Arbeit, Import, Export/Reset.

```bash
python3 tools/build.py
node --check <(python3 -c "…")     # Syntax des inline-JS
node tests/smoke_test.js
```

`.github/workflows/ci.yml` führt Build, Syntaxprüfung und Smoke-Test bei jedem Push aus.
