# projekt.md — Personal Learning Platform "Lernpfad"

> **Entry file.** For every new chat: attach this file + "Read projekt.md", plus any photos or notes to integrate.
> Update Section 8 (Status) and Section 9 (Changelog) after every change.
> **State: 2026-12-10 · Version 3 · built, hardened, CI-ready.**

---

## 0. Rules for Every AI Assistant (Read First)

- **Keep answers concise.** Brutally honest, no motivational fluff.
- **Use the structured question tool** for open questions instead of prose walls (unless asked to work autonomously).
- When told "decide yourself", "work autonomously", or "no time limit": decide, implement, and test without asking back.
- **Do not recommend passive re-reading** as a study method. The study tactic in Section 2 is fixed.
- **No AI / no API keys / no local LLM processes.** The coach is intentionally rule-based (Section 6).
- Everything stays local and offline: no account, no upload, no CDN fonts or scripts.
- **Never copy textbook exercises.** All questions are freshly authored (Section 4).
- **Privacy:** no real names, grades, class labels, or teacher messages in tracked files. Keep the repository private.
- **Never edit `index.html` directly** — it is generated. Edit `app.template.html` for UI/logic and `tools/*.py` for curriculum content, then run `python3 tools/build.py` and `node tests/smoke_test.js`.
- Companion docs: `AI-HANDOFF.md` (technical rules), `ARCHITEKTUR.md`, `README.md`.

---

## 1. Goal & Context

Personal learning platform for **one student**: Realschule, Grade 8, Bavaria (Germany).

**Core problem:** Notes are copied from the board in class, then re-read several times at home and forgotten before exams. Substitute lessons created gaps. The missing piece is **understanding and active recall**, not effort.

**Goal (realistic staircase):** first bring all subjects out of failing territory to a **4**, then **3**, long-term **2**. No false promises of jumping to a 2 in a couple of weeks.

**Honest reality check:** Software was never the bottleneck, and clean UI design does not change a grade on its own. Only daily execution of the recall loop over weeks moves grades. Everything else is support.

**Bavarian Realschule promotion rules (for context only):** Promotion depends on the **final annual report card (*Jahreszeugnis*)**. One 6 in a promotion subject or two 5s generally prevent automatic promotion unless conditional promotion (*Vorrücken auf Probe*) or a re-examination (*Nachprüfung*) applies. In Grades 7–9, a *Nachprüfung* requires at least "ausreichend" (4) in all other promotion subjects and is excluded for a 6 in German.
- https://www.gesetze-bayern.de/Content/Document/BayRSO-24
- https://www.gesetze-bayern.de/Content/Document/BayRSO-27
- https://www.km.bayern.de/pdf/1794-1-1

Mid-term grades (*Zwischenzeugnis*) are a snapshot, not the final outcome. **Not legal advice** — binding information comes from the school.

---

## 2. Study Method (Fixed)

1. **Brief explanation** (5–8 lines), read once. Never re-read repeatedly as a main method.
2. **Active recall without looking**: answer from memory via multiple choice, word bank, ordering, canvas sketch, or free text.
3. **Immediate error correction + explanation.**
4. **Spaced repetition on Day 1 / 3 / 7 / 14 / 30** (and Day +2 for minor slips) and before exams.
5. Every miss goes into the **gaps list (*Lückenliste*)** (diagnostic, not punitive).

**Evidence:** Dunlosky et al. 2013 (retrieval + spaced practice = high utility; re-reading/highlighting = low) https://pubmed.ncbi.nlm.nih.gov/26173288/ · Agarwal et al. 2021 https://eric.ed.gov/?id=EJ1319572 · Pre-explanation & feedback https://www.thebehavioralscientist.com/learn/evidence/retrieval-practice

---

## 3. Schedule, Tone & Design (Fixed)

- **2 blocks of 20–25 minutes per day** + 5 minutes in the evening, plus a guilt-free **2-minute emergency mode**.
- **Clear daily agenda** ("Heute: 3 Dinge"), calm layout, no grades, no leaderboards, no countdown timers.
- **Design:** LearningView-inspired hierarchy (left sidebar, subjects → search → topics with learning objectives, difficulty dots, duration, and completion status, timestamped learning journal) paired with calm interactive exercises and toggleable CSS/SVG animations (`prefers-reduced-motion` respected).
- **Intentionally omitted:** lives/hearts, streak-loss penalties, punishment, grades, ads. XP and active days count upward without threatening loss.

---

## 4. Curriculum Sources & Copyright

Because no private OneNote material was shared, the curriculum is built from publicly available sources:

