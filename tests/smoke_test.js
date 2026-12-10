/*
 * Smoke-Test der Lernplattform — ohne Browser, ohne Abhängigkeiten.
 *
 * Aufruf aus dem Repo-Root:   node tests/smoke_test.js
 *
 * Startet das Inline-JavaScript aus index.html in einem minimalen DOM-Harness
 * und prüft alle Views, die komplette Lern-Schleife, alle Aufgabentypen,
 * Suche, Lücken, Journal, Probe-Arbeit, Import, Export/Reset.
 */
'use strict';
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].map(m => m[1]);
if (scripts.length !== 2) throw new Error('Erwartet: JSON-Block + App-Skript, gefunden: ' + scripts.length);

const ids = {}, handlers = {}, storage = {};
const ctxStub = { lineWidth: 0, lineCap: '', strokeStyle: '', beginPath() {}, moveTo() {},
  lineTo() {}, stroke() {}, clearRect() {} };
function mkEl(id) {
  return { id, innerHTML: '', value: '', textContent: '', files: [], dataset: {}, style: {},
    selectionStart: 0, appendChild() {}, removeChild() {}, click() {}, closest() { return null; },
    focus() {}, setSelectionRange() {}, addEventListener() {}, getContext() { return ctxStub; },
    getBoundingClientRect() { return { left: 0, top: 0 }; },
    classList: { toggle() {}, add() {}, remove() {} } };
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
  window: { scrollTo() {}, addEventListener() {} },
  localStorage: { getItem(k) { return storage[k] || null; }, setItem(k, v) { storage[k] = v; },
    removeItem(k) { delete storage[k]; } },
  Blob: function () {}, URL: { createObjectURL() { return 'blob:x'; }, revokeObjectURL() {} },
  FileReader: function () {},
  Date, Math, JSON, String, Number, Array, Object, parseInt, parseFloat, setTimeout
};
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(scripts[1], sandbox, { filename: 'app.js' });

let fehler = 0;
function click(d) { handlers.click({ target: { closest() { return { dataset: d }; } } }); }
function input(id, val) { handlers.input({ target: { id, value: val, selectionStart: val.length } }); }
function val(id, v) { ids[id] = ids[id] || mkEl(id); ids[id].value = v; }
function check(name, ...needles) {
  const h = ids['app'].innerHTML;
  for (const n of needles) {
    if (!h.includes(n)) { console.error('FEHLER ' + name + ': "' + n + '" fehlt\n' + h.slice(0, 400)); fehler++; return; }
  }
  console.log('OK  ' + name + '  (' + h.length + ' Z.)');
}
function assert(bedingung, text) { if (!bedingung) { console.error('FEHLER: ' + text); fehler++; } }

/* ---------- Übersicht ---------- */
check('Heute', 'Aktuelles · 3 Dinge', 'Dein Lernpfad', 'Lernbegleiter', 'So lernst du hier');

/* ---------- LearningView-Struktur: Fach → Suche → Thema ---------- */
click({ act: 'lernen', fach: 'mathematik' });
check('Fach Mathematik', 'Thema in Mathematik suchen', 'Themen · Lernziele', 'Lineare Funktionen', 'Bruchterme');
input('fachsuche', 'Bruch');
assert(ids['themenliste'].innerHTML.includes('Bruchterme'), 'Fach-Suche filtert Themen nicht');
assert(!ids['themenliste'].innerHTML.includes('Lineare Funktionen'), 'Fach-Suche filtert zu wenig');
console.log('OK  Fach-Suche filtert Themen');
input('fachsuche', '');
click({ act: 'thema', fach: 'mathematik', tid: 'ma-funktionen' });
check('Themenseite', 'Kurz erklärt', 'Lernziel:', 'Beispiel:', 'Fragen zu diesem Thema', 'grafik');

/* ---------- Lern-Schleife & Aufgabentypen ---------- */
click({ act: 'thema-ueben', fach: 'mathematik', tid: 'ma-funktionen' });
check('Phase 1 · Lerntext', 'Kurz einordnen', 'Jetzt abfragen', 'Lernbegleiter');
click({ act: 'phase2' });
check('Phase 2 · Formate', 'Abfragen – ohne Blick', 'Auswahl', 'Wortbank', 'Reihenfolge', 'Skizze');
click({ act: 'format', format: 'mc' });
check('Format Auswahl', 'class="option');
click({ act: 'mc', i: '0' });
check('Phase 3 · Feedback', 'Abgleichen & verstehen', 'feedback');
click({ act: 'bewerten', ok: '1' });
check('Nächste Karte', 'Kurz einordnen');

