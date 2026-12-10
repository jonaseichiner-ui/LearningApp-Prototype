# Architecture

Updated: 2026-12-10 · Version 3

## 1. Core Principle

**One file, zero dependencies.** `index.html` bundles all CSS, JavaScript, and the entire curriculum database as inline JSON. It works via double-click (`file://`), on any static HTTP server, and on GitHub Pages. There is no npm runtime dependency, no JS framework, no runtime bundler, and no network requests.

The build step is intentionally simple: a Python script injects JSON into an HTML template. This allows any contributor or AI assistant to understand and modify the project immediately.

```
tools/karten.py   ─┐
tools/stoff2.py   ─┤
tools/stoff3.py   ─┼─→ tools/build.py ─→ data/karten.json
tools/stoff4.py   ─┤                   ├─→ stoff/<subject>.md
tools/stoff5.py   ─┤                   ├─→ docs/stoff-uebersicht.md
tools/stoff6_englisch.py   ─┤          └─→ index.html   (template + inline JSON)
tools/stoff7_vorrueckung.py ─┤
tools/stoff8_komplett.py   ─┤
app.template.html ┘
```

`index.html` is **generated**. Never edit it directly.

**Curriculum modules:**
- `tools/karten.py`: 171 base cards for the 7 core subjects (3rd positional arg = legacy topic string mapped via `ZUORDNUNG`).
- `tools/stoff2.py`: 48 topics with learning texts + 71 extra cards for the 7 core subjects (3rd arg = topic ID).
- `tools/stoff3.py`: 15 additional subjects (English through Sport) via `FAECHER_EXTRA`, `THEMEN_EXTRA`, `KARTEN_EXTRA`.
- `tools/stoff4.py`: Supplementary core-subject curriculum areas (Physics mechanics/electricity/astronomy/acoustics, Math triangles/congruence, German drama/grammar, History wars, Geo current issues, Biology evolution, Chemistry atomic structure/alkanes).
- `tools/stoff5.py`: Grade 8 WPFG I curriculum expansion (+17 topics, +43 cards across Physics I, Math I, English, IT, Chemistry I, German, Geography), `WPFG1_FAECHER`, and full-year chapter groupings (`BEREICHE_MAP`).
- `tools/stoff6_englisch.py`: Complete English tenses, forms (`+`/`−`/`?`), irregular verbs, modals & substitutes, passive across tenses, phrasal verbs, linking words, and reference tables (+7 topics, +19 cards, 10 tables).
- `tools/stoff7_vorrueckung.py`: Comprehensive reference tables & drills across all Grade 8 promotion subjects — Mathematik I, Physik I, Chemie I, Deutsch, Biologie, Geschichte, Geographie, Informationstechnologie, Ethik & Religion (+32 cards, +37 tables).
- `tools/stoff8_komplett.py`: Full LehrplanPLUS audit completeness pass across all Grade 8 promotion subjects — Hurrikan/Tornado/Blizzard, Aralsee, Produktketten/HDI/Fußabdruck, Linde-Verfahren, Rutherford/Isotope, Eireifezyklus/Homologie/Darwin, Akustik/Astronomie, Protokoll/Ausnahmeregeln, Maslow/Reformation/Sakramente (+1 topic, +23 cards, +26 tables).

**Other German states:** Create `tools/stoff_<state>.py` following the structure of `tools/stoff3.py` and import it in `tools/build.py`.

---

## 2. Data Model (`data/karten.json`)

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

**Authoring rules:**
- `topic` links every card to a single topic. `tools/stoff2.py` → `ZUORDNUNG` maps legacy `thema` strings; `DEFAULT` catches leftovers. New cards set `topic` directly.
- `typ` determines the default exercise format: `definition|merksatz|fehler|anwendung` → Multiple Choice, `warum` → Free Text, `versuch|rechnen|methode` → Ordering (automatically falling back to Free Text when an answer does not yield 2–7 segments).
- Card IDs must be **globally unique across all subjects**; `tools/build.py` validates global uniqueness and fails on duplicates.
- A topic's `text` is a concise explanation separated by `\n` paragraphs — keep it short so it is read once before recall.

---

## 3. Application State (`localStorage`, key `lernpfad.v2`)

```jsonc
{
  "fortschritt": { "<cardId>": { "level":0, "due":"2026-12-11", "richtig":0, "falsch":0 } },
  "luecken":     [ { "cardId":"…", "fach":"…", "frage":"…", "seit":"…", "geschlossen":false } ],
  "eigene":      [ { … card from notes import or manual entry … } ],
  "tage":        { "2026-12-10": 3 },
  "journal":     [ { "d":"…", "z":"18:42", "fach":"…", "frage":"…", "ok":true } ],
  "xp": 0,
  "bewegung": true
}
```

- `level` 0–5 maps to review intervals `[1, 3, 7, 14, 30]` days.
- "Wusste ich" (`ok === 1`): `level + 1`, `due = today + STUFEN[level - 1]`, closes any open gap, +15 XP.
- "Fast (kleiner Fehler)" (`ok === 2`): keeps `level`, `due = today + 2 days`, creates **no** gap, +12 XP.
- "Wusste ich nicht" (`ok === 0`): `level = 0`, `due = tomorrow`, opens a gap if none exists, +5 XP.
- Both regular study sessions and *Probe-Arbeit* self-grading route through shared `verbuchen(k, ok)` so progress, spaced repetition, journal, and gaps stay consistent.
- `laden()` / `speichern()` guard against blocked `localStorage` and `QuotaExceededError` via `memState` fallback and surface `speicherFehler` in the *Daten* view and import notifications.
- `normalisieren()` validates plain-object structure, field types, and sanitizes imported `bild` URLs (`sicheresBild()`, allowing only `data:image/(png|jpeg|jpg|gif|webp);base64,...`).