1. **LehrplanPLUS Bavaria, Realschule, Grade 8** — all 22 subject curricula: https://www.lehrplanplus.bayern.de/schulart/realschule
2. **ISB / LehrplanPLUS *Grundlegende Inhalte*** Mathematics 8 (I) and (II/III), *Grundlegende Daten und Begriffe* History 8, Physics 8 formula/quantity overviews
3. Public basic-knowledge PDFs from Bavarian schools and topic overviews (URLs in `tools/stoff2.py`)

**Honest caveat:** No copyrighted textbook problems were copied; all **376 questions** are freshly written. The app cannot know a specific teacher's exact phrasing, experiments, or formulas — **only the student's notebook/OneNote can close that gap** before tests.

**Other German states:** Curricula are state-specific. This platform uses Bavaria/LehrplanPLUS; other states require a dedicated `tools/stoff_<state>.py` module wired into `tools/build.py` (see `AI-HANDOFF.md`).

---

## 5. Curriculum Modules (All Built)

| Subject Group | Topics | Questions | Reference Tables | Source Module(s) |
|---|---|---|---|---|
| Physik (I) | 16 | 75 | 7 | `tools/karten.py`, `stoff2.py`, `stoff4.py`, `stoff5.py`, `stoff6_englisch.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py` |
| Mathematik (I) | 12 | 53 | 10 | `tools/karten.py`, `stoff2.py`, `stoff4.py`, `stoff5.py`, `stoff6_englisch.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py` |
| Deutsch | 9 | 41 | 7 | `tools/karten.py`, `stoff2.py`, `stoff4.py`, `stoff5.py`, `stoff6_englisch.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py` |
| Englisch | 17 | 43 | 10 | `tools/stoff3.py`, `stoff5.py`, `stoff6_englisch.py` |
| Chemie (I) | 10 | 56 | 9 | `tools/karten.py`, `stoff2.py`, `stoff4.py`, `stoff5.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py` |
| Biologie | 7 | 39 | 6 | `tools/karten.py`, `stoff2.py`, `stoff4.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py` |
| Geschichte | 10 | 42 | 4 | `tools/karten.py`, `stoff2.py`, `stoff4.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py` |
| Geographie | 10 | 46 | 10 | `tools/karten.py`, `stoff2.py`, `stoff4.py`, `stoff5.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py` |
| Informationstechnologie (I) | 7 | 18 | 4 | `tools/stoff3.py`, `stoff5.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py` |
| Ethik & Religion (kath./ev.) | 13 | 23 | 6 | `tools/stoff3.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py` |
| Remaining elective/arts/sport subjects (10) | 35 | 57 | — | `tools/stoff3.py` |

**Total: 22 subjects · 146 topics · 493 questions · 73 structured reference tables (all Grade 8 promotion subjects via `tools/stoff5.py`, `stoff6_englisch.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py`).** Topic overview: `docs/stoff-uebersicht.md`. Machine-readable database: `data/karten.json`. Readable subject modules: `stoff/*.md`.

---

## 6. Application (`index.html`) — Feature Summary

- **3-Phase Learning Loop:** (1) Explanation + SVG diagram + example → (2) Active recall without looking across 5 formats → (3) Solution, explanation, rule-based coach, and honest self-rating ("Wusste ich" / "Fast" / "Wusste ich nicht").
- **5 Exercise Formats:** Multiple Choice (*Auswahl*), Word Bank (*Wortbank*), Ordering (*Reihenfolge*), Canvas Sketch (*Skizze* with captured drawing preview in Phase 3), and Free Text (*Freitext* with tolerant comparison supporting numeric equivalence, signs, German umlauts, and chemical subscripts).
- **Views:** *Heute* (3 daily tasks, 2-min mode, upcoming review preview), *Fächer & Themen* (subject filter + topic list), *Suche* (umlaut-normalized search across topics, cards, and custom cards), *Lückenliste*, *Lernjournal*, *Probe-Arbeit* (practice exam graded into gaps via shared `verbuchen()`), *Mitschrieb* (line-by-line + photo import + manual custom cards with direct practice), and *Daten* (validated JSON export/import, storage/quota status, two-step reset).
- **Offline Architecture:** Single HTML file, CSS + JS + JSON inline, `localStorage` (`lernpfad.v2`) with in-memory fallback and quota-error surfacing.

---

## 7. Repository Files & CI

