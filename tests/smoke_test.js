/*
 * Smoke & regression test suite for the learning platform — no browser, no dependencies.
 *
 * Run from repository root:   node tests/smoke_test.js
 *
 * Executes the inline JavaScript from index.html in a minimal Node DOM harness
 * and verifies all views, the 3-phase learning loop, all 5 exercise formats,
 * tolerant answer comparison, search, gaps, journal, practice exams, import,
 * JSON export/import validation, persistence error handling, and curriculum consistency.
 */
'use strict';
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].map(m => m[1]);
if (scripts.length !== 2) throw new Error('Expected 2 script tags (JSON + app script), found: ' + scripts.length);

// Verify inline JS parses cleanly as a script
new vm.Script(scripts[1], { filename: 'app.js' });

// Verify index.html embedded JSON matches data/karten.json
const kartenJson = fs.readFileSync(path.join(__dirname, '..', 'data', 'karten.json'), 'utf8');
if (JSON.stringify(JSON.parse(scripts[0])) !== JSON.stringify(JSON.parse(kartenJson))) {
  throw new Error('Embedded JSON in index.html differs from data/karten.json — run python3 tools/build.py');
}

const ids = {}, handlers = {}, storage = {};
let storageMode = 'normal'; // 'normal' | 'blocked' | 'quota'
const ctxStub = {
  lineWidth: 0, lineCap: '', strokeStyle: '',
  beginPath() {}, moveTo() {}, lineTo() {}, stroke() {}, clearRect() {}
};
function mkEl(id) {
  return {
    id, innerHTML: '', value: '', textContent: '', files: [], dataset: {}, style: {}, disabled: false,
    selectionStart: 0, appendChild() {}, removeChild() {}, click() {}, closest() { return null; },
    focus() {}, setSelectionRange() {}, addEventListener() {}, getContext() { return ctxStub; },
    toDataURL() { return 'data:image/png;base64,iVBORw0KGgo='; },
    getBoundingClientRect() { return { left: 0, top: 0, width: 640, height: 220 }; },
    classList: { toggle() {}, add() {}, remove() {} }
  };
}
ids['stoff-data'] = mkEl('stoff-data'); ids['stoff-data'].textContent = scripts[0];
ids['app'] = mkEl('app'); ids['suche'] = mkEl('suche');

const sandbox = {
  console,
  document: {
    getElementById(id) { if (!ids[id]) ids[id] = mkEl(id); return ids[id]; },
    addEventListener(t, f) { handlers[t] = f; },
    querySelectorAll() { return []; },
    createElement() { return mkEl('tmp'); },
    body: { appendChild() {}, removeChild() {}, classList: { toggle() {}, add() {}, remove() {} } }
  },
  window: { scrollTo() {}, addEventListener() {}, removeEventListener() {} },
  localStorage: {
    getItem(k) {
      if (storageMode === 'blocked') throw new Error('SecurityError');
      return storage[k] || null;
    },
    setItem(k, v) {
      if (storageMode === 'blocked') throw new Error('SecurityError');
      if (storageMode === 'quota' && k !== '__t') {
        const err = new Error('QuotaExceededError'); err.name = 'QuotaExceededError'; throw err;
      }
      storage[k] = v;
    },
    removeItem(k) { delete storage[k]; }
  },
  Blob: function () {}, URL: { createObjectURL() { return 'blob:x'; }, revokeObjectURL() {} },
  FileReader: function () {},
  Date, Math, JSON, String, Number, Array, Object, parseInt, parseFloat, setTimeout, isFinite
};
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(scripts[1], sandbox, { filename: 'app.js' });

let fehler = 0;
function click(d, disabled) {
  handlers.click({ target: { closest() { return { dataset: d, disabled: !!disabled }; } } });
}
function input(id, val) { handlers.input({ target: { id, value: val, selectionStart: val.length } }); }
function val(id, v) { ids[id] = ids[id] || mkEl(id); ids[id].value = v; }
function check(name, ...needles) {
  const h = ids['app'].innerHTML;
  for (const n of needles) {
    if (!h.includes(n)) { console.error('FAIL ' + name + ': "' + n + '" missing\n' + h.slice(0, 400)); fehler++; return; }
  }
  console.log('OK  ' + name + '  (' + h.length + ' chars)');
}
function assert(cond, msg) { if (!cond) { console.error('FAIL: ' + msg); fehler++; } }

