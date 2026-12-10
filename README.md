# Lernpfad — persönliche Lernplattform

Eine **offline lauffähige Lernplattform für eine Person**: Realschule, Klasse 8, Bayern.
Kein Konto, kein Server, keine Werbung, keine API-Keys, keine externen Abhängigkeiten.
Eine einzige HTML-Datei genügt.

> **Kurz gesagt:** Stoff kurz erklären → **abfragen ohne Blick** → Fehler sofort erklären → an Tag 1 / 3 / 7 / 14 wiederkommen. Alles andere ist Deko.

---

## Schnellstart

```bash
# Variante 1: einfach doppelklicken
index.html        # im Browser öffnen – fertig

# Variante 2: lokaler Server (z. B. für die Vorschau)
python3 -m http.server 8000
# dann http://localhost:8000
```

**Fortschritt mitnehmen:** In der App auf *Daten* → „JSON herunterladen". Auf dem anderen Gerät unter *Daten* wieder einfügen oder die Datei wählen.
Alle Daten liegen in `localStorage` des Browsers. Wird das blockiert (z. B. in einem Vorschau-Iframe), greift automatisch ein Arbeitsspeicher-Fallback.

---

## Was drin ist

| Bereich | Funktion |
|---|---|
| **Heute** | 3 feste Aufgaben, fällige Karten zuerst, 2-Minuten-Notfallmodus, Vorschau „Was kommt wieder" |
| **Fächer & Themen** | LearningView-artige Struktur: Fach → Suchfeld → Thema mit Lernziel, Niveau, Dauer, Bearbeitungsstatus |
| **Lerntexte** | 121 kurze Erklärtexte in einfacher Sprache, je ein Beispiel, animierte SVG-Grafik (abschaltbar) |
| **Aufgabentypen** | Auswahl (Multiple Choice), Wortbank, Reihenfolge sortieren, Skizze auf Canvas, Freitext – pro Frage frei wählbar |
| **Toleranter Vergleich** | Freitext wird mit der Lösung verglichen (Zahlen numerisch, Text normalisiert): „Passt", „Fast richtig – nur 1 Zeichen Unterschied" o. Ä. Kleine Fehler zählen als **„Fast“** – keine Lücke, Wiederholung in 2 Tagen |
| **Lernbegleiter** | Regelbasierter Coach: reagiert auf Fehler, verweist auf die Erklärung, kündigt die nächste Wiederholung an. **Keine KI, kein API-Key** |
| **Wiederhol-Plan** | 1 / 3 / 7 / 14 / 30 Tage; „wusste ich nicht" → Stufe 0, morgen fällig; „Fast (kleiner Fehler)" → Stufe bleibt, in 2 Tagen fällig |
| **Lückenliste** | Automatisch befüllt, nach Fach gruppiert, schließt sich bei der ersten richtigen Antwort |
| **Lernjournal** | Chronologische Aktivitäten mit Zeitstempel |
| **Probe-Arbeit** | 5/10/15 Fragen ohne Lösung, danach ehrlicher Abgleich → Auswertung als **Lücken statt Note** |
| **Mitschrieb** | Text zeilenweise → je 2 Karten (Wiedergabe + Warum-Frage), Foto → Skizzen-Übung, eigene Karten |
| **Daten** | JSON-Export/-Import, Reset mit Sicherheitsabfrage, Speicherstatus |

**Umfang:** 22 Fächer · 121 Themen · **376 Abfrage-Karten**.

| Bereich | Fächer |
|---|---|
| **Hauptfächer** | Physik, Mathematik, Deutsch, Geschichte, Geographie, Biologie, Chemie |
| **Fremdsprachen** | Englisch (Pflicht), Französisch (WPFG IIIa) |
| **Wirtschaft/Recht** | Wirtschaft & Recht, BwR/Rechnungswesen (WPFG II) |
| **Religion/Ethik** | katholisch, evangelisch, Ethik (alternativ) |
| **Digitales** | Informationstechnologie (modular 5–10) |
| **Musisch/Gestalterisch** | Musik, Kunst, Werken, Textiles Gestalten |
| **Gesundheit/Soziales** | Ernährung & Gesundheit, Sozialwesen, Sport (WPFG IIIb / für alle) |

---

## Warum diese Lernmethode?

| Methode | Bewertung |
|---|---|
| Abfragen / Selbsterklären (**Retrieval Practice**) | hoher Nutzen |
| Verteiltes Üben (**Spaced Practice**) | hoher Nutzen |
| Mehrmals durchlesen, Markieren, Zusammenfassen | geringer Nutzen |

