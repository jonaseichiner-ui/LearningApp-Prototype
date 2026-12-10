# Lernpfad — Personal Learning Platform

An **offline-capable personal learning platform**: Bavarian Realschule, Grade 8 (Germany).
No account, no server, no ads, no API keys, no external dependencies.
A single HTML file is all you need.

> **In short:** Explain the concept briefly → **recall without looking** → explain mistakes immediately → return on Day 1 / 3 / 7 / 14. Everything else is decoration.

---

## Quick Start

```bash
# Option 1: simply double-click
index.html        # open in any browser — done

# Option 2: local server (e.g., for preview)
python3 -m http.server 8000
# then open http://localhost:8000
```

**Sync progress across devices:** In the app under *Daten* → „JSON herunterladen". On another device under *Daten*, paste the JSON or choose the file.
All data is stored in browser `localStorage`. If blocked (e.g., inside a preview iframe) or if the storage quota is exceeded, an in-memory fallback takes over automatically and surfaces a status warning under *Daten*.

---

## What's Inside

| Area | Feature |
|---|---|
| **Heute** | 3 daily tasks, due cards first, 2-minute emergency mode, "what's coming back" preview |
| **Fächer & Themen** | 3-level WPFG I hierarchy: Subject (filtered to WPFG I by default, toggleable to all 22) → Full-Year Chapter (*Themenbereich*) → Subtopic & Mode Selection |
| **Reading Texts, Tables & Mini-Videos** | 146 structured explanations in plain German, 73 comprehensive reference tables across all Grade 8 promotion subjects, upgraded dark/light SVGs, and interactive 4-step offline "Mini-Erklärvideo" players |
| **Exercise Formats** | Multiple Choice (*Auswahl*), Word Bank (*Wortbank*), Ordering (*Reihenfolge*), Canvas Sketch (*Skizze*), Free Text (*Freitext*) — freely selectable per card when supported |
| **Tolerant Answer Check** | Compares free-text answers against the solution (numeric equivalence, sign & chemical subscript awareness, normalized text, Levenshtein distance): suggests "Passt" or "Fast richtig" with hints. Small mistakes count as **„Fast“** — no gap created, repeated in 2 days |
| **Learning Coach** | Rule-based coach: responds to mistakes, links back to the explanation, announces the next review interval. **No AI, no API key** |
| **Spaced Repetition** | 1 / 3 / 7 / 14 / 30 days; "missed" → level 0, due tomorrow; "Fast (kleiner Fehler)" → level kept, due in 2 days |
| **Gaps List (*Lücken*)** | Automatically populated, grouped by subject, closes upon the first correct answer |
| **Learning Journal** | Chronological activity log with timestamps |
| **Practice Exam (*Probe-Arbeit*)** | 5/10/15 questions without answers, followed by honest self-grading → output as **gaps to study instead of grades** |
| **Notes Import (*Mitschrieb*)** | Line-by-line text → 2 cards per line (recall + why-question), photo → sketch drill, plus custom cards with direct "Üben" practice |
| **Data (*Daten*)** | Validated JSON export/import, two-step reset confirmation, live storage/quota status |

**Scope:** 22 subjects (15 WPFG I focus subjects highlighted by default) · 146 topics · **493 study cards** · **73 reference tables**.

| Group | Subjects |
|---|---|
| **Core Subjects** | Physik, Mathematik, Deutsch, Geschichte, Geographie, Biologie, Chemie |
| **Foreign Languages** | Englisch (mandatory), Französisch (WPFG IIIa) |
| **Economics & Law** | Wirtschaft & Recht, BwR/Rechnungswesen (WPFG II) |
| **Religion / Ethics** | Religion (kath.), Religion (ev.), Ethik (alternative) |
| **Digital** | Informationstechnologie (modular 5–10) |
| **Arts & Crafts** | Musik, Kunst, Werken, Textiles Gestalten |
| **Health & Social** | Ernährung & Gesundheit, Sozialwesen, Sport (WPFG IIIb / general) |

---

## Why This Study Method?

| Method | Effectiveness |
|---|---|
| Retrieval Practice / Self-Explanation | High utility |
| Distributed / Spaced Practice | High utility |
| Re-reading, Highlighting, Summarizing | Low utility |