click({ act: 'nav', view: 'heute' }); click({ act: 'karte', id: 'p02' }); click({ act: 'phase2' });
click({ act: 'format', format: 'wortbank' });
check('Format Wortbank', 'chip', 'Prüfen');
click({ act: 'baustein', i: '0' });
check('Wortbank Baustein', 'chip gebaut');

click({ act: 'nav', view: 'heute' }); click({ act: 'karte', id: 'b24' }); click({ act: 'phase2' });
click({ act: 'format', format: 'reihenfolge' });
check('Format Reihenfolge', 'chip', 'baufläche');
click({ act: 'baustein', i: '0' });
check('Reihenfolge Baustein', 'chip gebaut');

click({ act: 'format', format: 'skizze' });
check('Format Skizze', 'canvas', 'Fertig – vergleichen');
click({ act: 'format', format: 'frei' });
check('Format Freitext', 'antwortfeld');
val('antwortfeld', 'meine Antwort');
click({ act: 'pruefen' });
check('Freitext Feedback', 'meine Antwort', 'Lösung & Erklärung');
click({ act: 'bewerten', ok: '0' });

/* ---------- Toleranter Antwortvergleich (kleine Fehler) ---------- */
const va = sandbox.vergleicheAntwort || sandbox.window.vergleicheAntwort;
assert(typeof va === 'function', 'vergleicheAntwort nicht verfügbar');
assert(va('5,0 cm²','5 cm²').stufe==='stimmt', '5,0/5 cm² sollte stimmt sein');
assert(va('12.5 N','12,5 N').stufe==='stimmt', '12.5/12,5 N sollte stimmt sein');
assert(va('photosynthese','Photosynthese').stufe==='stimmt', 'Groß/Klein sollte stimmt sein');
assert(va('5 cm','5 cm²').stufe==='fast', 'Einheitsfehler sollte fast sein');
assert(va('5,1 cm²','5,0 cm²').stufe==='fast', 'kleiner Zahlenfehler sollte fast sein');
assert(/Zahl/.test(va('5,1 cm²','5,0 cm²').hinweis), 'Zahlenhinweis fehlt');
assert(va('42','5 cm²').stufe==='offen', 'komplett falsche Zahl sollte offen sein');
assert(va('Photosynthes','Photosynthese').stufe==='fast', '1 Zeichen sollte fast sein');
assert(va('ganz wild daneben getippt','Photosynthese ist der Prozess').stufe==='offen', 'frei sollte offen sein');
console.log('OK  Toleranter Antwortvergleich (9 Checks)');

/* ---------- "Fast" im Ablauf: kleiner Fehler ist keine Lücke ---------- */
const db2 = JSON.parse(scripts[0]);
const nrm = (t) => (t || '').toLowerCase().replace(/[^a-z0-9äöüß]+/g, ' ').trim();
let fastKarte = null;
for (const f of db2.faecher) {
  for (const k of f.karten) {
    const a = (k.antwort || '').trim();
    if (nrm(a).length >= 10 && /[A-Za-zÄÖÜäöüß]/.test(a)) { fastKarte = k; break; }
  }
  if (fastKarte) break;
}
assert(fastKarte, 'Keine Karte für Fast-Test gefunden');
if (fastKarte) {
  const a = fastKarte.antwort.trim();
  const tipp = a.replace(/([A-Za-zÄÖÜäöüß])(?=[^A-Za-zÄÖÜäöüß]*$)/, (m) => (m.toLowerCase() === 'y' ? 'w' : 'y'));
  assert(tipp !== a, 'Tippfehler-Simulation fehlgeschlagen');
  click({ act: 'nav', view: 'heute' });
  click({ act: 'karte', id: fastKarte.id });
  click({ act: 'phase2' });
  click({ act: 'format', format: 'frei' });
  val('antwortfeld', tipp);
  click({ act: 'pruefen' });
  check('Fast-Vorschlag nach Tippfehler', 'Fast richtig', 'Fast (kleiner Fehler)');
  click({ act: 'bewerten', ok: '2' });
  click({ act: 'nav', view: 'journal' });
  check('Journal zeigt fast', 'fast');
  click({ act: 'nav', view: 'luecken' });
  assert(!ids['app'].innerHTML.includes(fastKarte.frage.slice(0, 18)), 'Fast-Karte darf keine Lücke sein');
  console.log('OK  Kleiner Fehler zählt nicht als Lücke');
}