/* ---------- Overview ---------- */
check('Heute', 'Aktuelles · 3 Dinge', 'Dein Lernpfad', 'Lernbegleiter', 'So lernst du hier');

/* ---------- LearningView hierarchy: Subject -> Search -> Topic ---------- */
click({ act: 'lernen', fach: 'mathematik' });
check('Fach Mathematik', 'Thema in Mathematik suchen', 'Themen · Lernziele', 'Lineare Funktionen', 'Bruchterme');
input('fachsuche', 'Bruch');
assert(ids['themenliste'].innerHTML.includes('Bruchterme'), 'Subject search did not match Bruchterme');
assert(!ids['themenliste'].innerHTML.includes('Lineare Funktionen'), 'Subject search did not filter out unrelated topics');
input('fachsuche', 'Lösung');
assert(ids['themenliste'].innerHTML.includes('Gleichungen'), 'Subject search should normalize umlauts');
console.log('OK  Subject search filters & normalizes umlauts');
input('fachsuche', '');
click({ act: 'thema', fach: 'mathematik', tid: 'ma-funktionen' });
check('Topic page', 'Kurz erklärt', 'Lernziel:', 'Beispiel:', 'Fragen zu diesem Thema', 'grafik');

/* ---------- All 138 topics have explicit SVG graphics (no fallback to generic Lerntext) ---------- */
const db = JSON.parse(scripts[0]);
for (const f of db.faecher) {
  for (const t of f.themen) {
    click({ act: 'thema', fach: f.id, tid: t.id });
    assert(!ids['app'].innerHTML.includes('aria-label="Lerntext"'),
      'Topic ' + f.id + '/' + t.id + ' fell back to generic Lerntext SVG for grafik=' + t.grafik);
    assert(!ids['app'].innerHTML.includes('aria-label="' + t.titel + '"'),
      'Topic ' + f.id + '/' + t.id + ' hit default SVG fallback for grafik=' + t.grafik);
  }
}
console.log('OK  All ' + db.faecher.reduce((n, f) => n + f.themen.length, 0) + ' topics map to explicit SVG graphics');

/* ---------- 3-level hierarchy, Mini-Erklärvideo, Theme & WPFG I toggle ---------- */
click({ act: 'lernen', fach: 'physik' });
check('Physik full-year areas', 'Thermodynamik (Wärmelehre)', 'Mechanik &amp; Energie', 'Elektrizitätslehre');
click({ act: 'bereich', fach: 'physik', bid: 'ph-thermo' });
check('Area selection screen (Thermodynamik)', 'Unterthemen auswählen', 'Anomalie des Wassers', 'Themenbereich abfragen');
click({ act: 'thema', fach: 'physik', tid: 'ph-anomalie' });
check('Mini-Erklärvideo player', 'Mini-Erklärvideo', 'Schritt 1 / 4', 'Ausführlicher Lesetext');
click({ act: 'vid-next' });
check('Video step advances', 'Schritt 2 / 4', '2 · Kernprinzip');
click({ act: 'vid-step', step: '3' });
check('Video direct step jump', 'Schritt 4 / 4', '4 · Beispiel zum Merken');
click({ act: 'vid-prev' });
check('Video prev step', 'Schritt 3 / 4');
click({ act: 'bereich-ueben', fach: 'physik', bid: 'ph-thermo' });
check('Area quiz starts session', 'Kurz einordnen', 'Physik');

assert(ids['fachnav'].innerHTML.includes('Englisch') && !ids['fachnav'].innerHTML.includes('Sozialwesen'),
  'Default sidebar should focus on WPFG I subjects');