References: [Dunlosky et al. 2013](https://pubmed.ncbi.nlm.nih.gov/26173288/), [Agarwal et al. 2021](https://eric.ed.gov/?id=EJ1319572), [Overview with feedback / pre-explanation](https://www.thebehavioralscientist.com/learn/evidence/retrieval-practice).

Therefore: **one brief explanation first, then active recall**. Anyone who doesn't understand something gets an explanation right away — but the question comes first rather than reading notes five times.

---

## Repository Structure

```
index.html                 BUILT APP · standalone · GitHub Pages ready
app.template.html          UI source (edit this, never index.html directly)
projekt.md                 Entry point for new chats: "Read projekt.md"
AI-HANDOFF.md              Technical rules for AI contributors
ARCHITEKTUR.md             Data model, build pipeline, learning logic, design decisions
README.md                  This file
tools/
  karten.py                Base questions for the 7 core subjects (171 cards)
  stoff2.py                Core subject texts & 48 topics + 71 extra cards
  stoff3.py                15 additional subjects (English to Sport): 58 topics, 93 cards
  stoff4.py                Supplementary core curriculum topics: 15 topics, 41 cards
  stoff5.py                WPFG I Grade 8 full-year chapters (BEREICHE_MAP) + expansion (17 topics, 43 cards)
  stoff6_englisch.py       Complete English tenses, all forms (+/-/ ?), irregular verbs, modals, passive & reference tables (+7 topics, +19 cards)
  stoff7_vorrueckung.py    Complete reference tables & drills across all Grade 8 promotion subjects (+32 cards, +37 tables)
  stoff8_komplett.py       LehrplanPLUS completeness audit across all promotion subjects (+1 topic, +23 cards, +26 tables)
  build.py                 Generates index.html, data/karten.json, stoff/*.md, docs/
data/karten.json           Machine-readable curriculum database (22 subjects)
stoff/*.md                 Human-readable Markdown study modules (generated per subject)
docs/stoff-uebersicht.md   Topic overview
tests/smoke_test.js        Node VM DOM test suite covering all views and flows
.github/workflows/ci.yml   CI: build verification + JS syntax check + smoke tests
.gitignore                 Ignores Python cache, secrets, editor/OS artifacts
```

### Modifying Content or UI

```bash
# 1. Edit app.template.html or tools/*.py
# 2. Rebuild generated files
python3 tools/build.py
# 3. Run the test suite
node tests/smoke_test.js
```

`index.html` is **overwritten** on build — never edit it directly. UI changes belong in `app.template.html`.

---

## Curriculum Sources & Copyright

Based on **publicly available** materials:

- [LehrplanPLUS Bavaria, Realschule, Grade 8](https://www.lehrplanplus.bayern.de/schulart/realschule) — subject curricula across **all 22 subjects** including elective groups I/II/IIIa/IIIb, Religion/Ethics, IT, Music, Art, Crafts, Textiles, Nutrition & Health, Social Studies, and Sport
- ISB / LehrplanPLUS: *Grundlegende Inhalte* Mathematics 8 (I) and (II/III), *Grundlegende Daten und Begriffe* History 8
- Publicly accessible basic-knowledge PDFs from Bavarian schools and topic overviews (links in `tools/stoff2.py`)

**Note on other German states:** Curricula vary by state — this platform targets **Bavaria / LehrplanPLUS**. Other states require a dedicated curriculum module (see `AI-HANDOFF.md`).

**No exercises were copied from copyrighted textbooks.** All 376 questions are freshly written. The platform does not replace the student's own notebook/OneNote: exact phrasing, experiments, and formulas used by the teacher must be checked before exams.

---

## Design

The information architecture draws on [LearningView](https://www.learningview.org/) (Subjects → Topics → Learning Objectives → Tasks, Status, Learning Journal, Difficulty Dots, Time Estimates), paired with calm, friendly exercise formats. **Intentionally omitted:** hearts/lives, streak-loss penalties, grades, leaderboards, timers. Rationale in `ARCHITEKTUR.md`.

Animations are pure CSS/SVG, can be toggled off in the UI, and respect `prefers-reduced-motion`.

---

## Privacy & Known Limitations

- No personal names, grades, class labels, or teacher messages in any tracked files. **Keep the repository private.**
- No API keys, no network calls, no CDN fonts or scripts.
- Uploaded photos are **not OCR-parsed** — they become sketch-recall exercises (restricted to safe image data URLs).
- Multiple-choice distractors are drawn automatically from other cards and can occasionally sound mismatched — switch to *Freitext* whenever needed.
- Free-text answers get a **tolerant comparison hint**, not an automatic final grade: honest self-assessment remains with the learner.
- Preview iframes may block `localStorage` → progress then lives in memory until reload unless exported as JSON.

---

## License

Code: MIT (see `LICENSE`). Curriculum content is newly authored; official curricula and linked resources remain subject to their respective publishers' terms.
