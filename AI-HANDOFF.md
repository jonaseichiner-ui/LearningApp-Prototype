# AI-HANDOFF — Technical Guide for AI Assistants / New Chats

> **Read first.** In a new chat, the user attaches `projekt.md` and says "Read projekt.md".
> This file complements `projekt.md` with technical rules. On any conflict, `projekt.md` wins.

## 1. Learner Profile

One student, Realschule Grade 8, Bavaria (Germany). Several subjects need recovery.
**Core issue:** Notes are copied in class, re-read passively at home, and forgotten before tests.
**Implication:** Do not generate more passive reading material. Follow: brief explanation → recall without looking → immediate explanation of mistakes → spaced repetition.

## 2. Communication Preferences (Explicit User Requirements)

- **Keep answers concise.** Friendly German *Du*-form in user-facing German study UI; match the user's language in chat.
- **Use the structured question tool** for clarifying questions instead of burying questions in prose (except when the user explicitly requests autonomous work).
- **Be brutally honest:** no empty encouragement ("you'll easily get a 2"), no sugarcoating grades or gamification.
- Do not re-ask questions already settled in `projekt.md`.
- When the user says "decide yourself", "no time limit", or "work autonomously" → decide, implement, verify, and report concisely.

## 3. Never Do These

- ❌ Never edit `index.html` directly — `tools/build.py` overwrites it. Edit `app.template.html`.
- ❌ Never recommend passive re-reading, highlighting, or summarizing as a primary study method.
- ❌ Never add lives/hearts, streak-loss penalties, grades, leaderboards, or countdown timers (rationale in `ARCHITEKTUR.md` §8).
- ❌ Never write API keys, `.env` secrets, or personal data (names, grades, class labels, teacher messages) into the repo.
- ❌ Never add external CDNs, remote fonts, scripts, trackers, or network calls. The app must run 100% offline.
- ❌ Never copy exercises from copyrighted textbooks. All cards must be freshly authored.
- ❌ Never add an AI/LLM backend for the coach without explicit user approval. The coach is intentionally rule-based.
- ❌ Never declare the curriculum "complete" for exams — the official curriculum is the baseline, while the teacher's actual notebook/OneNote material determines test specifics.

## 4. Common Engineering Tasks

### Adding or Fixing Curriculum Content
1. Pick the right file: `tools/karten.py` (core base), `tools/stoff2.py` (core texts & extras), `tools/stoff3.py` (15 additional subjects), `tools/stoff4.py` (supplementary core curriculum).
2. Add a card: `K("unique-id", "typ", "topic", "Question?", "Answer.", "Explanation.")`
   - In `stoff2.EXTRA`, `stoff3.KARTEN_EXTRA`, and `stoff4.KARTEN_ZUSATZ`, the 3rd argument is the **topic ID** (e.g., `"ma-funktionen"`).
   - In `karten.py`, it is a legacy topic string mapped via `stoff2.ZUORDNUNG`.
   - IDs must be globally unique across all 22 subjects (`tools/build.py` rejects duplicates).
3. Add a topic: entry in `THEMEN` / `THEMEN_EXTRA` / `THEMEN_ZUSATZ` with `id`, `titel`, `lernziel`, `text` (5–8 lines with `\n`), `beispiel`, `grafik`, `dauer`, `niveau`.
   - `grafik` must match a template case in `app.template.html` → `grafik()`.
4. Run `python3 tools/build.py` → `node tests/smoke_test.js`.

### Updating the UI or Study Logic
Edit `app.template.html` → `python3 tools/build.py` → `node tests/smoke_test.js`.
Preserve the `{{STOFF_JSON}}` placeholder inside `<script id="stoff-data" type="application/json">{{STOFF_JSON}}</script>`.

### Adding an Exercise Format
Update `app.template.html` across: `defaultFormat()`, `vorbereitenFormat()`, `formatKnopf()` list in `renderSession()`, Phase 2 `renderSession()`, and `case 'pruefen'` in the click handler. Auto-fall back to `frei` when a card does not fit the format, disable unavailable format buttons, and add coverage in `tests/smoke_test.js`.

### Preserving User Progress
Export JSON under *Daten* → import on the new device/chat. Never commit personal progress JSON into curriculum files.

## 5. Recommended Reading Order

1. `projekt.md` — Goals, method, rules, status, changelog
2. `AI-HANDOFF.md` — This file
3. `ARCHITEKTUR.md` — Data model, build, learning logic, design choices
4. `README.md` — Overview, quick start, sources
5. `tools/build.py` — Build & validation script
6. `tools/karten.py`, `tools/stoff2.py`, `tools/stoff3.py`, `tools/stoff4.py` — Curriculum data
7. `app.template.html` — UI and application logic

## 6. Current State (2026-12-10, Version 3)

- **Built and tested:** 22 subjects (15 WPFG I focus subjects toggleable to all 22) · 146 topics · 493 questions · 73 structured reference tables across all Grade 8 promotion subjects · 3-level hierarchy (`Fach -> Themenbereich -> Unterthemen/Modi`) · Phone-first drawer & bottom bar · Arena.ai Research Dark-Mode default (+ Light toggle) · 3-phase learning loop · 5 exercise formats · rule-based coach · structured reading texts + upgraded SVG diagrams + interactive 4-step offline Mini-Erklärvideos · umlaut-normalized search · learning journal · gaps list · practice exam (*Probe-Arbeit*) · notes import · validated JSON export/import & quota handling.
- **Curriculum files:** `tools/karten.py` (171 base cards), `tools/stoff2.py` (48 topics + 71 extra cards), `tools/stoff3.py` (15 additional subjects, 58 topics, 93 cards), `tools/stoff4.py` (supplementary core topics, 15 topics, 41 cards), `tools/stoff5.py` (WPFG I full-year chapters `BEREICHE_MAP` + 17 topics, 43 cards), `tools/stoff6_englisch.py` (complete English tenses, forms & tables, +7 topics, +19 cards), `tools/stoff7_vorrueckung.py` (reference tables & drills across all promotion subjects, +32 cards, +37 tables), `tools/stoff8_komplett.py` (LehrplanPLUS completeness audit across all promotion subjects, +1 topic, +23 cards, +26 tables).
- **Bavaria / LehrplanPLUS** is the baseline. Other German states require a separate `tools/stoff_<state>.py` module wired into `tools/build.py`.
- **Open items:** Teacher-specific wording/formulas from the learner's notebook/OneNote (only the learner can supply these).
- **Known limits:** No OCR for photos; MC distractors are sampled from other cards; free-text comparison is advisory (self-rating stays with the user); preview iframes may block `localStorage`.

## 7. When the User Says "Build / Fix Everything Autonomously"

Do not ask unnecessary questions. Work autonomously, update all affected files (including `projekt.md` status + changelog), run `python3 tools/build.py` and `node tests/smoke_test.js`, and summarize concisely — including an honest note on what software alone cannot do for grades.
