# -*- coding: utf-8 -*-
"""
Builds the learning platform from source files.

Usage:  python3 tools/build.py

Generates/overwrites:
  data/karten.json                  -> machine-readable curriculum database (cards + topics)
  stoff/<subject>.md                -> readable study modules with short explanations (German)
  docs/stoff-uebersicht.md          -> topic overview for humans and AI assistants
  index.html                        -> standalone, self-contained app (all CSS/JS/JSON inline)

Editing guide:
  - Curriculum / questions:  tools/karten.py, tools/stoff2.py, tools/stoff3.py, tools/stoff4.py
  - Explanations / topics:   tools/stoff2.py (THEMEN, ZUORDNUNG, DEFAULT), stoff3.py, stoff4.py
  - UI / app logic:          app.template.html (NEVER edit index.html directly)
Then run `python3 tools/build.py` and `node tests/smoke_test.js`.
No external dependencies, no build framework, and no npm required.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karten            # noqa: E402
import stoff2            # noqa: E402
import stoff3            # noqa: E402
import stoff4            # noqa: E402
import stoff5            # noqa: E402
import stoff6_englisch   # noqa: E402
import stoff7_vorrueckung  # noqa: E402
import stoff8_komplett  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def schreibe(rel, inhalt):
    pfad = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(inhalt)
    return rel


def alle_quellen(fid):
    qs = []
    for quelle in (karten.QUELLEN.get(fid, ""),):
        if quelle:
            qs.append(quelle)
    for quelle in stoff2.QUELLEN_EXTRA.get(fid, []):
        qs.append(quelle)
    for quelle in stoff3.QUELLEN_EXTRA.get(fid, []):
        qs.append(quelle)
    for quelle in stoff4.QUELLEN_ZUSATZ.get(fid, []):
        qs.append(quelle)
    return list(dict.fromkeys(qs))


def alle_themen(fid, themen_basis):
    """Merge topics from stoff2 + stoff4 + stoff5 + stoff6_englisch (or stoff3)."""
    out = []
    gesehen = set()
    extra_en = stoff6_englisch.THEMEN_ENGLISCH if fid == "englisch" else []
    for t in (
        themen_basis
        + stoff4.THEMEN_ZUSATZ.get(fid, [])
        + stoff3.THEMEN_EXTRA.get(fid, [])
        + stoff5.THEMEN_AUSBAU.get(fid, [])
        + extra_en
        + stoff8_komplett.THEMEN_KOMPLETT.get(fid, [])
    ):
        if t["id"] not in gesehen:
            gesehen.add(t["id"])
            tc = dict(t)
            tbls = list(t.get("tabellen", []))
            if t["id"] in stoff6_englisch.TABELLEN_EXTRA:
                tbls += stoff6_englisch.TABELLEN_EXTRA[t["id"]]
            if t["id"] in stoff7_vorrueckung.TABELLEN_VORRUECKUNG:
                tbls += stoff7_vorrueckung.TABELLEN_VORRUECKUNG[t["id"]]
            if t["id"] in stoff8_komplett.TABELLEN_KOMPLETT:
                tbls += stoff8_komplett.TABELLEN_KOMPLETT[t["id"]]
            if tbls:
                tc["tabellen"] = tbls
            out.append(tc)
    return out


def bereiche_fuer(fid, themen_liste):
    """Return validated chapter/area groupings covering every topic of the subject."""
    valid_ids = {t["id"] for t in themen_liste}
    assigned = set()
    out = []
    for b in stoff5.BEREICHE_MAP.get(fid, []):
        topics = [tid for tid in b["topics"] if tid in valid_ids and tid not in assigned]
        if topics:
            assigned.update(topics)
            out.append({
                "id": b["id"],
                "titel": b["titel"],
                "beschreibung": b["beschreibung"],
                "topics": topics,
            })
    rest = [t["id"] for t in themen_liste if t["id"] not in assigned]
    if rest:
        out.append({
            "id": fid + "-alle",
            "titel": "Themenbereich Klasse 8",
            "beschreibung": "Alle Lernbereiche und Unterthemen dieses Faches im Überblick.",
            "topics": rest,
        })
    return out


def fach_daten(f):
    """Attach topic IDs to cards and merge all curriculum sources for a subject."""
    karten_liste = []
    themen_liste = alle_themen(f["id"], stoff2.THEMEN.get(f["id"], []))
    themen_titel = {t["id"]: t["titel"] for t in themen_liste}
    themen_ids = set(themen_titel)

    # 1) Base cards from karten.py -> map legacy thema strings to topic IDs
    zuordnung = stoff2.ZUORDNUNG.get(f["id"], {})
    default = stoff2.DEFAULT.get(f["id"], "")
    for k in f["karten"]:
        kk = dict(k)
        kk["unterthema"] = kk.get("thema", "")
        kk["topic"] = zuordnung.get(kk.get("thema", ""), default)
        kk["thema"] = themen_titel.get(kk["topic"], kk["unterthema"])
        karten_liste.append(kk)

    # 2) Additional cards from stoff2, stoff3, stoff4, stoff5, stoff6_englisch, stoff7_vorrueckung
    en_extra = {"englisch": stoff6_englisch.KARTEN_ENGLISCH}
    vorr_extra = {}
    for k in stoff7_vorrueckung.KARTEN_VORRUECKUNG:
        tid = k["thema"]
        if tid in themen_ids:
            vorr_extra.setdefault(f["id"], []).append(k)
    komp_extra = {}
    for k in stoff8_komplett.KARTEN_KOMPLETT:
        tid = k["thema"]
        if tid in themen_ids:
            komp_extra.setdefault(f["id"], []).append(k)
    for quelle in (stoff2.EXTRA, stoff3.KARTEN_EXTRA, stoff4.KARTEN_ZUSATZ, stoff5.KARTEN_AUSBAU, en_extra, vorr_extra, komp_extra):
        for k in quelle.get(f["id"], []):
            kk = dict(k)
            kk["topic"] = kk.get("thema", "")
            kk["unterthema"] = kk.get("unterthema", "Vertiefung")
            kk["thema"] = themen_titel.get(kk["topic"], kk.get("thema", ""))
            karten_liste.append(kk)

    # Ensure globally unique card IDs and valid topic links per subject
    return {
        "id": f["id"],
        "name": f["name"],
        "farbe": f["farbe"],
        "wpfg1": f["id"] in stoff5.WPFG1_FAECHER,
        "thema": stoff5.FACH_THEMA_OVERRIDE.get(f["id"], f["thema"]),
        "hinweis": f["hinweis"],
        "bereiche": bereiche_fuer(f["id"], themen_liste),
        "themen": themen_liste,
        "quellen": alle_quellen(f["id"]),
        "karten": karten_liste,
    }, themen_ids


def datenbank():
    alle = list(karten.FAECHER) + list(stoff3.FAECHER_EXTRA)
    faecher = []
    gesehen = set()
    for f in alle:
        fd, themen_ids = fach_daten(f)
        for k in fd["karten"]:
            if k["id"] in gesehen:
                raise SystemExit("Duplicate card ID across project: %s" % k["id"])
            gesehen.add(k["id"])
            if k["topic"] not in themen_ids:
                raise SystemExit("Card %s has invalid topic %s in %s" % (k["id"], k["topic"], f["id"]))
        faecher.append(fd)
    return {
        "meta": dict(karten.META),
        "faecher": faecher,
    }


def stoff_modul(f):
    """Generate a German Markdown study module for a subject."""
    quellen = "\n".join("- " + q for q in f["quellen"] if q)
    zeilen = [
        "# %s — Klasse 8 (Stoff-Modul)" % f["name"], "",
        "**Thema:** %s" % f["thema"], "",
        "**Hinweis:** %s" % f["hinweis"], "",
        "> **So benutzen:** Lerntext EINMAL kurz lesen, dann die Fragen ohne Blick beantworten.",
        "> Fehler sofort erklären und an Tag 1 / 3 / 7 / 14 wiederholen. Nicht mehrmals durchlesen.", "",
        "## Quellen", "", quellen, "",
        "**Rechtliches:** Es wurden keine Aufgaben aus Schulbüchern kopiert. Alle Fragen sind neu formuliert; Grundlage sind öffentlich zugängliche Lehrpläne und Materialien.",
        "**Wichtig:** Es zählt, was die Lehrkraft tatsächlich im Unterricht / OneNote behandelt hat.", "",
        "---", "",
    ]
    for t in f["themen"]:
        ks = [k for k in f["karten"] if k["topic"] == t["id"]]
        zeilen += [
            "## %s" % t["titel"], "",
            "**Lernziel:** %s" % t["lernziel"], "",
            "**Dauer:** ca. %d Min · **Niveau:** %d/3 · **Grafik:** `%s`" % (t["dauer"], t["niveau"], t["grafik"]), "",
            "### Kurz erklärt", "",
        ]
        for absatz in t["text"].split("\n"):
            zeilen += [absatz, ""]
        for tbl in t.get("tabellen", []):
            zeilen += ["#### %s" % tbl["titel"], ""]
            zeilen.append("| " + " | ".join(tbl["spalten"]) + " |")
            zeilen.append("|" + "|".join("---" for _ in tbl["spalten"]) + "|")
            for r in tbl["zeilen"]:
                zeilen.append("| " + " | ".join(r) + " |")
            zeilen.append("")
        zeilen += ["**Beispiel:** %s" % t["beispiel"], "", "### Abfrage-Fragen (%d)" % len(ks), ""]
        for k in ks:
            zeilen += [
                "**[%s · %s]** %s" % (k["id"], k["typ"], k["frage"]), "",
                "- **Antwort:** %s" % k["antwort"],
            ]
            if k.get("erklaerung"):
                zeilen.append("- **Erklärung:** %s" % k["erklaerung"])
            zeilen.append("")
        zeilen += ["---", ""]
    return "\n".join(zeilen)


def uebersicht(daten):
    """Generate the English-headed curriculum overview document."""
    z = [
        "# Curriculum Overview",
        "",
        "Bavarian Realschule, Grade 8 (`LehrplanPLUS`). All topics with short explanations and active-recall questions (curriculum content is in German).",
        "",
        "| Subject | Topics | Questions |",
        "|---|---|---|",
    ]
    for f in daten["faecher"]:
        z.append("| %s | %d | %d |" % (f["name"], len(f["themen"]), len(f["karten"])))
    z += [
        "",
        "**Total:** %d topics, %d questions across %d subjects"
        % (
            sum(len(f["themen"]) for f in daten["faecher"]),
            sum(len(f["karten"]) for f in daten["faecher"]),
            len(daten["faecher"]),
        ),
        "",
        "---",
        "",
    ]
    for f in daten["faecher"]:
        z += ["## %s" % f["name"], ""]
        for t in f["themen"]:
            n = len([k for k in f["karten"] if k["topic"] == t["id"]])
            z.append(
                "- **%s** — %s _(%d questions, %d min, level %d)_"
                % (t["titel"], t["lernziel"], n, t["dauer"], t["niveau"])
            )
        z.append("")
    return "\n".join(z)


def main():
    daten = datenbank()
    schreibe("data/karten.json", json.dumps(daten, ensure_ascii=False, indent=1) + "\n")

    for f in daten["faecher"]:
        schreibe("stoff/%s.md" % f["id"], stoff_modul(f))
    schreibe("docs/stoff-uebersicht.md", uebersicht(daten) + "\n")

    with open(os.path.join(ROOT, "app.template.html"), encoding="utf-8") as fh:
        html = fh.read()
    sicher = json.dumps(daten, ensure_ascii=False, separators=(",", ":"))
    sicher = sicher.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    if "{{STOFF_JSON}}" not in html:
        raise SystemExit("Error: placeholder {{STOFF_JSON}} missing in app.template.html")
    schreibe("index.html", html.replace("{{STOFF_JSON}}", sicher))

    themen = sum(len(f["themen"]) for f in daten["faecher"])
    fragen = sum(len(f["karten"]) for f in daten["faecher"])
    print("Done: %d topics, %d questions across %d subjects." % (themen, fragen, len(daten["faecher"])))
    for f in daten["faecher"]:
        print("  %-26s %2d topics · %3d questions" % (f["name"], len(f["themen"]), len(f["karten"])))
    print("Written: data/karten.json, stoff/*.md, docs/stoff-uebersicht.md, index.html")


if __name__ == "__main__":
    main()
