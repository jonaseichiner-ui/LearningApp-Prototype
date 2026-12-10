# projekt.md — Persönliche Lernplattform „Lernpfad"

> **Einstiegsdatei.** In jedem neuen Chat: diese Datei anhängen + „Lies projekt.md".
> Dazu Bilder/Text anhängen, die eingebaut werden sollen.
> Bitte nach jeder Änderung Abschnitt 8 (STATUS) und 9 (Änderungslog) aktualisieren.
> **Stand: 2026-12-10 · Version 2 · gebaut, getestet, GitHub-fertig.**

---

## 0. Regeln für jede KI (zuerst lesen)

- **Kurz antworten.** Du-Form, Deutsch, einfache Sätze. **Brutal ehrlich**, keine Motivationsfloskeln.
- **Fragen über das Fragen-Tool stellen**, nicht als Fließtext.
- Bei „entscheide du", „arbeite autonom", „kein Zeitlimit": entscheiden und umsetzen, nicht nachfragen.
- **Erst planen, dann bauen.** Planungsphase ist abgeschlossen; die App existiert. Größere Konzeptänderungen vorher absprechen.
- **Nicht „Durchlesen" als Lernmethode empfehlen.** Taktik in Abschnitt 2 ist festgelegt.
- **Keine KI / kein API-Key / keine lokalen LLM-Prozesse.** Coach ist regelbasiert – bewusst so entschieden (Abschnitt 6).
- Alles lokal, offline, kein Konto, kein Upload, keine CDN-Schriften/Skripte.
- **Keine Aufgaben aus Schulbüchern kopieren.** Alle Fragen sind neu formuliert (Abschnitt 4).
- **Privatsphäre:** keine echten Namen, Noten, Klassenbezeichnungen oder Lehrer-Nachrichten in Dateien. Repo privat halten.
- **Nie `index.html` direkt editieren** – sie wird generiert. UI-Änderungen in `app.template.html`, Stoff in `tools/`. Danach `python3 tools/build.py` und `node tests/smoke_test.js`.
- Ergänzend: `AI-HANDOFF.md` (technische Regeln), `ARCHITEKTUR.md`, `README.md`.

---

## 1. Ziel und Ausgangslage

Persönliche Lernplattform für **eine Person**: Realschule, Klasse 8, Bayern.

**Problem:** Im Unterricht wird nur von der Tafel abgeschrieben. Zu Hause wird alles mehrfach durchgelesen und später wieder vergessen. Durch Vertretungsstunden sind Lücken entstanden. Es fehlt zuerst das **Verstehen**, nicht der Fleiß.

**Ziel (realistische Treppe):** erst alle Fächer aus dem roten Bereich auf **4**, dann **3**, langfristig **2**. Kein „in ein paar Wochen auf 2"-Versprechen.

**Brutale Einordnung:** Die Software war nie das Problem. Ein schönes Design ändert keine Note. Wirksam ist nur die tägliche Lern-Schleife über Wochen. Alles andere ist Deko.

**Rahmen (Bayern, Realschule):** Für das Vorrücken zählt das **Jahreszeugnis**. Eine 6 in einem Vorrückungsfach oder zwei 5en führen dort zur Wiederholung, wenn nicht Vorrücken auf Probe oder Nachprüfung greift. Nachprüfung (Klasse 7–9) setzt voraus, dass in allen weiteren Vorrückungsfächern mindestens „ausreichend" steht, und ist bei einer 6 in Deutsch ausgeschlossen.
- https://www.gesetze-bayern.de/Content/Document/BayRSO-24
- https://www.gesetze-bayern.de/Content/Document/BayRSO-27
- https://www.km.bayern.de/pdf/1794-1-1

Zwischenzeugnis = Stand, nicht Endnote. **Keine Rechtsberatung** – verbindliche Auskunft kommt von der Schule.

---

## 2. Lern-Taktik (festgelegt)

1. **Kurzer Lerntext / Erklärung** (5–8 Zeilen), einmal lesen. Nie mehrmals durchlesen als Hauptmethode.
2. **Abfragen ohne Blick**: aus dem Kopf antworten – als Auswahl, Wortbank, Reihenfolge, Skizze oder Freitext.
3. **Fehler sofort korrigieren + Erklärung dazu.**
4. **Wiederholung an Tag 1 / 3 / 7 / 14 / 30** und vor der Arbeit.
5. Jeder Fehler in die **Lückenliste** (Diagnose, keine Bewertung).

