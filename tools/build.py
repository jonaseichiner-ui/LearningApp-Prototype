# -*- coding: utf-8 -*-
"""
Baut die Lernplattform aus den Quelldateien.

Aufruf:  python3 tools/build.py

Erzeugt/ueberschreibt:
  data/karten.json                  -> maschinenlesbare Stoff-Datenbank (Karten + Themen)
  stoff/<fach>.md                   -> lesbare Stoff-Module mit Lerntexten
  docs/stoff-uebersicht.md          -> Themenuebersicht fuer Menschen / andere KIs
  index.html                        -> fertige, allein lauffaehige App (alles inline)

Fuer andere KIs:
  - Stoff / Fragen:  tools/karten.py und tools/karten_extra.py (bzw. stoff2.EXTRA)
  - Lerntexte/Themen: tools/stoff2.py (THEMEN, ZUORDNUNG, DEFAULT)
  - UI/Logik:         app.template.html  (NICHT index.html direkt editieren)
  Danach dieses Skript ausfuehren und index.html neu ins Repo legen.
Keine externen Abhaengigkeiten, kein Build-Framework, kein npm noetig.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karten            # noqa: E402
import stoff2            # noqa: E402
import stoff3            # noqa: E402
import stoff4            # noqa: E402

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
    """Themen aus stoff2 + stoff4 (für bestehende) bzw. stoff3 (für neue Fächer)."""
    out = []
    gesehen = set()
    for t in themen_basis + stoff4.THEMEN_ZUSATZ.get(fid, []) + stoff3.THEMEN_EXTRA.get(fid, []):
        if t["id"] not in gesehen:
            gesehen.add(t["id"])
            out.append(t)
    return out


def fach_daten(f):
    """Karten mit Themen-IDs anreichern und alle Zusatzquellen einhaengen."""
    karten_liste = []
    themen_liste = alle_themen(f["id"], stoff2.THEMEN.get(f["id"], []))
    themen_titel = {t["id"]: t["titel"] for t in themen_liste}
    themen_ids = set(themen_titel)

    # 1) Basis-Karten aus karten.py -> Thema zuordnen
    zuordnung = stoff2.ZUORDNUNG.get(f["id"], {})
    default = stoff2.DEFAULT.get(f["id"], "")
    for k in f["karten"]:
        kk = dict(k)
        kk["unterthema"] = kk.get("thema", "")
        kk["topic"] = zuordnung.get(kk.get("thema", ""), default)
        kk["thema"] = themen_titel.get(kk["topic"], kk["unterthema"])
        karten_liste.append(kk)

    # 2) Zusatzkarten aus stoff2, stoff3, stoff4 (haben topic als 3. Argument)
    for quelle in (stoff2.EXTRA, stoff3.KARTEN_EXTRA, stoff4.KARTEN_ZUSATZ):
        for k in quelle.get(f["id"], []):
            kk = dict(k)
            kk["topic"] = kk.get("thema", "")
            kk["unterthema"] = kk.get("unterthema", "Vertiefung")
            kk["thema"] = themen_titel.get(kk["topic"], kk.get("thema", ""))
            karten_liste.append(kk)

    # Eindeutige IDs sicherstellen
    gesehen = set()
    for k in karten_liste:
        if k["id"] in gesehen:
            raise SystemExit("Doppelte Karten-ID: %s" % k["id"])
        gesehen.add(k["id"])
        if k["topic"] not in themen_ids:
            raise SystemExit("Karte %s hat ungültiges Thema %s in %s" % (k["id"], k["topic"], f["id"]))

    return {
        "id": f["id"],
        "name": f["name"],
        "farbe": f["farbe"],
        "thema": f["thema"],
        "hinweis": f["hinweis"],
        "themen": themen_liste,
        "quellen": alle_quellen(f["id"]),
        "karten": karten_liste,
    }


def datenbank():
    alle = list(karten.FAECHER) + list(stoff3.FAECHER_EXTRA)
    return {
        "meta": dict(karten.META),
        "faecher": [fach_daten(f) for f in alle],
    }


def stoff_modul(f):
    quellen = "\n".join("- " + q for q in f["quellen"] if q)
    zeilen = [
        "# %s — Klasse 8 (Stoff-Modul)" % f["name"], "",
        "**Thema:** %s" % f["thema"], "",
        "**Hinweis:** %s" % f["hinweis"], "",
        "> **So benutzen:** Lerntext EINMAL kurz lesen, dann die Fragen ohne Blick beantworten.",
        "> Fehler sofort erklären und an Tag 1 / 3 / 7 / 14 wiederholen. Nicht mehrmals durchlesen.", "",
        "## Quellen", "", quellen, "",
        "**Rechtliches:** Es wurden keine Aufgaben aus Schulbüchern kopiert. Alle Fragen sind neu formuliert; Grundlage sind öffentlich zugängliche Lehrpläne und Materialien.",
        "**Wichtig:** Es zaehlt, was die Lehrkraft tatsaechlich im Unterricht / OneNote behandelt hat.", "",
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
    z = ["# Stoff-Übersicht", "", "Realschule Klasse 8, Bayern. Alle Themen mit Lerntext und Abfrage-Fragen.", "",
         "| Fach | Themen | Fragen |", "|---|---|---|"]
    for f in daten["faecher"]:
        z.append("| %s | %d | %d |" % (f["name"], len(f["themen"]), len(f["karten"])))
    z += ["", "**Gesamt:** %d Themen, %d Fragen" %
          (sum(len(f["themen"]) for f in daten["faecher"]),
           sum(len(f["karten"]) for f in daten["faecher"])), "", "---", ""]
    for f in daten["faecher"]:
        z += ["## %s" % f["name"], ""]
        for t in f["themen"]:
            n = len([k for k in f["karten"] if k["topic"] == t["id"]])
            z.append("- **%s** — %s _(%d Fragen, %d Min, Niveau %d)_" %
                     (t["titel"], t["lernziel"], n, t["dauer"], t["niveau"]))
        z.append("")
    return "\n".join(z)


def main():
    daten = datenbank()
    schreibe("data/karten.json", json.dumps(daten, ensure_ascii=False, indent=1) + "\n")

    for f in daten["faecher"]:
        schreibe("stoff/%s.md" % f["id"], stoff_modul(f))
    # stoff/physik-thermodynamik.md bleibt als ausführliche Prüfungsvorbereitung zusätzlich erhalten
    schreibe("docs/stoff-uebersicht.md", uebersicht(daten) + "\n")

    with open(os.path.join(ROOT, "app.template.html"), encoding="utf-8") as fh:
        html = fh.read()
    sicher = json.dumps(daten, ensure_ascii=False, separators=(",", ":"))
    sicher = sicher.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    if "{{STOFF_JSON}}" not in html:
        raise SystemExit("Fehler: Platzhalter {{STOFF_JSON}} fehlt in app.template.html")
    schreibe("index.html", html.replace("{{STOFF_JSON}}", sicher))

    themen = sum(len(f["themen"]) for f in daten["faecher"])
    fragen = sum(len(f["karten"]) for f in daten["faecher"])
    print("Fertig: %d Themen, %d Fragen in %d Faechern." % (themen, fragen, len(daten["faecher"])))
    for f in daten["faecher"]:
        print("  %-12s %2d Themen · %3d Fragen" % (f["name"], len(f["themen"]), len(f["karten"])))
    print("Geschrieben: data/karten.json, stoff/*.md, docs/stoff-uebersicht.md, index.html")


if __name__ == "__main__":
    main()