Quellen: [Dunlosky et al. 2013](https://pubmed.ncbi.nlm.nih.gov/26173288/), [Agarwal et al. 2021](https://eric.ed.gov/?id=EJ1319572), [Überblick mit Feedback/Erst-Erklärung](https://www.thebehavioralscientist.com/learn/evidence/retrieval-practice).

Deshalb: **erst ein kurzer Lerntext, dann die Frage**. Wer noch nichts versteht, bekommt sofort eine Erklärung – aber die Frage kommt trotzdem zuerst, nicht das fünfte Mal Lesen.

---

## Repo-Struktur

```
index.html                 FERTIGE APP · allein lauffähig · für GitHub Pages geeignet
app.template.html          UI-Quelle (hier Änderungen machen, nicht in index.html)
projekt.md                 Einstiegsdatei für neue Chats: „Lies projekt.md"
AI-HANDOFF.md              Anleitung für andere KIs
ARCHITEKTUR.md             Datenmodell, Build, Lernlogik, Designentscheidungen
README.md                  diese Datei
tools/
  karten.py                Basis-Fragen der 7 Hauptfächer (171)
  stoff2.py                Lerntexte & Themen Hauptfächer + 71 Zusatzfragen
  stoff3.py                15 weitere Fächer (Englisch bis Sport) mit 58 Themen, 93 Fragen
  stoff4.py                Nachtrag: fehlende Lernbereiche Hauptfächer (15 Themen, 41 Fragen)
  build.py                 erzeugt index.html, data/karten.json, stoff/*.md, docs/
data/karten.json           maschinenlesbare Stoff-Datenbank (22 Fächer)
stoff/*.md                 lesbare Stoff-Module mit Lerntexten
stoff/physik-thermodynamik.md   zusätzlich: ausführliche Prüfungsvorbereitung Physik
docs/stoff-uebersicht.md   Themenübersicht
tests/smoke_test.js        Node-DOM-Test aller Views und Abläufe
.github/workflows/ci.yml   Build + Syntax + Smoke-Test
```

### Stoff ändern

```bash
# 1. tools/karten.py oder tools/stoff2.py bearbeiten
# 2. neu bauen
python3 tools/build.py
# 3. testen
node tests/smoke_test.js
```

`index.html` wird **überschrieben** – nie direkt editieren. UI-Änderungen gehören in `app.template.html`.

---

## Stoff-Quellen & Rechtliches

Grundlage sind **öffentlich zugängliche** Materialien:

- [LehrplanPLUS Bayern, Realschule, Jahrgangsstufe 8](https://www.lehrplanplus.bayern.de/schulart/realschule) – Fachlehrpläne **aller 22 Fächer** inkl. Wahlpflichtfächergruppen I/II/IIIa/IIIb, Religion/Ethik, IT, Musik, Kunst, Werken, Textiles Gestalten, Ernährung & Gesundheit, Sozialwesen, Sport
- ISB / LehrplanPLUS: *Grundlegende Inhalte* Mathematik 8 (I) und (II/III), *Grundlegende Daten und Begriffe* Geschichte 8
- Frei zugängliche Grundwissen-PDFs bayerischer Schulen und öffentliche Themenübersichten (Links in `tools/stoff2.py`)

**Hinweis zu anderen Bundesländern:** Lehrpläne sind Ländersache – diese Plattform ist **Bayern / LehrplanPLUS**. Für andere Bundesländer braucht es eine eigene Stoffdatei (siehe `AI-HANDOFF.md`).

**Es wurden keine Aufgaben aus urheberrechtlich geschützten Schulbüchern kopiert.** Alle 376 Fragen sind neu formuliert. Die Plattform ersetzt nicht das eigene Heft/OneNote: Welche Formulierungen, Versuche und Formeln die Lehrkraft tatsächlich verwendet, muss vor Arbeiten abgeglichen werden.

---

## Design

Die Informationsarchitektur orientiert sich an [LearningView](https://www.learningview.org/) (Fächer → Themen → Lernziele → Aufgaben, Status, Lernjournal, Niveaupunkte, Zeitaufwand), kombiniert mit klaren, freundlichen Übungsformen. **Bewusst nicht übernommen:** Herzen, Streak-Verlust, Noten, Ranglisten, Zeitdruck. Begründung in `ARCHITEKTUR.md`.

Animationen sind reines CSS/SVG, abschaltbar und respektieren `prefers-reduced-motion`.

---

## Privatsphäre & Grenzen

- Keine Namen, Noten, Klassenbezeichnungen oder Lehrer-Nachrichten in den Dateien. **Repo privat halten.**
- Kein API-Key, kein Netzwerkaufruf, keine CDN-Schriften oder -Skripte.
- Bilder werden **nicht automatisch gelesen** (kein OCR) – sie werden zu Skizzen-Übungen.
- Multiple-Choice-Distraktoren werden automatisch aus anderen Karten erzeugt; sie können unpassend klingen. Dann einfach „Selbst schreiben" wählen.
- Freitext-Antworten bekommen einen **toleranten Vergleich als Hilfestellung** („Fast richtig – nur 1 Zeichen Unterschied"), aber keine Endnote: Die ehrliche Selbsteinschätzung (Wusste ich / Fast / Wusste ich nicht) bleibt beim Nutzer.
- Im Vorschau-Iframe kann `localStorage` blockiert sein → Fortschritt gilt dann nur bis zum Neuladen.

---

## Ins eigene GitHub-Repo

Arena bietet keinen GitHub-Connector; die Dateien müssen manuell übertragen werden.

```bash
git init
git add .
git commit -m "Lernpfad: erste Version"
git remote add origin <URL-deines-privaten-Repos>
git push -u origin main
```

Für eine öffentliche Seite: *Settings → Pages → Deploy from branch → main / root*. Dann ist `index.html` direkt erreichbar. **Vorher prüfen, dass keine privaten Daten in den Dateien stehen.**

---

## Lizenz

Code: MIT (siehe `LICENSE`). Inhalte sind neu formuliert; die amtlichen Lehrpläne und verlinkten Materialien unterliegen den Bedingungen ihrer jeweiligen Herausgeber.