---

## 4. Three-Phase Learning Loop

| Phase | Content | Learning Principle |
|---|---|---|
| 1 | Topic explanation + SVG diagram + example + optional "in your own words" | Brief initial explanation, **once** |
| 2 | Question answered without looking. Selectable format: MC / Word Bank / Ordering / Sketch / Free Text | **Retrieval Practice** |
| 3 | User answer (or captured canvas PNG), model answer, explanation, coach feedback, honest self-rating | **Immediate Feedback** |
| ⟳ | Scheduled for Day 1 / 3 / 7 / 14 / 30 (or Day +2 for "Fast") | **Distributed Practice** |

"Ich weiß gar nichts" jumps straight to Phase 3 and flags the card as a gap without sugarcoating.

**Tolerant Answer Comparison (`vergleicheAntwort`, rule-based):**
- Normalizes Unicode minus (`−` → `-`) and chemical subscripts (`₀–₉` → `0–9`) before numeric extraction so `"CO2"` matches `"CO₂"` while `"9"` vs `"−9"` is **never** falsely marked as matching.
- Compares numbers numerically (`5,0 == 5`, `12.5 == 12,5`) while preserving signs.
- Normalizes German umlauts/ß (`ä→ae`, `ö→oe`, `ü→ue`, `ß→ss`) and exponents (`²→2`, `³→3`), then evaluates remaining character differences with Levenshtein distance.
- Returns `{ stufe: 'stimmt' | 'fast' | 'offen', hinweis }` as an advisory hint; final self-rating stays with the learner.

**Queue Builder (`bauQueue(n, fachId, themaId)`):** due cards (oldest first) → open gaps → unseen cards → pool backfill.

---

## 5. Exercise Formats (All Generated Without AI)

| Format | Generation | Safeguards & Limits |
|---|---|---|
| Multiple Choice (*Auswahl*) | Correct answer + 2 deduplicated distractors of similar length from the same subject (cross-subject fallback if needed) | Disabled if fewer than 2 distractors exist; user can switch to *Freitext* anytime |
| Word Bank (*Wortbank*) | Splits `antwort` into 3–14 tokens, shuffled | Disabled on cards outside 3–14 words; falls back to *Freitext* when set as default |
| Ordering (*Reihenfolge*) | Splits on `→`, ` \| `, `;`, `. `, or numbered list items (`1. `) while protecting abbreviations (`z. B.`, `u. a.`, `d. h.`, `v. a.`) | Disabled when `< 2` or `> 7` steps; exact match verified against unshuffled `sess.ziel` |
| Sketch (*Skizze*) | HTML Canvas (mouse + touch; document listeners cleaned up between renders), PNG captured via `toDataURL` into Phase 3 | Self-assessed alongside the topic diagram |
| Free Text (*Freitext*) | Textarea + `vergleicheAntwort` advisory feedback | Always available |

---

## 6. Rule-Based Learning Coach

`coach(text)` renders a speech bubble; `spruchCoach()` selects messages deterministically by phase, past mistakes, and outcome (`stimmt`, `fast`, `offen`).

**No AI by design:** An API key inside a static HTML file or GitHub repo is exposed; cloud AI breaks the offline/privacy guarantee; local 7–8B LLMs require running Ollama as a separate process and provide less reliable exam explanations than the curated `erklaerung` fields.

---

## 7. Diagrams, Icons & Animations

`grafik(id, titel)` renders inline SVGs covering all 22 subjects and all 121 topics (`teilchen`, `kreislauf`, `messung`, `schritte`, `koordinaten`, `zeit`, `text`, `computer`, `geld`, `recht`, `glueck`, `musik`, `bild`, `werk`, `ball`, `stoff`, `sprache`, `zeitung`, `rechnen`, plus generic fallback). `symb(fid)` maps all 22 subject IDs to distinct icons, and `renderHeute()` uses each subject's `farbe`.

Animations use pure CSS keyframes with `.anim`; `body.bewegung-aus .anim` and `@media (prefers-reduced-motion)` disable them.

---

## 8. Design Decisions

| Decision | Rationale |
|---|---|
| LearningView-inspired structure (sidebar, search, learning objectives, status, journal) | Requested layout emphasizing clarity over gimmickry |
| Calm Duolingo-inspired cues (learning path nodes, XP, stars, colored feedback) | Motivational structure without stressful game loops |
| **No lives, no streak loss, no grades** | Punitive mechanics are the primary churn driver for struggling students |
| No textbook exercises copied | Copyright compliance; teacher-specific phrasing still lives in the student's notebook |
| Single standalone HTML file | Runs anywhere without installation |
| `.gitignore` + CI workflow | Safe sharing and automated regression verification |

---

## 9. Tests & CI

`tests/smoke_test.js` runs `index.html`'s inline JS inside a Node VM DOM harness and verifies embedded JSON parity with `data/karten.json`, syntax validity, all views, all 146 topic SVGs, the 3-level WPFG I hierarchy, mobile drawer/bottom-bar, reference tables across promotion subjects, Mini-Erklärvideo player controls, the 3-phase loop, keyboard shortcuts, gap-drill quick launch, all 5 formats, coordinate/abbreviation edge cases in `Reihenfolge`, `vergleicheAntwort` (including sign and chemical formula checks), search with umlaut normalization and custom cards, practice exams, JSON validation/image sanitization, storage quota warnings, and curriculum consistency.

```bash
python3 tools/build.py
node tests/smoke_test.js
```

`.github/workflows/ci.yml` runs the build parity check (`git diff --exit-code`), inline JS `node --check`, and `node tests/smoke_test.js` on every push and pull request.