```
projekt.md                    Chat entry point (this file)
README.md                     Overview, quick start, sources, privacy
AI-HANDOFF.md                 Technical rules for AI contributors
ARCHITEKTUR.md                Data model, build, learning logic, design choices
index.html                    BUILT APP → open in browser / GitHub Pages
app.template.html             UI & JS source (edit this, never index.html)
tools/karten.py               Base core-subject cards (171)
tools/stoff2.py               Core texts, 48 topics, 71 extra cards, sources
tools/stoff3.py               15 additional subjects (58 topics, 93 cards)
tools/stoff4.py               15 supplementary core topics (41 cards)
tools/stoff5.py               WPFG I full-year chapters (BEREICHE_MAP) + 17 topics, 43 cards
tools/stoff6_englisch.py      Complete English tenses, forms & reference tables (+7 topics, +19 cards)
tools/stoff7_vorrueckung.py   Reference tables & drills across all promotion subjects (+32 cards, +37 tables)
tools/stoff8_komplett.py      LehrplanPLUS completeness audit across all promotion subjects (+1 topic, +23 cards, +26 tables)
tools/build.py                Generates index.html, data/karten.json, stoff/*.md, docs/
data/karten.json              Machine-readable curriculum database
stoff/*.md                    Readable Markdown modules
docs/stoff-uebersicht.md      Topic overview
tests/smoke_test.js           Node VM DOM regression & smoke test suite
.github/workflows/ci.yml      CI: build parity + JS syntax + smoke tests
.gitignore                    Excludes cache, secrets, editor/OS files
```

---

## 8. STATUS (2026-12-10, Version 4)

- **Fully built, hardened, and tested** (`python3 tools/build.py` + `node tests/smoke_test.js` passing, CI workflow in `.github/workflows/ci.yml`).
- **Curriculum:** All 22 Bavarian Realschule Grade 8 subjects · 146 topics · 493 questions · 73 reference tables across every promotion subject (`stoff5.py`, `stoff6_englisch.py`, `stoff7_vorrueckung.py`, `stoff8_komplett.py`), mobile drawer & bottom bar, Arena.ai Research Dark-Mode default (+ Light toggle), and interactive offline Mini-Erklärvideos.
- **Open:** Teacher-specific phrasing and formulas from the student's notebook/OneNote (must be supplied by the learner); upcoming exam dates noted in earlier sessions (Physics 11.12., German 14.12., Chemistry 18.12.).
- **Next step:** Use daily (2 × 25 min), refine cards from class notebooks after exams.

---

## 9. Changelog

- **2026-12-10 (1)** — Initial project specification, study method, curriculum sources, physics prep module.
- **2026-12-10 (2)** — Initial full build of 7 core subjects (171 cards), `tools/build.py`, `data/karten.json`, `app.template.html`, `index.html`.
- **2026-12-10 (3)** — Added calm Duolingo-inspired UI accents (learning path, XP, stars, colored feedback) without punitive mechanics.
- **2026-12-10 (4)** — Version 2: LearningView-style navigation, 48 learning texts + animated SVGs, +71 cards (242 total), 5 exercise formats, rule-based coach, documentation, and Node smoke tests.
- **2026-12-10 (5)** — Version 3: Full 22-subject Bavarian Realschule Grade 8 coverage (`tools/stoff3.py` + `tools/stoff4.py` → 121 topics, 376 questions).
- **2026-12-10 (6)** — Tolerant free-text answer comparator (`vergleicheAntwort`) and dedicated **"≈ Fast (kleiner Fehler)"** outcome (2-day repeat, no gap, no level reset), including *Probe-Arbeit* integration.
- **2026-12-10 (7)** — **Reliability, grading, UX & docs pass:**
  - Fixed `vergleicheAntwort()` sign collisions (`9` vs `−9`) and chemical subscript matching (`CO2` vs `CO₂`).
  - Fixed `segmente()` abbreviation/coordinate/parenthesis splitting (`z. B.`, `(x|y)`), disabled incompatible format buttons, and graded `wortbank`/`reihenfolge` deterministically against `sess.ziel`.
  - Captured and displayed `Skizze` canvas drawings in Phase 3, cleaned up canvas listeners, and showed actual earned XP on session completion.
  - Added all 13 missing `grafik()` SVG templates (121/121 topics covered), all 22 `symb()` icons, dynamic subject colors and zero-card guard in `renderHeute()`.
  - Added umlaut-normalized search, custom-card search + "Üben" action, shared `verbuchen(k, ok)` in *Probe-Arbeit*, strict JSON import validation + `bild` sanitization, `localStorage` quota error surfacing, and global card-ID collision checks in `tools/build.py`.
  - Fixed content typos across `tools/*.py`, added `.gitignore` and `.github/workflows/ci.yml`, expanded `tests/smoke_test.js`, and translated repository documentation to English.