/* ---------- Lücken, Journal, Suche ---------- */
click({ act: 'nav', view: 'luecken' }); check('Lückenliste', 'offen seit', 'Lückenliste');
click({ act: 'nav', view: 'journal' }); check('Lernjournal', 'Lernjournal', 'gewusst', 'Lücke');
click({ act: 'nav', view: 'suche' }); check('Suche leer', 'Oben links in der Sidebar');
input('suche', 'Monsun'); check('Suche Treffer', 'Treffer', 'Monsun');

/* ---------- Probe-Arbeit ---------- */
click({ act: 'nav', view: 'probe' }); check('Probe Start', 'Probe-Arbeit', 'Anzahl Fragen');
val('probefach', 'physik'); val('probeanzahl', '5');
click({ act: 'probe-start' }); check('Probe Lauf', 'Frage 1', 'Antworten anzeigen');
click({ act: 'probe-auswerten' }); check('Probe Abgleich', 'Lösung', 'Konnte ich');
click({ act: 'probe-toggle', i: '0', w: '0' }); click({ act: 'probe-toggle', i: '1', w: '1' });
click({ act: 'probe-speichern' }); check('Probe Ergebnis', 'Auswertung', 'Keine Note');

/* ---------- Mitschrieb ---------- */
click({ act: 'nav', view: 'import' }); check('Mitschrieb', 'Mitschrieb einbauen', 'Eigene Karte');
val('importfach', 'chemie');
val('importtext', 'Salze sind Ionengitter und daher spröde.\nKatalysatoren senken die Aktivierungsenergie.');
click({ act: 'import-karten' }); check('Import erzeugt', '4 Karten erzeugt');
val('eigenefrage', 'Eigene Frage?'); val('eigeneantwort', 'Eigene Antwort.'); val('eigenefach', 'chemie');
click({ act: 'import-manuell' }); check('Manuelle Karte', 'Karte gespeichert', 'Eigene Frage?');

/* ---------- Daten & Reset ---------- */
click({ act: 'nav', view: 'daten' });
check('Daten', 'Fortschritt sichern', 'AI-HANDOFF.md', 'app.template.html');
click({ act: 'reset' }); check('Reset Sicherheitsabfrage', 'Wirklich alles löschen?');
click({ act: 'reset' }); check('Reset ausgeführt', 'Alles zurückgesetzt');

/* ---------- Notfallmodus & Bewegung ---------- */
click({ act: 'nav', view: 'heute' }); click({ act: 'start', modus: 'notfall' });
check('2-Minuten-Modus', '2-Minuten-Modus');
click({ act: 'bewegung' }); check('Bewegung abschaltbar', 'Abbrechen', 'Lernbegleiter');
click({ act: 'nav', view: 'heute' }); check('Zurück zu Heute', 'Aktuelles · 3 Dinge');

/* ---------- Datenbank konsistent ---------- */
const daten = JSON.parse(scripts[0]);
let themen = 0, fragen = 0;
for (const f of daten.faecher) {
  themen += f.themen.length; fragen += f.karten.length;
  const titel = new Set(f.themen.map(t => t.id));
  assert(f.karten.every(k => titel.has(k.topic)), 'Karten ohne gültiges Thema in ' + f.name);
}
assert(themen >= 121, 'Themenanzahl zu niedrig: ' + themen);
assert(fragen >= 376, 'Fragenanzahl zu niedrig: ' + fragen);
console.log('OK  Datenbank: ' + daten.faecher.length + ' Fächer · ' + themen + ' Themen · ' + fragen + ' Fragen');

if (fehler) { console.error('\n' + fehler + ' FEHLER'); process.exitCode = 1; }
else console.log('\nALLE TESTS OK');