**Belege:** Dunlosky et al. 2013 (Abfragen + verteiltes Üben = hoher Nutzen; Durchlesen/Markieren = gering) https://pubmed.ncbi.nlm.nih.gov/26173288/ · Agarwal et al. 2021 https://eric.ed.gov/?id=EJ1319572 · Erst-Erklärung & Feedback https://www.thebehavioralscientist.com/learn/evidence/retrieval-practice

---

## 3. Zeit, Stil, Design (festgelegt)

- **2 Blöcke à 20–25 Min pro Tag** + 5 Min abends. 2-Minuten-Notfallmodus ohne Schuldgefühl.
- **Klare Tagesaufgabe** („Heute: 3 Dinge"), ruhig, keine Noten, keine Rangliste, kein Zeitdruck.
- **Design: LearningView-artig** (ausdrücklich gewünschtes Vorbild): linke Sidebar, Fächer → Suchfeld → Themen mit Lernzielen, Niveaupunkten, Zeitaufwand und Bearbeitungsstatus, Lernjournal mit Zeitstempeln. Saubere Karten, blaue/türkise Akzente, dezente CSS/SVG-Animationen (abschaltbar, `prefers-reduced-motion` wird respektiert).
- **Bewusst NICHT übernommen:** Herzen, Streak-Verlust, Bestrafung, Noten, Werbung. XP und „Tage dabei" zählen nur mit, sie drohen nicht. Begründung: Bei Motivationslücken und mehreren schwachen Fächern sind Bestrafungsmechaniken der häufigste Abbruchgrund.
- Früherer Duolingo-Wunsch wurde in ruhigere Form überführt (Lernpfad-Knoten, XP, Sterne, farbiges Feedback), die **Struktur** kommt jetzt von LearningView.

---

## 4. Stoff-Quellen & Rechtliches (wichtig)

**Der Nutzer schickt kein OneNote-Material.** Der Stoff wurde stattdessen aus öffentlich zugänglichen Quellen recherchiert:

1. **LehrplanPLUS Bayern, Realschule, Jahrgangsstufe 8** – alle Fachlehrpläne: https://www.lehrplanplus.bayern.de/schulart/realschule
2. **ISB / LehrplanPLUS „Grundlegende Inhalte"** Mathematik 8 (I) und (II/III), **„Grundlegende Daten und Begriffe"** Geschichte 8, Größen-/Formelübersichten Physik 8
3. Frei zugängliche Grundwissen-PDFs bayerischer Schulen, öffentliche Themen- und Aufgabenübersichten (Links in `tools/stoff2.py`)

**Brutal ehrlich:** Aufgaben aus einem urheberrechtlich geschützten Schulbuch durften und konnten nicht „rausgenommen" werden. Alle **242 Fragen sind neu formuliert**. Außerdem kennt die App nicht die genauen Formulierungen, Versuche und Formeln der Lehrkraft – **diese Lücke kann nur das eigene Heft/OneNote schließen**. Vor jeder Arbeit abgleichen.

**Aufbereitung:** 121 Themen mit je einem kurzen Lerntext (einfache Sprache, 1 Beispiel), Lernziel, Dauer, Niveau 1–3, SVG-Grafik und 3–9 Abfrage-Karten.

**Hinweis zu anderen Bundesländern:** Lehrpläne sind Ländersache. Diese Plattform ist **Bayern / LehrplanPLUS**. Für andere Bundesländer wird eine eigene Stoffdatei gebraucht (`tools/stoff_nrw.py` etc.), die in `build.py` eingehängt wird. Struktur dafür ist in `AI-HANDOFF.md` beschrieben.

---

## 5. Stoff-Module (alle gebaut)

| Fach | Themen | Fragen | Datei |
|---|---|---|---|
| Physik | 7 | 46 | `stoff/physik.md` + ausführlich `stoff/physik-thermodynamik.md` |
| Mathematik | 8 | 36 | `stoff/mathematik.md` |
| Deutsch | 6 | 28 | `stoff/deutsch.md` |
| Geschichte | 8 | 35 | `stoff/geschichte.md` |
| Geographie | 6 | 32 | `stoff/geographie.md` |
| Biologie | 6 | 28 | `stoff/biologie.md` |
| Chemie | 7 | 37 | `stoff/chemie.md` |

**Gesamt: 48 Themen · 242 Fragen.** Übersicht: `docs/stoff-uebersicht.md`. Maschinenlesbar: `data/karten.json`.
Jede Karte: `id`, `typ`, `thema`, `topic`, `frage`, `antwort`, `erklaerung`. `typ` ∈ definition / merksatz / warum / versuch / fehler / anwendung / rechnen / methode.

Physik deckt zusätzlich die Ansage der Lehrkraft ab (Thermodynamik I: Temperatur, innere Energie, Temperaturmessung/-geräte, Wärmeströmung, -leitung, -strahlung; Aufgabenarten: Merksätze, Definitionen, Teilchenmodell-Erklärungen, Versuche, Beobachtungen, Versuchsskizzen).

---

## 6. Die App (`index.html`) — alle Funktionen

**Lern-Schleife (3 Phasen):** 1 Lerntext + Grafik + Beispiel → 2 Abfragen ohne Blick mit wählbarem Format → 3 Abgleichen mit Lösung, Erklärung, Coach-Spruch und ehrlicher Selbsteinschätzung. „Ich weiß gar nichts" springt direkt zur Erklärung und vermerkt eine Lücke.

**Aufgabentypen (alle automatisch aus den Karten erzeugt, keine KI):** Auswahl (Multiple Choice), Wortbank antippen, Reihenfolge sortieren, Skizze auf Canvas, Freitext. Unpassende Karten fallen automatisch auf Freitext zurück.

**Lernbegleiter:** regelbasiert – reagiert auf Fehler, verweist auf die Erklärung, kündigt den nächsten Wiederholabstand an. **Keine KI, kein API-Key** (Gründe in `ARCHITEKTUR.md` §6: Key in statischer HTML-Datei wäre öffentlich; Cloud bricht Privatsphäre; lokale 7–8B-Modelle bräuchten Ollama als zweiten Prozess).

**Weitere Views:** Heute (3 Aufgaben, 2-Min-Modus, Wiederhol-Vorschau), Fächer & Themen mit **Suchfeld** (Thema suchen → alle Fragen dazu), Lernjournal (chronologisch), Lückenliste, Probe-Arbeit (ohne Note, Auswertung als Lücken), Mitschrieb-Import (Text → 2 Karten pro Zeile, Foto → Skizzen-Übung, eigene Karten), Daten (JSON-Export/-Import, Reset).

**Technik:** eine HTML-Datei, CSS + JS + Stoff inline, keine externen Ressourcen. Fortschritt in `localStorage` (`lernpfad.v2`), Fallback auf Arbeitsspeicher. Wiederhol-Plan 1/3/7/14/30 Tage.

**Bekannte Grenzen (ehrlich):** keine OCR für Fotos; MC-Distraktoren werden aus anderen Karten erzeugt und können unpassend klingen; keine automatische Freitext-Korrektur; `localStorage` in Vorschau-Iframes ggf. blockiert.

---

## 7. Dateien & GitHub-Ready

```
projekt.md                    Einstieg für neue Chats (diese Datei)
README.md                     Überblick, Schnellstart, Quellen, Rechtliches
AI-HANDOFF.md                 Regeln für andere KIs
ARCHITEKTUR.md                Datenmodell, Build, Lernlogik, Designentscheidungen
index.html                    FERTIGE APP → im Browser öffnen / GitHub Pages
app.template.html             UI-Quelle (hier ändern, nicht in index.html)
tools/karten.py               Basis-Fragen (171)
tools/stoff2.py               Lerntexte, 48 Themen, 71 Zusatzfragen, Quellen
tools/build.py                Baut alles (python3 tools/build.py)
data/karten.json              maschinenlesbare Stoff-Datenbank
stoff/*.md                    lesbare Stoff-Module
docs/stoff-uebersicht.md      Themenübersicht
tests/smoke_test.js           Node-DOM-Test (node tests/smoke_test.js)
.github/workflows/ci.yml      Build + Syntax + Smoke-Test
.gitignore / LICENSE          Keys/Cache ausgeschlossen · MIT für Code
```

**Workflow für neue Chats:** `projekt.md` anhängen + „Lies projekt.md" (+ `AI-HANDOFF.md`). Bilder/Text dazu, die eingebaut werden sollen. Nach Stoff- oder UI-Änderungen Build + Tests, dann `index.html` neu ins **private** Repo.

**GitHub:** Arena bietet keinen GitHub-Connector (Status: unsupported) → Dateien herunterladen, selbst `git init` / `git push`. Anleitung in `README.md`.

---

## 8. STATUS (Stand: 2026-12-10, Version 3)

- **App vollständig gebaut und getestet** (`node tests/smoke_test.js` grün). Kein KI, kein API-Key, kein OneNote-Material.
- **Stoff: ALLE Fächer der Realschule Jgst. 8 Bayern, komplett:** 22 Fächer · 121 Themen · 376 Fragen.
  - 7 Hauptfächer (D, M, G, Geo, B, C, Ph) mit allen Lernbereichen des Lehrplans.
  - 15 weitere Fächer: Englisch, Französisch, Wirtschaft & Recht, BwR, Ethik, Religion (kath./ev.), IT, Musik, Kunst, Werken, Textiles Gestalten, Ernährung & Gesundheit, Sozialwesen, Sport.
  - Recherchiert aus LehrplanPLUS Bayern (Fachlehrpläne aller 22 Fächer), ISB „Grundlegende Inhalte" Mathe, Grundwissen-PDFs. **Keine Schulbuch-Aufgaben kopiert.**
- **Bayern / LehrplanPLUS** ist die Grundlage. Andere Bundesländer erfordern eine eigene Stoffdatei (Erweiterung möglich, siehe `AI-HANDOFF.md`).
- **Offen:** die genauen Themen/Formulierungen der Lehrkraft (nur der Nutzer kann sie liefern); Chemie-Thema der anstehenden Arbeit nicht nachgereicht.
- Anstehende Termine: Physik-Schulaufgabe 11.12. (1. Stunde), Deutsch 14.12., Chemie 18.12.
- **Nächster Schritt:** täglich 2×25 Min benutzen; nach den Arbeiten Stoff anhand des eigenen Hefts schärfen.

---

## 9. Änderungslog

- **2026-12-10 (1)** – Erste Fassung: Ziel, Taktik, Stoff-Quellen, Funktionen, Mehr-Chat-Workflow. Physik-Modul. „Keine Dateien" aufgehoben (Doku erwünscht).
- **2026-12-10 (2)** – Komplettbau: Lehrpläne aller 7 Fächer recherchiert, 171 Karten, 6 Stoff-Module, `tools/build.py`, `data/karten.json`, `app.template.html`, `index.html`. Alle vier Funktionsstufen. GitHub-Connector nicht verfügbar → manueller Workflow.
- **2026-12-10 (3)** – Duolingo-Wunsch umgesetzt: Farben, 3D-Buttons, Maskottchen, Lernpfad, XP, Sterne. Harte Gamification bewusst weggelassen.
- **2026-12-10 (4)** – **Version 2 / großer Umbau:** LearningView-artige Struktur (Sidebar, Themen, Lernziele, Status, Journal, Suche); **48 Lerntexte** mit Beispielen und animierten SVG-Grafiken; **+71 Fragen = 242**; **5 Aufgabentypen** statt nur Freitext; **regelbasierter Lernbegleiter** statt KI (Nutzerentscheidung, Hardware-/Datenschutz-Abwägung); keine Schulbuch-Kopien; komplettes GitHub-Repo (README, ARCHITEKTUR, AI-HANDOFF, LICENSE, .gitignore, CI, Smoke-Test). Alle Tests grün.
- **2026-12-10 (6)** – **Toleranter Antwortvergleich:** Nutzerwunsch „nur ein Buchstabe falsch / kleiner Fehler darf nicht als falsch zählen". Jetzt prüft die App Freitext-Antworten selbst (Zahlen numerisch, Text normalisiert, Levenshtein) und schlägt „Wusste ich" / „Fast" vor. Neuer Knopf **„≈ Fast (kleiner Fehler)"**: keine Lücke, keine Stufe zurück, Wiederholung in 2 Tagen. Hinweise wie „nur 1 Zeichen Unterschied", „Zahl stimmen – Einheit prüfen", „kleiner Zahlenfehler: 5,1 statt 5,0". Auch in der Probe-Arbeit (≈ Fast-Button + Vergleichshinweis). Alle Tests grün.
- **2026-12-10 (5)** – **Version 3 / vollständige Stoffabdeckung:** Nutzer wollte „alles, wirklich alles". Recherchiert: alle Fachlehrpläne der Realschule Jgst. 8 Bayern (22 Fächer inkl. Wahlpflichtgruppen I/II/IIIa/IIIb, Religion/Ethik, IT, Musik, Kunst, Werken, Textiles, Ernährung, Sozialwesen, Sport) sowie die fehlenden Lernbereiche der 7 Hauptfächer (Physik: Mechanik, Elektrizität, Astronomie/Akustik; Mathe: Dreiecke, Kongruenz, Schrägbilder; Deutsch: Szenisch spielen, Grammatik; Geschichte: Kriege; Geo: aktuelle Fragestellung; Bio: Evolution; Chemie: Atombau/PS, Stoffumsatz/Alkane). Neue Dateien `tools/stoff3.py` (15 neue Fächer) und `tools/stoff4.py` (Nachtrag Hauptfächer). **Gesamt: 22 Fächer, 121 Themen, 376 Fragen.** LehrplanPLUS Bayern ist verbindliche Grundlage; andere Bundesländer erfordern eigene Stoffdatei.