- **2026-12-10 (8)** — **UI/UX improvements & web-only cleanup:**
  - Added desktop keyboard shortcuts (`Enter` Phase 1→2, `1`–`3` for MC & self-rating, `Ctrl/Cmd+Enter` in free-text mode), auto-focus on `#antwortfeld`, session progress bar, and keyboard-accessible topic tiles (`tabindex="0"`).
  - Placed core sections above the 22-subject list in the sidebar with live due/gap badges, added a `"🎯 Lücken üben"` quick-start button on `Heute`, arranged the 22-subject learning path in an even responsive grid, added subject color accents on topic tiles, and added `@media print` + `"Drucken / PDF"` on topic sheets.
  - Removed temporary Windows `.exe` launcher/release files and reverted to pure standalone web app (`index.html`).
- **2026-12-10 (9)** — **Version 4: WPFG I Grade 8 completion, 3-level hierarchy, Arena.ai Dark Mode & Mini-Erklärvideos:**
  - Added `tools/stoff5.py` with LehrplanPLUS Grade 8 WPFG I expansion (+17 topics, +43 cards across Physics I, Math I, English, IT, Chemistry I, German, Geography) and full-year `BEREICHE_MAP` chapters → **138 topics, 419 questions across 22 subjects**.
  - Added 3-level navigation (`Fach -> Themenbereich -> Unterthemen & Modi`), WPFG I sidebar filter (`Alle 22` toggleable), Arena.ai Research Dark-Mode default (+ Light toggle), structured reading texts with highlighted formulas, upgraded bespoke SVGs for all 57 diagram keys, and interactive 4-step offline Mini-Erklärvideo players.
- **2026-12-10 (10)** — **Mobile Phone UI + Complete English Tenses & Reference Tables:**
  - Added slide-over mobile drawer (`☰ Fächer`), fixed bottom thumb-navigation bar (`.mob-bar`), `16px` mobile inputs (preventing iOS auto-zoom), and 42px+ touch targets.
  - Added `tools/stoff6_englisch.py` (+7 topics, +19 cards → **145 topics, 438 questions**) covering all English tenses (+ / − / ? / short answers / spelling rules / signal words), irregular verbs, modals & substitutes, passive across all tenses, phrasal verbs, linking words, and responsive reference tables (`tabellen` / `.ref-tbl`).
- **2026-12-10 (11)** — **All Grade 8 Promotion Subjects (*Vorrückungsfächer*) + Repo Cleanup:**
  - Added `tools/stoff7_vorrueckung.py` (+32 cards, +37 reference tables → **145 topics, 470 questions, 47 tables**) giving Physik I, Mathematik I, Chemie I, Deutsch, Biologie, Geschichte, Geographie, Informationstechnologie (WPFG I), Ethik, and Religion (kath./ev.) full reference tables and key drills.
  - Updated `tools/build.py` to render reference tables inside `stoff/*.md`; deleted redundant legacy `stoff/physik-thermodynamik.md` and updated all `.md` documentation files.
- **2026-12-10 (12)** — **Full LehrplanPLUS Audit & Completeness Pass (`v2.3.0`):**
  - Audited every official Bavarian Realschule Grade 8 syllabus page (`lehrplanplus.bayern.de`) across all promotion subjects and added `tools/stoff8_komplett.py` (+1 topic, +23 cards, +26 tables → **146 topics, 493 questions, 73 reference tables**).
  - Closed every remaining subtopic gap: Geographie (Hurrikans, Tornados, Blizzards, Erdbeben/Vulkanismus Hawaii, Großlandschaften, Stadtentwicklung Denver/São Paulo, Agrobusiness/Plantagen, Produktketten Smartphone/Jeans, HDI, Ökologischer Fußabdruck, Siegel Fair Trade/FSC/MSC, China/Indien, Aralsee), Chemie I (Linde-Verfahren/Luft, Rutherford, Energiestufen-/Kugelwolkenmodell, Isotope, Wasseranalyse 2:1, Explosionen/Abgaskat), Biologie (Eireifezyklus & Verhütung, Homologie/Analogie/Darwin/Mosaikformen, Destruenten/Biotechnologie/Virenzyklus), Physik I (Akustik Doppler/dB/Hz, Astronomie-Weltbilder), Mathematik I (Haus der Vierecke, Baumdiagramm/Vierfeldertafel), Geschichte (Quellen/Karikaturen/Denkmäler Walhalla, Längsschnitte), Deutsch (Protokoll, Bewerbung, gestörte Kommunikation, Ausnahmeregeln), IT I (DIN 5008/Formatvorlagen), Ethik/Religion (Maslow, Flow, Strafmündigkeit, 4× *sola*, Diakonie, 7 Sakramente).