click({ act: 'wpfg-toggle' });
assert(ids['fachnav'].innerHTML.includes('Sozialwesen'), 'Toggling Alle 22 should show non-WPFG I subjects');
click({ act: 'wpfg-toggle' });
assert(!ids['fachnav'].innerHTML.includes('Sozialwesen'), 'Toggling back should restore WPFG I filter');
click({ act: 'theme' });
assert(ids['theme-toggle'].textContent.includes('Hell'), 'Theme toggle should switch to Hell');
click({ act: 'theme' });
assert(ids['theme-toggle'].textContent.includes('Dunkel'), 'Theme toggle should switch back to Dunkel');

/* ---------- Complete English & all Vorrückungsfach reference tables + mobile drawer ---------- */
click({ act: 'lernen', fach: 'englisch' });
check('Englisch full-year areas', 'Alle Zeitformen', 'Phrasal Verbs');
click({ act: 'thema', fach: 'englisch', tid: 'en-tenses-present' });
check('Englisch Simple Present table', 'ref-tbl', 'Signalwörter', 'doesn&#39;t play');
click({ act: 'thema', fach: 'mathematik', tid: 'ma-vierecke' });
check('Mathe Vierecke reference table', 'ref-tbl', 'Gleichschenkl. Trapez');
click({ act: 'thema', fach: 'chemie', tid: 'ch-stoffe' });
check('Chemie Nachweisreaktionen table', 'ref-tbl', 'Glimmspanprobe', 'Kalkwasserprobe');
click({ act: 'thema', fach: 'biologie', tid: 'bi-medizin' });
check('Biologie Impfen table', 'ref-tbl', 'Aktive Immunisierung', 'Passive Immunisierung');
click({ act: 'thema', fach: 'informationstechnologie', tid: 'it-tabellen' });
check('IT Tabellenkalkulation table', 'ref-tbl', '$A$1', 'WENN-Funktion');
click({ act: 'thema', fach: 'geographie', tid: 'geo-stuerme' });
check('Geographie Hurrikan/Tornado/Blizzard', 'ref-tbl', 'Hurrikan', 'Tornado', 'Blizzard');
click({ act: 'thema', fach: 'geographie', tid: 'eo-russland' });
check('Geographie Aralsee table', 'ref-tbl', 'Aralsee');
click({ act: 'thema', fach: 'chemie', tid: 'ch-trennen' });
check('Chemie Linde-Verfahren table', 'ref-tbl', 'Linde-Verfahren', '−196 °C');
click({ act: 'thema', fach: 'chemie', tid: 'ch-atom' });
check('Chemie Rutherford & Isotope table', 'ref-tbl', 'Rutherford', 'Isotope');
click({ act: 'thema', fach: 'biologie', tid: 'bi-entwicklung' });
check('Biologie Eireifezyklus & Verhütung table', 'ref-tbl', 'Eireifezyklus', 'Kondom');
click({ act: 'thema', fach: 'physik', tid: 'ph-akustik' });
check('Physik Akustik Doppler table', 'ref-tbl', 'Doppler-Effekt', 'Dezibel');
click({ act: 'menu-toggle' });
click({ act: 'menu-close' });
console.log('OK  3-level hierarchy, Mini-Erklärvideo, WPFG I filter, theme, all Vorrückungsfach tables & mobile drawer');

/* ---------- Learning loop & exercise formats ---------- */
click({ act: 'thema-ueben', fach: 'mathematik', tid: 'ma-funktionen' });
check('Phase 1 · Explanation', 'Kurz einordnen', 'Jetzt abfragen', 'Lernbegleiter');
click({ act: 'phase2' });
check('Phase 2 · Formats', 'Abfragen – ohne Blick', 'Auswahl', 'Wortbank', 'Reihenfolge', 'Skizze');
click({ act: 'format', format: 'mc' });
check('Format MC', 'class="option');
click({ act: 'mc', i: '0' });
check('Phase 3 · Feedback', 'Abgleichen & verstehen', 'feedback');
click({ act: 'bewerten', ok: '1' });
check('Next card', 'Kurz einordnen');

/* ---------- Exact XP summary on single-card session completion ---------- */
click({ act: 'nav', view: 'heute' });
click({ act: 'karte', id: 'p02' });
click({ act: 'phase2' });
click({ act: 'format', format: 'wortbank' });
check('Format Wortbank', 'chip', 'Prüfen');
click({ act: 'baustein', i: '0' });
check('Wortbank chip placed', 'chip gebaut');
click({ act: 'zurueck', i: '0' });
assert(!ids['app'].innerHTML.includes('chip gebaut'), 'zurueck should remove placed chip');
click({ act: 'baustein', i: '0' });
click({ act: 'bau-leeren' });
assert(!ids['app'].innerHTML.includes('chip gebaut'), 'bau-leeren should clear placed chips');
click({ act: 'phase3', vorgemerkt: '1' });
click({ act: 'bewerten', ok: '1' });
check('Session completion shows actual earned XP (+15 XP)', 'Geschafft', '+15 XP');

/* ---------- Reihenfolge format: b24 + coordinate/abbreviation cards ---------- */
click({ act: 'nav', view: 'heute' }); click({ act: 'karte', id: 'b24' }); click({ act: 'phase2' });
click({ act: 'format', format: 'reihenfolge' });
check('Format Reihenfolge', 'chip', 'baufläche');
// Extract currently rendered chip labels and place them in the exact answer order
const b24Ans = db.faecher.flatMap(f => f.karten).find(k => k.id === 'b24').antwort;
const b24Steps = b24Ans.split(/\s*→\s*|\s*;\s*|\.\s+/).map(s => s.trim()).filter(Boolean);
for (const step of b24Steps) {
  const chips = [...ids['app'].innerHTML.matchAll(/<button class="chip" data-act="baustein" data-i="(\d+)">([^<]+)<\/button>/g)];
  const match = chips.find(m => m[2].replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>') === step);
  assert(match, 'Missing chip for step: ' + step);
  if (match) click({ act: 'baustein', i: match[1] });
}
click({ act: 'pruefen' });
check('Reihenfolge exact order grades Richtig', 'feedback gut', 'Richtig');
// Verify wrong order grades as Noch eine Lücke
click({ act: 'nav', view: 'heute' }); click({ act: 'karte', id: 'b24' }); click({ act: 'phase2' });
click({ act: 'format', format: 'reihenfolge' });
click({ act: 'baustein', i: '0' });
check('Reihenfolge Baustein', 'chip gebaut');
click({ act: 'pruefen' });
check('Reihenfolge incomplete order grades Noch eine Lücke', 'feedback schlecht', 'Noch eine Lücke');

// m05 contains (x|y) coordinates; must split into 3 intact rules without dropping x) / -x)
click({ act: 'nav', view: 'heute' }); click({ act: 'karte', id: 'm05' }); click({ act: 'phase2' });
assert(!ids['app'].innerHTML.includes('>x)</button>') && !ids['app'].innerHTML.includes('>-x)</button>'),
  'm05 must not split inside (x|y) coordinates');
assert(ids['app'].innerHTML.includes('(x|y)'), 'm05 chips must keep (x|y) intact');

// m33 "(y|−x) = (−1|−4)." and d32 "...(z. B. das/dass..." should disable Reihenfolge cleanly
click({ act: 'nav', view: 'heute' }); click({ act: 'karte', id: 'm33' }); click({ act: 'phase2' });
assert(ids['app'].innerHTML.includes('data-format="reihenfolge" class="" disabled'),
  'm33 should disable Reihenfolge instead of breaking (y|-x)');
click({ act: 'nav', view: 'heute' }); click({ act: 'karte', id: 'd32' }); click({ act: 'phase2' });
assert(ids['app'].innerHTML.includes('data-format="reihenfolge" class="" disabled'),
  'd32 should disable Reihenfolge instead of splitting on z. B.');

/* ---------- Skizze format saves and renders drawing in Phase 3 ---------- */
click({ act: 'format', format: 'skizze' });
check('Format Skizze', 'canvas', 'Fertig – vergleichen');
click({ act: 'skizze-leeren' });
click({ act: 'pruefen' });
check('Skizze Phase 3 shows user drawing', 'Deine Skizze', 'data:image/png;base64,iVBORw0KGgo=');

click({ act: 'nav', view: 'heute' }); click({ act: 'karte', id: 'b24' }); click({ act: 'phase2' });
click({ act: 'format', format: 'frei' });
check('Format Freitext', 'antwortfeld');
val('antwortfeld', 'meine Antwort');
click({ act: 'pruefen' });
check('Freitext Feedback', 'meine Antwort', 'Lösung & Erklärung');
click({ act: 'bewerten', ok: '0' });

/* ---------- Tolerant answer comparison ---------- */
const va = sandbox.vergleicheAntwort || sandbox.window.vergleicheAntwort;
assert(typeof va === 'function', 'vergleicheAntwort not exposed');
assert(va('5,0 cm²', '5 cm²').stufe === 'stimmt', '5,0/5 cm² should be stimmt');
assert(va('12.5 N', '12,5 N').stufe === 'stimmt', '12.5/12,5 N should be stimmt');
assert(va('photosynthese', 'Photosynthese').stufe === 'stimmt', 'Case-insensitive match should be stimmt');
assert(va('5 cm', '5 cm²').stufe === 'fast', 'Unit mismatch should be fast');
assert(va('5,1 cm²', '5,0 cm²').stufe === 'fast', 'Small numeric error should be fast');
assert(/Zahl/.test(va('5,1 cm²', '5,0 cm²').hinweis), 'Numeric hint missing');
assert(va('42', '5 cm²').stufe === 'offen', 'Completely wrong number should be offen');
assert(va('Photosynthes', 'Photosynthese').stufe === 'fast', '1 char diff should be fast');
assert(va('ganz wild daneben getippt', 'Photosynthese ist der Prozess').stufe === 'offen', 'Unrelated answer should be offen');
// Sign & chemical formula checks
assert(va('9', '-9').stufe === 'offen', 'Sign mismatch (9 vs -9) must be offen');
assert(va('273,15 °C', '−273,15 °C').stufe === 'offen', 'Sign mismatch (+273.15 vs −273.15) must be offen');
assert(va('-273,15 °C', '−273,15 °C').stufe === 'stimmt', 'ASCII - vs Unicode − must match');
assert(va('CO2', 'CO₂').stufe === 'stimmt', 'CO2 must match CO₂');
assert(va('H2O', 'H₂O').stufe === 'stimmt', 'H2O must match H₂O');
console.log('OK  Tolerant answer comparison (14 checks)');

/* ---------- "Fast" outcome does not create a gap ---------- */
const nrm = (t) => (t || '').toLowerCase().replace(/[^a-z0-9äöüß]+/g, ' ').trim();
let fastKarte = null;
for (const f of db.faecher) {
  for (const k of f.karten) {
    const a = (k.antwort || '').trim();
    if (nrm(a).length >= 10 && /[A-Za-zÄÖÜäöüß]/.test(a)) { fastKarte = k; break; }
  }
  if (fastKarte) break;
}
assert(fastKarte, 'No card found for Fast test');
if (fastKarte) {
  const a = fastKarte.antwort.trim();
  const tipp = a.replace(/([A-Za-zÄÖÜäöüß])(?=[^A-Za-zÄÖÜäöüß]*$)/, (m) => (m.toLowerCase() === 'y' ? 'w' : 'y'));
  assert(tipp !== a, 'Typo simulation failed');
  click({ act: 'nav', view: 'heute' });
  click({ act: 'karte', id: fastKarte.id });
  click({ act: 'phase2' });
  click({ act: 'format', format: 'frei' });
  val('antwortfeld', tipp);
  click({ act: 'pruefen' });
  check('Fast suggestion after typo', 'Fast richtig', 'Fast (kleiner Fehler)');
  click({ act: 'bewerten', ok: '2' });
  click({ act: 'nav', view: 'journal' });
  check('Journal records fast', 'fast');
  click({ act: 'nav', view: 'luecken' });
  assert(!ids['app'].innerHTML.includes(fastKarte.frage.slice(0, 18)), 'Fast card must not become a gap');
  console.log('OK  Small mistake does not create a gap');
}

/* ---------- Gaps, Journal, Search (including umlaut normalization) ---------- */
click({ act: 'nav', view: 'luecken' }); check('Gaps list', 'offen seit', 'Lückenliste');
click({ act: 'luecke-zu', id: 'b24' }); check('Close gap manually', 'erledigt markiert');
click({ act: 'nav', view: 'journal' }); check('Journal', 'Lernjournal', 'gewusst', 'Lücke');
click({ act: 'nav', view: 'suche' }); check('Empty search', 'Oben links in der Sidebar');
input('suche', 'Monsun'); check('Search hit', 'Treffer', 'Monsun');
input('suche', 'Wärmeleitung'); check('Search normalizes umlauts', 'Treffer', 'Wärmeleitung');

/* ---------- Practice exam (Probe-Arbeit) ---------- */
click({ act: 'nav', view: 'probe' }); check('Probe Start', 'Probe-Arbeit', 'Anzahl Fragen');
val('probefach', 'physik'); val('probeanzahl', '5');
click({ act: 'probe-start' }); check('Probe Lauf', 'Frage 1', 'Antworten anzeigen');
click({ act: 'probe-auswerten' }); check('Probe Abgleich', 'Lösung', 'Konnte ich');
click({ act: 'probe-toggle', i: '0', w: '0' });
click({ act: 'probe-toggle', i: '1', w: '1' });
click({ act: 'probe-toggle', i: '2', w: '2' });
click({ act: 'probe-speichern' }); check('Probe Ergebnis', 'Auswertung', 'Keine Note', '2 unbewertet');
click({ act: 'nav', view: 'luecken' }); check('Probe gap persisted', 'offen seit');

/* ---------- Notes import & custom cards (including search & delete) ---------- */
click({ act: 'nav', view: 'import' }); check('Import view', 'Mitschrieb einbauen', 'Eigene Karte');
val('importfach', 'chemie');
val('importtext', 'Salze sind Ionengitter und daher spröde.\nKatalysatoren senken die Aktivierungsenergie.');
click({ act: 'import-karten' }); check('Import generated', '4 Karten erzeugt');
val('eigenefrage', 'Eigene Spezialfrage?'); val('eigeneantwort', 'Eigene Antwort.'); val('eigenefach', 'chemie');
click({ act: 'import-manuell' }); check('Manual card saved', 'Karte gespeichert', 'Eigene Spezialfrage?', 'Üben');
input('suche', 'Spezialfrage'); check('Search includes custom cards', 'Eigene Spezialfrage?');
click({ act: 'nav', view: 'import' });
const savedEigen = JSON.parse(storage['lernpfad.v2']).eigene;
assert(savedEigen.length === 5, 'Expected 5 custom cards in storage');
click({ act: 'eigene-loeschen', id: savedEigen[savedEigen.length - 1].id });
assert(!ids['app'].innerHTML.includes('Eigene Spezialfrage?'), 'Deleted custom card should disappear');
console.log('OK  Custom card search and deletion');

/* ---------- JSON import validation & image URL sanitization ---------- */
click({ act: 'nav', view: 'daten' });
check('Daten', 'Fortschritt sichern', 'AI-HANDOFF.md', 'app.template.html');

val('jsonfeld', '[]');
click({ act: 'import-json' });
check('Reject array JSON import', 'Kein gültiges JSON-Objekt');

val('jsonfeld', '{"luecken":"broken","eigene":[{"id":"x1","fach":"physik","frage":"F?","antwort":"A","bild":"https://evil.example/track.png"}]}');
click({ act: 'import-json' });
check('Sanitized import succeeds', 'Fortschritt übernommen');
const parsedState = JSON.parse(storage['lernpfad.v2']);
assert(Array.isArray(parsedState.luecken), 'Malformed luecken string must normalize to array');
assert(!parsedState.eigene[0].bild, 'Unsafe external image URL must be stripped on import');
console.log('OK  JSON import validation & image sanitization');

/* ---------- Persistence quota error handling ---------- */
storageMode = 'quota';
click({ act: 'nav', view: 'import' });
val('eigenefrage', 'Quota Test?'); val('eigeneantwort', 'Antwort.'); val('eigenefach', 'chemie');
click({ act: 'import-manuell' });
check('Quota exceeded warning surfaced', 'localStorage-Limit');
storageMode = 'normal';

/* ---------- Reset, Learning Path, Notfallmodus, Motion ---------- */
click({ act: 'nav', view: 'daten' });
click({ act: 'reset' }); check('Reset confirmation', 'Wirklich alles löschen?');
click({ act: 'reset' }); check('Reset executed', 'Alles zurückgesetzt');

click({ act: 'nav', view: 'heute' });
click({ act: 'pfad', fach: 'englisch' }); check('Learning path starts subject session', 'Kurz einordnen', 'Englisch');
click({ act: 'lernen', fach: 'englisch' });
click({ act: 'thema-start', fach: 'englisch' }); check('thema-start starts subject session', 'Kurz einordnen', 'Englisch');
click({ act: 'nav', view: 'heute' }); click({ act: 'start', modus: 'notfall' });
check('2-minute mode', '2-Minuten-Modus');
// Verify keyboard shortcuts in session (Enter -> phase2, 1/2/3 in MC/Phase3)
handlers.keydown({ key: 'Enter', target: { tagName: 'BODY' }, preventDefault() {} });
check('Keyboard Enter advances Phase 1 -> Phase 2', 'Abfragen – ohne Blick');
click({ act: 'format', format: 'mc' });
handlers.keydown({ key: '1', target: { tagName: 'BODY' }, preventDefault() {} });
check('Keyboard 1 selects MC option -> Phase 3', 'Abgleichen & verstehen');
handlers.keydown({ key: '1', target: { tagName: 'BODY' }, preventDefault() {} });
check('Keyboard 1 rates card -> Geschafft', 'Geschafft');

// Verify start-luecken button and session flow when a gap exists
click({ act: 'nav', view: 'heute' }); click({ act: 'karte', id: 'p02' });
click({ act: 'phase2' }); click({ act: 'phase3', vorgemerkt: '1' }); click({ act: 'bewerten', ok: '0' });
click({ act: 'nav', view: 'heute' });
check('Heute shows Lücken üben quick button', 'Lücken üben (1)');
click({ act: 'start-luecken' });
check('start-luecken launches gap drill session', 'Kurz einordnen');
click({ act: 'nav', view: 'heute' }); click({ act: 'start', modus: 'notfall' });
click({ act: 'bewegung' }); check('Motion toggleable', 'Abbrechen', 'Lernbegleiter');
click({ act: 'nav', view: 'heute' }); check('Back to Heute', 'Aktuelles · 3 Dinge');

/* ---------- Database consistency ---------- */
let themen = 0, fragen = 0;
const cardIds = new Set();
for (const f of db.faecher) {
  themen += f.themen.length; fragen += f.karten.length;
  const titel = new Set(f.themen.map(t => t.id));
  assert(f.karten.every(k => titel.has(k.topic)), 'Cards without valid topic in ' + f.name);
  for (const k of f.karten) {
    assert(!cardIds.has(k.id), 'Duplicate card ID: ' + k.id);
    cardIds.add(k.id);
  }
}
assert(db.faecher.length === 22, 'Expected 22 subjects, found ' + db.faecher.length);
assert(themen >= 146, 'Topic count too low: ' + themen);
assert(fragen >= 493, 'Question count too low: ' + fragen);
console.log('OK  Database: ' + db.faecher.length + ' subjects · ' + themen + ' topics · ' + fragen + ' questions');

if (fehler) { console.error('\n' + fehler + ' FAILURES'); process.exitCode = 1; }
else console.log('\nALL TESTS OK');
