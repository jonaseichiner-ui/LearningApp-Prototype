# -*- coding: utf-8 -*-
"""
Stage 7 comprehensive curriculum upgrade for ALL Grade 8 Realschule (WPFG I)
promotion subjects (Vorrückungsfächer):
  Mathematik I, Physik I, Chemie I, Deutsch, Biologie, Geschichte,
  Geographie, Informationstechnologie (IT), Ethik & Religion (kath./ev.).

Adds:
  - TABELLEN_VORRUECKUNG: complete structured reference tables (every form, formula,
    case, date, diagram-rule, signal word, or comparison) attached to existing topics.
  - KARTEN_VORRUECKUNG: freshly authored recall & exam-style cards covering key rules.
"""


def K(cid, typ, topic, frage, antwort, erklaerung, unterthema="Vorrückungsfach · Klasse 8"):
    return {
        "id": cid,
        "typ": typ,
        "thema": topic,
        "unterthema": unterthema,
        "frage": frage,
        "antwort": antwort,
        "erklaerung": erklaerung,
    }


TABELLEN_VORRUECKUNG = {
    # ==================== MATHEMATIK I ====================
    "ma-vierecke": [
        {
            "titel": "Alle 6 Viereckstypen — Seiten, Winkel, Diagonalen & Symmetrie",
            "spalten": ["Viereck", "Seiten & Winkel", "Diagonalen & Symmetrie", "Flächeninhalt A"],
            "zeilen": [
                ["Quadrat", "4 gleich lange Seiten, 4× 90°", "gleich lang, senkrecht, halbieren sich · 4 Sym.-Achsen + punktsym.", "A = a² = ½·e²"],
                ["Rechteck", "gegenüber gleich lang, 4× 90°", "gleich lang, halbieren sich · 2 Mittelsenkr. + punktsym.", "A = a · b"],
                ["Raute (Rhombus)", "4 gleich lange Seiten, gegenüber gl. Winkel", "stehen senkrecht, halbieren sich · 2 Diagonalen als Achsen + punktsym.", "A = ½ · e · f = a · h"],
                ["Parallelogramm", "gegenüber parallel & gleich lang", "halbieren sich · KEINE Achse, punktsymmetrisch", "A = g · h"],
                ["Gleichschenkl. Trapez", "ein Paar parallel, Schenkel gleich lang", "gleich lang, Basiswinkel gleich · 1 Symmetrieachse", "A = ½ · (a + c) · h"],
                ["Drachenviereck", "je zwei anliegende Seiten gleich lang", "stehen senkrecht, eine halbiert die andere · 1 Sym.-Achse", "A = ½ · e · f"],
            ],
        }
    ],
    "ma-drehung": [
        {
            "titel": "Drehung & Punktspiegelung (Mathe 8 I) — alle Abbildungsregeln",
            "spalten": ["Drehwinkel φ (um O(0|0))", "Vektor-Regel (x|y) → ?", "Eigenschaften"],
            "zeilen": [
                ["φ = +90° (gegen Uhrzeiger)", "(x | y) → (−y | x)", "Koordinaten tauschen, neuer x-Wert ändert Vorzeichen"],
                ["φ = −90° (mit Uhrzeiger)", "(x | y) → (y | −x)", "Koordinaten tauschen, neuer y-Wert ändert Vorzeichen"],
                ["φ = 180° (Punktspiegelung)", "(x | y) → (−x | −y)", "Beide Vorzeichen drehen um; Bildgeraden sind parallel"],
                ["Allgemein um Z(x_Z|y_Z)", "Erst ZP = P − Z drehen, dann + Z", "Kongruenzabbildung: längen-, winkel- und flächentreu"],
            ],
        }
    ],
    "ma-raum": [
        {
            "titel": "Raumgeometrie: Rotationskörper, Axialschnitte & Schrägbild",
            "spalten": ["Körper / Regel", "Entstehung / Axialschnitt", "Merkregel (Schrägbild / 3D)"],
            "zeilen": [
                ["Zylinder", "Rechteck rotiert um Seite → Axialschnitt: Rechteck", "2 kongruente Kreisflächen + gekrümmte Mantelfläche"],
                ["Kegel", "Rechtw. Dreieck rotiert um Kathete → Axialschnitt: gleichsch. Dreieck", "Kreisgrundfläche + Spitze; Seitenlinie s² = r² + h²"],
                ["Kugel", "Halbkreis rotiert um Durchmesser → Axialschnitt: Kreis", "Alle Punkte haben gleichen Abstand r vom Mittelpunkt M"],
                ["Schrägbild-Regeln", "Verzerrungswinkel ω = 45° · Verkürzungsfaktor q = 0,5", "Frontfläche in wahrer Größe; Tiefenlinien unter 45° halb so lang"],
            ],
        }
    ],
    "ma-gleichungen": [
        {
            "titel": "Lineare Gleichungen & Ungleichungen — Lösungsfälle & Inversionsregel",
            "spalten": ["Fall / Regel", "Ergebnis nach Umformung", "Lösungsmenge L"],
            "zeilen": [
                ["Eindeutige Lösung", "x = a (z. B. x = 4)", "L = {4} (falls 4 ∈ G)"],
                ["Wahre Aussage", "0 = 0 oder 5 = 5", "L = G (alle Zahlen der Grundmenge)"],
                ["Falsche Aussage", "0 = 7 oder 3 < 1", "L = ∅ (leere Menge / keine Lösung)"],
                ["Inversionsregel (Ungl.)", "Multiplikation/Division mit NEGATIVER Zahl", "Ungleichheitszeichen dreht sich um! (< ↔ >, ≤ ↔ ≥)"],
            ],
        }
    ],
    "ma-brueche": [
        {
            "titel": "Bruchterme & Bruchgleichungen — Schritte ohne Fehler",
            "spalten": ["Schritt", "Regel", "Beispiel"],
            "zeilen": [
                ["1. Definitionsmenge D", "Jeden Nenner = 0 setzen und ausschließen!", "bei 3/(x − 2): x − 2 = 0 ⇒ x = 2 ⇒ D = ℚ \\ {2}"],
                ["2. Kürzen", "Nur aus Produkten kürzen (vorher faktorisieren!)", "(x² − 9)/(x − 3) = (x − 3)(x + 3)/(x − 3) = x + 3"],
                ["3. Gleichung lösen", "Mit Hauptnenner multiplizieren (oder über Kreuz)", "3/(x−2) = 6/(x+1) ⇒ 3(x+1) = 6(x−2)"],
                ["4. Abgleich mit D", "Lösung nur gültig, wenn sie in D liegt!", "ergibt x = 2 bei D = ℚ\\{2} ⇒ L = ∅ (Scheinlösung!)"],
            ],
        }
    ],
    "ma-funktionen": [
        {
            "titel": "Lineare Funktionen, Geraden & Determinanten (Mathe 8 I)",
            "spalten": ["Begriff", "Formel / Bedingung", "Bedeutung / Beispiel"],
            "zeilen": [
                ["Geradengleichung", "y = m · x + t", "m = Steigung, t = y-Achsenabschnitt (Punkt (0|t))"],
                ["Steigung aus 2 Punkten", "m = (y₂ − y₁) / (x₂ − x₁)", "Durch Steigungsdreieck Δy / Δx ablesbar"],
                ["Nullstelle", "y = 0 setzen ⇒ x_N = −t / m", "Schnittpunkt mit der x-Achse N(x_N | 0)"],
                ["Parallele / Orthogonale", "parallel: m₁ = m₂ · orthogonal: m₁ · m₂ = −1", "m₁ = 2 ⇒ orthogonal m₂ = −0,5"],
                ["Determinante (Fläche)", "A_Δ = ½ · |x₁·y₂ − y₁·x₂|", "Spannvektoren AB, AC gegen den Uhrzeigersinn!"],
            ],
        }
    ],
    "ma-zufall": [
        {
            "titel": "Daten & Zufall — Baumdiagramm, Pfadregeln & Vierfeldertafel",
            "spalten": ["Regel", "Formel", "Wann anwenden?"],
            "zeilen": [
                ["Relative Häufigkeit", "h_n(E) = absolute Häufigkeit k / Gesamtzahl n", "Auswertung von Versuchsreihen (Gesetz der großen Zahlen)"],
                ["1. Pfadregel (Produkt)", "P(Pfad) = p₁ · p₂ · …", "Wahrscheinlichkeit entlang EINES Pfades im Baum"],
                ["2. Pfadregel (Summe)", "P(Ereignis) = P(Pfad 1) + P(Pfad 2) + …", "Mehrere Pfade führen zum günstigen Ereignis"],
                ["Gegenereignis", "P(Ē) = 1 − P(E)", "Schneller bei „mindestens einmal“ (1 − P(keinmal))"],
            ],
        }
    ],

    # ==================== PHYSIK I ====================
    "ph-teilchen": [
        {
            "titel": "Aggregatzustände & Phasenübergänge im Überblick",
            "spalten": ["Zustand / Übergang", "Teilchenbild", "Energiebilanz"],
            "zeilen": [
                ["Fest (s)", "Feste Plätze im Gitter, schwingen nur; feste Form & Volumen", "kleinste innere Energie bei gleicher Masse"],
                ["Flüssig (l)", "Leicht verschiebbar, kein festes Gitter; festes Volumen, formbar", "mittlere Bewegungsenergie"],
                ["Gasförmig (g)", "Große Abstände, fliegen frei & schnell; füllt jeden Raum", "größte Bewegungsenergie"],
                ["Schmelzen / Verdampfen / Sublimieren", "Ordnung wird aufgebrochen (f→fl, fl→g, f→g)", "Energie ZUFÜHREN (Temperatur bleibt am Punkt konstant!)"],
                ["Erstarren / Kondensieren / Resublimieren", "Teilchen binden sich wieder enger", "Energie wird ABGEGEBEN"],
            ],
        }
    ],
    "ph-messen": [
        {
            "titel": "Basisgrößen, Einheiten & Umrechnungen Physik 8",
            "spalten": ["Größe & Symbol", "SI-Einheit", "Wichtige Umrechnung"],
            "zeilen": [
                ["Temperatur T / ϑ", "Kelvin (K) / Grad Celsius (°C)", "T (in K) = ϑ (in °C) + 273,15 · ΔT = Δϑ"],
                ["Energie E / Arbeit W", "Joule (1 J = 1 N·m = 1 W·s)", "1 kJ = 1000 J · 1 kWh = 3 600 000 J"],
                ["Leistung P", "Watt (1 W = 1 J/s)", "1 kW = 1000 W · 1 MW = 1 000 000 W"],
                ["Kraft F", "Newton (1 N)", "Ortsfaktor Erde g ≈ 9,81 N/kg (F_G = m · g)"],
                ["Stromstärke I / Ladung Q", "Ampere (1 A) / Coulomb (1 C)", "1 A = 1000 mA · 1 C = 6,24 · 10¹⁸ Elementarladungen e"],
            ],
        }
    ],
    "ph-leitung": [
        {
            "titel": "Die 3 Wärmetransportarten im direkten Vergleich",
            "spalten": ["Transportart", "Wie wird Energie übertragen?", "Medium nötig? & Beispiel"],
            "zeilen": [
                ["Wärmeleitung", "Teilchen stoßen Nachbarteilchen an (freie Elektronen in Metallen!)", "Ja (v. a. Feststoffe) · Metalllöffel im heißen Tee"],
                ["Wärmeströmung (Konvektion)", "Warmes Fluid dehnt sich aus, Dichte sinkt, steigt auf (Kreislauf)", "Ja (Flüssigkeiten & Gase) · Heizkörper erwärmt Zimmerluft"],
                ["Wärmestrahlung", "Elektromagnetische Strahlung (Infrarot); dunkle matte Flächen absorbieren gut", "NEIN (funktioniert im Vakuum!) · Sonne erwärmt Erde"],
            ],
        }
    ],
    "ph-stromkreis": [
        {
            "titel": "Elektrische Schaltungen, Messgeräte & Schutzmaßnahmen",
            "spalten": ["Thema", "Regel", "Begründung / Sicherheit"],
            "zeilen": [
                ["Reihenschaltung", "Stromstärke überall gleich: I_ges = I₁ = I₂", "Nur ein unverzweigter Weg für Elektronen"],
                ["Parallelschaltung", "Knotenregel: I_ges = I₁ + I₂", "Strom teilt sich auf die Zweige auf"],
                ["Amperemeter (Stromstärke)", "Immer IN REIHE zum Verbraucher schalten", "Sehr kleiner Innenwiderstand — parallel droht Kurzschluss!"],
                ["Körperschutz & FI", "Ab ~30–50 mA Lebensgefahr; Schutzleiter + FI-Schalter", "FI vergleicht Hin- und Rückstrom und trennt in < 30 ms"],
            ],
        }
    ],

    # ==================== CHEMIE I ====================
    "ch-labor": [
        {
            "titel": "Wichtige GHS-Gefahrstoffpiktogramme & Laborregeln",
            "spalten": ["Piktogramm", "Bedeutung", "Schutzmaßnahme im Labor"],
            "zeilen": [
                ["Flamme (GHS02)", "Entzündbar (brennt leicht)", "Von offenen Flammen/Funken fernhalten"],
                ["Ätzwirkung (GHS05)", "Ätzend (zerstört Haut/Augen/Metalle)", "Schutzbrille, Schutzhandschuhe, Säure in Wasser gießen!"],
                ["Totenkopf (GHS06)", "Akute Toxizität (giftig)", "Unter dem Abzug arbeiten, nichts einatmen/verschlucken"],
                ["Ausrufezeichen (GHS07)", "Reizend / gesundheitsschädlich", "Haut- und Augenkontakt vermeiden"],
                ["Umwelt (GHS09)", "Gewässergefährdend", "Niemals in den Ausguss, in Sonderabfall sammeln!"],
            ],
        }
    ],
    "ch-stoffe": [
        {
            "titel": "Die 4 wichtigsten Nachweisreaktionen (Chemie 8)",
            "spalten": ["Gesuchter Stoff", "Nachweismittel / Methode", "Positives Ergebnis"],
            "zeilen": [
                ["Sauerstoff (O₂)", "Glimmspanprobe", "Glimmender Holzspan flammt hell auf"],
                ["Wasserstoff (H₂)", "Knallgasprobe (brennender Span)", "Helles Pfeifen / „Plopp“-Geräusch"],
                ["Kohlenstoffdioxid (CO₂)", "Kalkwasserprobe (Ca(OH)₂-Lösung)", "Klares Kalkwasser trübt sich milchig weiß"],
                ["Wasser (H₂O)", "Wasserfreies Kupfersulfat (oder Watesmo-Papier)", "Weißes Pulver färbt sich tiefblau"],
            ],
        }
    ],
    "ch-trennen": [
        {
            "titel": "Alle wichtigen Trennverfahren nach Stoffeigenschaft",
            "spalten": ["Verfahren", "Welches Gemisch?", "Genutzte Stoffeigenschaft"],
            "zeilen": [
                ["Filtration", "Feststoff in Flüssigkeit (Suspension)", "Unterschiedliche Teilchengröße (Porenweite Filter)"],
                ["Eindampfen / Kristallisieren", "Gelöster Feststoff in Flüssigkeit", "Unterschiedliche Siedetemperatur (Salz bleibt zurück)"],
                ["Destillation", "Zwei mischbare Flüssigkeiten (z. B. Wasser/Alkohol)", "Unterschiedliche Siedetemperaturen"],
                ["Chromatographie", "Farbstoffgemische", "Unterschiedliche Haftfähigkeit (Stationäre vs. mobile Phase)"],
                ["Magnetscheidung / Dekantieren", "Eisen-Sand / unlösliche Dichteunterschiede", "Magnetisierbarkeit / unterschiedliche Dichte"],
            ],
        }
    ],
    "ch-atom": [
        {
            "titel": "Atombau, Periodensystem (PSE) & Bindungsarten",
            "spalten": ["Begriff / Bindung", "Aufbau / Regel", "Eigenschaften & Beispiele"],
            "zeilen": [
                ["Ordnungszahl Z", "Anzahl der Protonen im Kern (= Elektronenzahl im Atom)", "Legt das Element eindeutig fest"],
                ["Periode / Hauptgruppe", "Periode = Elektronenschalen · Hauptgruppe = Valenzelektronen", "Edelgase (VIII.): volle Schale, sehr reaktionsträge"],
                ["Ionenbindung (Salze)", "Metall (gibt e⁻ ab → Kation+) + Nichtmetall (nimmt e⁻ auf → Anion−)", "Hoher Schmelzpunkt, spröde, leiten in Schmelze/Lösung (NaCl)"],
                ["Elektronenpaarbindung", "Nichtmetall + Nichtmetall teilen Elektronenpaare → Moleküle", "Niedrige Schmelzpunkte, meist Nichtleiter (H₂O, CO₂, CH₄)"],
                ["Metallbindung", "Metall-Atomrümpfe im Gitter + frei bewegliches Elektronengas", "Leiten Strom & Wärme gut, verformbar, metallischer Glanz"],
            ],
        }
    ],
    "ch-katalyse": [
        {
            "titel": "Binäre Nomenklatur & Griechische Zahlwörter",
            "spalten": ["Zahl / Regel", "Vorsilbe / Endung", "Beispiele"],
            "zeilen": [
                ["1 · 2 · 3 · 4 · 5 · 6", "mono- · di- · tri- · tetra- · penta- · hexa-", "CO₂ = Kohlenstoffdioxid · SO₃ = Schwefeltrioxid"],
                ["Metall + Nichtmetall", "Metallname + Nichtmetallstamm + „-id“", "NaCl = Natriumchlorid · MgO = Magnesiumoxid"],
                ["Verhältnis- vs. Molekülformel", "Ionengitter: kleinstes Verhältnis · Molekül: exakte Atomzahl", "NaCl (Gitter 1:1) vs. H₂O₂ (genau 2 H + 2 O pro Molekül)"],
            ],
        }
    ],
    "ch-stoffumsatz": [
        {
            "titel": "Stoffumsatz (Mol) & Homologe Reihe der Alkane (CₙH₂ₙ₊₂)",
            "spalten": ["Alkan / Größe", "Summenformel / Formel", "Aggregatzustand (20 °C) / Einheit"],
            "zeilen": [
                ["1–4: Methan, Ethan, Propan, Butan", "CH₄ · C₂H₆ · C₃H₈ · C₄H₁₀", "gasförmig (Erdgas, Campinggas)"],
                ["5–8: Pentan, Hexan, Heptan, Octan", "C₅H₁₂ · C₆H₁₄ · C₇H₁₆ · C₈H₁₈", "flüssig (Benzin-Bestandteile)"],
                ["Stoffmenge n", "n = m / M", "Einheit: mol (1 mol ≈ 6,022 · 10²³ Teilchen)"],
                ["Molare Masse M & Volumen V_m", "M in g/mol (aus PSE) · V_m ≈ 24 L/mol (20 °C) bzw. 22,4 L/mol (0 °C)", "V = n · V_m (für ideale Gase)"],
            ],
        }
    ],

    # ==================== DEUTSCH ====================
    "de-lesen": [
        {
            "titel": "Textsorten & Erzähltechnik (Deutsch 8)",
            "spalten": ["Textsorte / Begriff", "Merkmale", "Worauf in der Analyse achten?"],
            "zeilen": [
                ["Bericht vs. Reportage", "Bericht: sachlich, W-Fragen, Präteritum · Reportage: subjektiv, szenisch, Eindrücke", "Trennung von Information (Fakt) und Wertung/Atmosphäre"],
                ["Kurzgeschichte", "Unvermittelter Einstieg, Alltagssituation, offener Schluss, Wendepunkt", "Innerer Konflikt und Symbolik entschlüsseln"],
                ["Erzählperspektiven", "Auktorial (allwissend) · Personal (durch Figur) · Ich-Erzähler", "Einfluss auf Nähe zum Leser und Wissensvorsprung"],
                ["Erzählzeit vs. erzählte Zeit", "Zeitdeckung (1:1, Dialog) · Zeitraffung (Sprung) · Zeitdehnung (Detail)", "Spannungsaufbau an Höhepunkten"],
            ],
        }
    ],
    "de-sprache": [
        {
            "titel": "Wichtigste Stilmittel, Metrum & Reimschemata",
            "spalten": ["Begriff", "Erklärung", "Beispiel"],
            "zeilen": [
                ["Metapher / Vergleich", "Vergleich: mit „wie“ · Metapher: übertragenes Bild ohne „wie“", "stark wie ein Löwe (Vergleich) vs. ein Meer aus Licht (Metapher)"],
                ["Personifikation", "Unbelebtem oder Abstraktem menschliche Eigenschaften geben", "Die Sonne lacht · Der Wind flüstert"],
                ["Anapher / Parallelismus", "Anapher: gleiches Wort am Satz-/Versanfang · Parallelismus: gleicher Satzbau", "Er sah… Er hörte… Er schwieg."],
                ["Hyperbel / Ironie", "Hyperbel: starke Übertreibung · Ironie: das Gegenteil meinen", "todmüde, ein Meer von Tränen · „Na toll gemacht!“"],
                ["Metrum (Versmaß)", "Jambus (x X́) · Trochäus (X́ x) · Daktylus (X́ x x) · Anapäst (x x X́)", "Betonte (X́) und unbetonte (x) Silben markieren"],
                ["Reimschemata", "Paarreim (aabb) · Kreuzreim (abab) · Umarmender Reim (abba)", "Endsilben der Verse mit Buchstaben markieren"],
            ],
        }
    ],
    "de-ueberarbeiten": [
        {
            "titel": "Kommasetzung & Rechtschreib-Checks (Deutsch 8)",
            "spalten": ["Regelbereich", "Wann steht ein Komma / wie testen?", "Beispiel"],
            "zeilen": [
                ["Nebensatz & Konjunktion", "Vor/nach Nebensätzen mit weil, obwohl, dass, wenn, während, ob…", "Ich lerne heute, weil morgen ein Test ist."],
                ["Relativsatz", "Eingeleitet durch der/die/das, welcher/welche/welches (Bezugswort!)", "Das Buch, das ich lese, ist spannend."],
                ["Infinitivgruppe", "Pflicht bei um/ohne/statt/als/außer + zu ODER Verweiswort (es, daran)", "Er übt, um besser zu werden. / Ich hoffe darauf, dich zu sehen."],
                ["das vs. dass", "Ersatzprobe: dieses/jenes/welches passt → „das“; sonst → „dass“", "Das Haus, das (welches) alt ist. / Ich weiß, dass es klappt."],
                ["Nominalisierung", "Signalwörter (Artikel, Präposition + Artikel: beim, zum, am) → Groß!", "beim Lesen, etwas Gutes, nichts Neues"],
            ],
        }
    ],

    # ==================== BIOLOGIE ====================
    "bi-viren": [
        {
            "titel": "Bakterien vs. Pilze vs. Viren — der komplette Vergleich",
            "spalten": ["Merkmal", "Bakterien", "Pilze (z. B. Hefe/Schimmel)", "Viren"],
            "zeilen": [
                ["Lebewesen / Zelle?", "Ja, Einzeller OHNE Zellkern (Prokaryoten)", "Ja, Ein-/Mehrzeller MIT Zellkern (Eukaryoten)", "NEIN! Keine Zellen, kein eigener Stoffwechsel"],
                ["Vermehrung", "Zellteilung (ca. alle 20 Min.)", "Sprossung (Hefe) / Sporen / Myzel", "Brauchen Wirtszelle (Schlüssel-Schloss-Prinzip!)"],
                ["Nutzen / Beispiele", "Darmflora, Joghurt, Destruenten / Karies, Angina", "Brot/Bier (Hefe), Penicillin / Fußpilz", "Grippe, Masern, Corona, HIV (Bakteriophagen in Forschung)"],
                ["Antibiotika wirksam?", "JA (greifen Zellwand/Stoffwechsel an)", "Nein (Antimykotika nötig)", "NEIN! Antibiotika helfen NICHT gegen Viren!"],
            ],
        }
    ],
    "bi-immun": [
        {
            "titel": "Blutbestandteile & Spezifische Immunabwehr",
            "spalten": ["Zelltyp / Bestandteil", "Aufgabe im Körper", "Besonderheit"],
            "zeilen": [
                ["Erythrozyten (rote BZ)", "Sauerstofftransport (Hämoglobin)", "Kernlos, scheibenförmig, häufigste Blutzellen"],
                ["Leukozyten (weiße BZ)", "Immunabwehr (Fresszellen, T- & B-Lymphozyten)", "Können Blutgefäße verlassen und ins Gewebe wandern"],
                ["Thrombozyten (Blutplättchen)", "Blutgerinnung & Wundverschluss", "Zellbruchstücke, bilden mit Fibrin einen Pfropf"],
                ["B-Zellen & Antikörper", "Plasmazellen bilden spezifische Y-Antikörper gegen Antigene", "Schlüssel-Schloss-Prinzip → Verklumpung der Erreger"],
                ["T-Killer- & Gedächtniszellen", "Killerzellen zerstören befallene Körperzellen; Gedächtniszellen merken Antigen", "Zweitinfektion verläuft blitzschnell ohne Symptome"],
            ],
        }
    ],
    "bi-medizin": [
        {
            "titel": "Aktive vs. Passive Immunisierung (Impfen) im Vergleich",
            "spalten": ["Merkmal", "Aktive Immunisierung (Schutzimpfung)", "Passive Immunisierung (Heilimpfung)"],
            "zeilen": [
                ["Was wird gespritzt?", "Abgeschwächte/abgetötete Erreger oder Antigen-Teile", "Fertige Antikörper (z. B. aus Blutserum)"],
                ["Wer bildet Antikörper?", "Der eigene Körper (B-Zellen + Gedächtniszellen)", "Fremde Quelle (Körper bleibt passiv!)"],
                ["Wirkungseintritt", "Langsam (Tage bis Wochen)", "SOFORT!"],
                ["Schutzdauer", "Langjährig / oft lebenslang (mit Auffrischung)", "Nur wenige Wochen (Antikörper werden abgebaut)"],
                ["Wann eingesetzt?", "Vorbeugend vor einer Ansteckung (z. B. Masern, Tetanus-Basis)", "Notfall nach bereits erfolgter Infektion / Biss (z. B. Tollwut)"],
            ],
        }
    ],

    # ==================== GESCHICHTE ====================
    "ge-kaiserreich": [
        {
            "titel": "Pflichtdaten Geschichte 8 (1776–1890) auf einen Blick",
            "spalten": ["Jahr / Epoche", "Ereignis", "Historische Bedeutung"],
            "zeilen": [
                ["1776", "Unabhängigkeitserklärung der USA", "Menschenrechte & Aufklärung erstmals in Verfassungspraxis (4. Juli)"],
                ["1789", "Beginn Französische Revolution (14. Juli Bastille)", "Ende des Absolutismus, Erklärung der Menschen- und Bürgerrechte"],
                ["1806", "Bayern wird Königreich (Rheinbund, Montgelas)", "Säkularisation, Verfassung 1808/1818, modernes Verwaltungssystem"],
                ["1814/15", "Wiener Kongress", "Restauration, Deutscher Bund (Fürstenbund unter Österreichs Führung)"],
                ["1832", "Hambacher Fest", "Forderung nach nationaler Einheit, Freiheit und Volkssouveränität"],
                ["1848/49", "Märzrevolution & Paulskirchenparlament", "Erstes gesamtdeutsches Parlament, Grundrechte (scheitert an Fürsten)"],
                ["1871", "Gründung des Deutschen Kaiserreichs (18. Jan.)", "„Kleindeutsche Lösung“ unter Preußen; Reichskanzler Bismarck, Dreiklassenwahlrecht Preußen vs. allg. Männerwahlrecht Reichstag"],
                ["1883–1889", "Bismarcks Sozialgesetze", "Kranken-, Unfall- und Rentenversicherung (Reaktion auf Soziale Frage)"],
            ],
        }
    ],
    "ge-aufklaerung": [
        {
            "titel": "Denker der Aufklärung & Staatsformen",
            "spalten": ["Denker / Begriff", "Kernidee", "Folge für moderne Demokratien"],
            "zeilen": [
                ["Montesquieu", "Gewaltenteilung: Legislative (Gesetze), Exekutive (Ausführung), Judikative (Gerichte)", "Verhindert Machtmissbrauch wie im Absolutismus"],
                ["Rousseau", "Volkssouveränität: Alle Staatsgewalt geht vom Volk aus", "Demokratie & Wahlen"],
                ["Immanuel Kant", "„Sapere aude!“ — Ausgang des Menschen aus selbstverschuldeter Unmündigkeit", "Mündiger Bürger, Meinungs- und Pressefreiheit"],
            ],
        }
    ],

    # ==================== GEOGRAPHIE ====================
    "eo-asien": [
        {
            "titel": "Sommermonsun vs. Wintermonsun & Wirtschaftsmächte China/Indien",
            "spalten": ["Jahreszeit / Land", "Luftdruck & Windrichtung", "Folgen für Klima / Wirtschaft"],
            "zeilen": [
                ["Sommermonsun (Juni–Sept.)", "Tief über erhitztem Asien, Hoch über Indischem Ozean → feuchter SW-Wind", "Starke Steigungsregen am Himalaya, Überschwemmungen, Reisanbau!"],
                ["Wintermonsun (Nov.–März)", "Hoch über kaltem Festland, Tief über Ozean → trockener NO-Wind", "Trockenzeit in Südasien, kaum Niederschlag"],
                ["China vs. Indien", "China: „Werkbank der Welt“, Küsten-Sonderwirtschaftszonen, alternde Bev. · Indien: IT-Dienstleistungen (Bengaluru), sehr junge Bev.", "Starke Stadt-Land-Disparitäten und Umweltbelastung in beiden Ländern"],
            ],
        }
    ],
    "eo-russland": [
        {
            "titel": "Vegetations- und Klimazonen Russlands (Nord → Süd)",
            "spalten": ["Zone", "Klima & Boden", "Nutzung & Herausforderung"],
            "zeilen": [
                ["Tundra (Norden)", "Polar/subpolar, Dauerfrostboden (Permafrost), moos-/flechtenreich", "Kaum Ackerbau; Rentiernomadismus, Erdöl/Erdgas"],
                ["Taiga (Mitte)", "Kaltgemäßigt, borealer Nadelwald (größtes Waldgebiet der Erde)", "Forstwirtschaft, Rohstoffe; Auftauen des Permafrosts gefährdet Bauten"],
                ["Steppe (Süden)", "Gemäßigt-kontinental, fruchtbare Schwarzerdeböden", "Intensiver Getreideanbau („Kornkammer“)"],
            ],
        }
    ],
    "eo-amerika": [
        {
            "titel": "Doppelkontinent Amerika — Naturrisiken, Migration & Grenzen",
            "spalten": ["Thema", "Ursache / Faktoren", "Beispiel"],
            "zeilen": [
                ["Tornados & Hurrikane", "Tornados: kalte Polarluft trifft feuchtwarme Golfluft · Hurrikane: warmes Meerwasser > 26 °C", "Tornado Alley (Mittlerer Westen) · Karibik / US-Golfküste"],
                ["Push- vs. Pull-Faktoren", "Push: Armut, Gewalt, Perspektivlosigkeit · Pull: Jobs, Sicherheit, Bildung", "Migration von Lateinamerika Richtung USA"],
                ["Äußere vs. innere Grenzen", "Äußere: Staatsgrenze USA–Mexiko · Innere: soziale Segregation in Städten", "Grenzanlagen vs. Gated Communities neben Favelas in Brasilien"],
            ],
        }
    ],

    # ==================== INFORMATIONSTECHNOLOGIE (WPFG I) ====================
    "it-algorithmen": [
        {
            "titel": "Algorithmen: Kontrollstrukturen, Datentypen & Logik (IT 8)",
            "spalten": ["Konstrukt", "Bedeutung", "Beispiel / Code-Muster"],
            "zeilen": [
                ["Sequenz", "Anweisungen werden exakt nacheinander ausgeführt", "Eingabe → Berechnung → Ausgabe (EVA)"],
                ["Verzweigung (if / else)", "Entscheidung anhand einer Bedingung (wahr/falsch)", "wenn punkt >= 50 dann „bestanden“ sonst „üben“"],
                ["Zählschleife (for)", "Wiederholt eine bekannte Anzahl an Durchläufen", "für i von 1 bis 10 wiederhole …"],
                ["Bedingte Schleife (while)", "Läuft, solange Bedingung wahr ist (kopfgesteuert)", "solange rest > 0 wiederhole …"],
                ["Logische Operatoren", "AND (beides wahr) · OR (mind. eins wahr) · NOT (kehrt um)", "alter >= 14 AND einwilligung == true"],
            ],
        }
    ],
    "it-tabellen": [
        {
            "titel": "Tabellenkalkulation: Zellbezüge & Kernfunktionen",
            "spalten": ["Formel / Bezug", "Wirkung beim Kopieren / Berechnung", "Beispiel"],
            "zeilen": [
                ["Relativer Bezug (A1)", "Passt Zeile und Spalte beim Herunter-/Seitwärtsziehen an", "=B2*C2 in Zeile 3 wird =B3*C3"],
                ["Absoluter Bezug ($A$1)", "Bleibt beim Kopieren exakt fest (Spalte & Zeile fixiert)", "=B2*$E$1 (z. B. fester MwSt-Satz 19 %)"],
                ["SUMME / MITTELWERT", "Addiert Bereich / berechnet Durchschnitt", "=SUMME(B2:B10) · =MITTELWERT(B2:B10)"],
                ["WENN-Funktion", "=WENN(Bedingung; DannWert; SonstWert)", "=WENN(C2>=50; \"Bestanden\"; \"Noch üben\")"],
                ["ZÄHLENWENN / ANZAHL", "Zählt Zellen mit Bedingung / zählt Zahlen im Bereich", "=ZÄHLENWENN(D2:D20; \"Lücke\")"],
            ],
        }
    ],
    "it-netze": [
        {
            "titel": "Datennetze & IT-Sicherheit (IT 8)",
            "spalten": ["Begriff", "Aufgabe / Bedeutung", "Schutz / Praxis"],
            "zeilen": [
                ["IP-Adresse & DNS", "IP = eindeutige Netzadresse · DNS übersetzt Domain (z. B. schule.de) in IP", "Ohne DNS müsste man Zahlenkolonnen tippen"],
                ["Switch vs. Router", "Switch verbindet Geräte im lokalen LAN · Router verbindet verschiedene Netze (LAN ↔ Internet)", "Heimrouter enthält oft Switch + WLAN-Access-Point"],
                ["HTTPS & Verschlüsselung", "Verschlüsselt Übertragung zwischen Browser und Server (TLS)", "Schützt Passwörter in öffentlichen WLANs"],
                ["Phishing & 2FA", "Gefälschte Mails/Seiten zum Datendiebstahl · 2FA = zweiter Faktor zusätzlich zum Passwort", "Absender & URL prüfen, niemals Passwort weitergeben"],
            ],
        }
    ],

    # ==================== ETHIK & RELIGION ====================
    "rk-asien": [
        {
            "titel": "Die 5 Weltreligionen im Vergleich",
            "spalten": ["Religion", "Ursprung / Schrift / Gotteshaus", "Zentrale Kernaussage"],
            "zeilen": [
                ["Judentum", "Abraham/Mose · Tora (Tanach) · Synagoge", "Monotheismus (ein Gott), Bund & Gebote (Schabbat)"],
                ["Christentum", "Jesus von Nazareth · Bibel (AT + NT) · Kirche", "Nächstenliebe, Vergebung, Erlösung (Ostern/Weihnachten)"],
                ["Islam", "Mohammed · Koran · Moschee", "Ein Gott (Allah), 5 Säulen (Glaubensbekenntnis, Gebet, Almosen, Fasten, Pilgerfahrt)"],
                ["Hinduismus", "Indien (kein Einzelgründer) · Veden/Upanishaden · Tempel", "Karma & Wiedergeburt (Samsara), Ziel Befreiung (Moksha)"],
                ["Buddhismus", "Siddhartha Gautama (Buddha) · Palikanon · Stupa/Tempel", "4 Edle Wahrheiten & Achtfacher Pfad zur Überwindung des Leids (Nirwana)"],
            ],
        }
    ],
}
# Share the World Religions comparison table across Ethik, Catholic & Protestant Religion topics
TABELLEN_VORRUECKUNG["re-buddhismus"] = TABELLEN_VORRUECKUNG["rk-asien"]
TABELLEN_VORRUECKUNG["eth-sinn"] = [
    {
        "titel": "Ethik Klasse 8: Grundbegriffe, Werte & Digitale Verantwortung",
        "spalten": ["Begriff", "Definition", "Alltagsbeispiel"],
        "zeilen": [
            ["Goldene Regel", "Behandle andere so, wie du selbst behandelt werden möchtest", "Kein Cybermobbing, respektvoller Umgang im Klassenchat"],
            ["Menschenwürde (Art. 1 GG)", "Jeder Mensch hat unantastbaren Wert — unabhängig von Leistung/Herkunft", "Schutz vor Diskriminierung und Ausgrenzung"],
            ["Gewissen vs. Norm", "Gewissen = innere moralische Instanz · Norm = gesellschaftliche Verhaltensregel", "Zivilcourage zeigen, auch wenn die Gruppe schweigt"],
            ["Konsum & Nachhaltigkeit", "Folgen eigener Kaufentscheidungen für Umwelt und Arbeiter abwägen", "Reparieren, Fair-Trade-Siegel prüfen, bewusster Medienkonsum"],
        ],
    }
]


KARTEN_VORRUECKUNG = [
    # Mathematik I
    K("w8_ma10", "fehler", "ma-gleichungen", "Was passiert beim Lösen einer Ungleichung, wenn man beide Seiten durch −3 teilt (Inversionsregel)?", "Das Ungleichheitszeichen dreht sich um (z. B. wird aus < ein > und aus ≤ ein ≥).", "Beispiel: −3x < 12 | :(−3) ⇒ x > −4.", "Ungleichungen"),
    K("w8_ma11", "definition", "ma-gleichungen", "Wann hat eine lineare Gleichung L = G und wann L = ∅?", "Bei einer immer wahren Aussage (z. B. 0 = 0) gilt L = G; bei einer falschen Aussage (z. B. 0 = 5) gilt L = ∅.", "G ist die Grundmenge; L = ∅ bedeutet, keine Zahl löst die Gleichung.", "Lösungsfälle"),
    K("w8_ma12", "rechnen", "ma-brueche", "Bestimme die Definitionsmenge D (in ℚ) für den Bruchterm (x + 1) / (x² − 9).", "D = ℚ \\ {−3; 3}, weil x² − 9 = 0 für x = 3 und x = −3 den Nenner zu null macht.", "Durch 0 darf man nie teilen!", "Bruchterme"),
    K("w8_ma13", "rechnen", "ma-funktionen", "Berechne die Nullstelle der linearen Funktion y = 2x − 6.", "y = 0 ⇒ 2x − 6 = 0 ⇒ x = 3; Nullstelle ist N(3 | 0).", "Nullstelle = Schnittpunkt mit der x-Achse, dort ist immer y = 0.", "Lineare Funktionen"),
    K("w8_ma14", "merksatz", "ma-zufall", "Wie lauten die 1. und 2. Pfadregel beim Baumdiagramm?", "1. Pfadregel (entlang eines Pfades): Wahrscheinlichkeiten multiplizieren. 2. Pfadregel (mehrere günstige Pfade): Pfadwahrscheinlichkeiten addieren.", "Für „mindestens einmal“ ist oft das Gegenereignis 1 − P(keinmal) am schnellsten.", "Baumdiagramm"),
    K("w8_ma15", "definition", "ma-vierecke", "Welche beiden besonderen Vierecke haben senkrecht aufeinander stehende Diagonalen?", "Quadrat, Raute und Drachenviereck.", "Nur bei Quadrat und Raute halbieren sich die senkrechten Diagonalen zusätzlich gegenseitig.", "Vierecke"),

    # Physik I
    K("w8_ph20", "rechnen", "ph-messen", "Rechne 27 °C in Kelvin (K) und 200 K in °C um.", "27 °C = 27 + 273,15 = 300,15 K (ca. 300 K); 200 K = 200 − 273,15 = −73,15 °C.", "Der Nullpunkt 0 K liegt beim absoluten Nullpunkt (−273,15 °C).", "Temperaturskalen"),
    K("w8_ph21", "definition", "ph-teilchen", "Wie heißen die direkten Phasenübergänge zwischen fest und gasförmig (ohne flüssig)?", "fest → gasförmig heißt Sublimieren; gasförmig → fest heißt Resublimieren.", "Beispiel: Trockeneis (festes CO₂) sublimiert bei Zimmertemperatur.", "Aggregatzustände"),
    K("w8_ph22", "warum", "ph-leistung", "Was bedeutet „Energieentwertung“ bei einer Glühlampe oder einem Motor?", "Ein Teil der zugeführten Energie wird in nicht mehr nutzbare Wärme (innere Energie der Umgebung) umgewandelt — Gesamtenergie bleibt erhalten, aber der Wirkungsgrad η ist < 100 %.", "Energie geht nie verloren, aber ihre Nutzbarkeit sinkt.", "Energieentwertung"),
    K("w8_ph23", "merksatz", "ph-stromkreis", "Wie verhalten sich die Stromstärken in Reihen- und Parallelschaltung?", "In der Reihenschaltung ist die Stromstärke überall gleich (I_ges = I₁ = I₂); in der Parallelschaltung teilt sie sich an den Verzweigungen auf (I_ges = I₁ + I₂).", "Knotenregel: Zufließender Strom = abfließender Strom.", "Schaltungen"),

    # Chemie I
    K("w8_ch10", "merksatz", "ch-stoffe", "Nenne die Nachweisreaktionen für Sauerstoff (O₂), Wasserstoff (H₂) und Kohlenstoffdioxid (CO₂).", "O₂: Glimmspan flammt auf · H₂: Knallgasprobe (Pfeifen/Plopp) · CO₂: klares Kalkwasser trübt sich milchig weiß.", "Zusätzlich weist man Wasser mit weißem Kupfersulfat nach (färbt sich blau).", "Nachweisreaktionen"),
    K("w8_ch11", "definition", "ch-atom", "Worin unterscheiden sich Ionengitter (Salze) und Metallgitter in ihrer elektrischen Leitfähigkeit?", "Metalle leiten schon als Feststoff durch frei bewegliche Elektronen; Salze leiten als Feststoff NICHT, sondern erst geschmolzen oder gelöst durch frei bewegliche Ionen.", "Im festen Ionenkristall sitzen die Ionen starr auf Gitterplätzen.", "Bindungen"),
    K("w8_ch12", "anwendung", "ch-katalyse", "Wie heißt P₂O₅ systematisch mit griechischen Zahlwörtern, und wie heißt die Verbindung MgCl₂?", "P₂O₅ = Diphosphorpentaoxid · MgCl₂ = Magnesiumchlorid.", "Bei Nichtmetall-Nichtmetall nutzt man griechische Zahlwörter (di-, penta-); bei Salzen die Endung -id.", "Nomenklatur"),
    K("w8_ch13", "rechnen", "ch-stoffumsatz", "Wie lautet die allgemeine Summenformel der Alkane, und wie heißt das Alkan mit 6 C-Atomen?", "CₙH₂ₙ₊₂; mit 6 C-Atomen heißt es Hexan (C₆H₁₄).", "Reihe 1–8: Methan, Ethan, Propan, Butan, Pentan, Hexan, Heptan, Octan.", "Alkane"),
    K("w8_ch14", "rechnen", "ch-stoffumsatz", "Wie berechnet man die Stoffmenge n aus Masse m und molarer Masse M?", "n = m / M (Einheit: mol).", "Beispiel: 36 g Wasser (M = 18 g/mol) entsprechen n = 36 / 18 = 2 mol.", "Stoffumsatz"),

    # Deutsch
    K("w8_de10", "definition", "de-sprache", "Worin liegt der Unterschied zwischen einem Vergleich und einer Metapher?", "Der Vergleich verbindet zwei Bereiche mit einem Vergleichswort wie „wie“ („mutig wie ein Löwe“); die Metapher überträgt das Bild direkt ohne „wie“ („ein Meer aus Licht“).", "Beide erzeugen anschauliche Bilder im Text.", "Stilmittel"),
    K("w8_de11", "anwendung", "de-ueberarbeiten", "Wie entscheidet man sicher zwischen „das“ und „dass“?", "Lässt sich das Wort durch „dieses“, „jenes“ oder „welches“ ersetzen, schreibt man „das“; sonst die Konjunktion „dass“.", "Beispiel: Das Buch, das (welches) ich lese, zeigt, dass Übung hilft.", "Rechtschreibung"),
    K("w8_de12", "fehler", "de-ueberarbeiten", "Wann MUSS bei einer Infinitivgruppe (mit „zu“) zwingend ein Komma stehen?", "Wenn sie mit „um“, „ohne“, „statt“, „anstatt“, „außer“ oder „als“ eingeleitet wird, oder wenn ein Verweiswort (es, daran, darauf) im Hauptsatz steht.", "Beispiel: Ich lerne jeden Tag, um sicher zu bestehen.", "Kommasetzung"),
    K("w8_de13", "merksatz", "de-schreiben", "In welchem Tempus und welchem Modus schreibt man eine Inhaltsangabe, und was gehört nicht hinein?", "Im Präsens (Vorzeitiges im Perfekt/Präteritum) und mit indirekter Rede (Konjunktiv I); keine wörtliche Rede, keine Spannungserhaltung, keine eigene Meinung.", "Sie fasst nur die wichtigsten Handlungsschritte sachlich zusammen.", "Inhaltsangabe"),

    # Biologie
    K("w8_bi10", "fehler", "bi-viren", "Warum wirken Antibiotika gegen bakterielle Infektionen, aber NICHT gegen Viren (wie Grippe oder Corona)?", "Antibiotika greifen Zellwand oder Stoffwechsel von Bakterien an — Viren sind jedoch keine Zellen und besitzen keinen eigenen Stoffwechsel.", "Antibiotika bei Virusinfektionen einzunehmen ist wirkungslos und fördert Resistenzen.", "Bakterien vs. Viren"),
    K("w8_bi11", "definition", "bi-immun", "Welche Aufgaben haben Erythrozyten, Leukozyten und Thrombozyten im Blut?", "Erythrozyten transportieren Sauerstoff, Leukozyten bekämpfen Krankheitserreger (Immunabwehr), Thrombozyten sorgen für die Blutgerinnung.", "Das Blutplasma transportiert zusätzlich Nährstoffe, Hormone, Wärme und Antikörper.", "Blutbestandteile"),
    K("w8_bi12", "definition", "bi-medizin", "Wie unterscheiden sich aktive und passive Immunisierung bei Wirkungseintritt und Schutzdauer?", "Aktive Impfung (Antigene): Schutz baut sich langsam auf, hält aber durch Gedächtniszellen Jahre/lebenslang. Passive Impfung (fertige Antikörper): wirkt sofort, hält aber nur wenige Wochen.", "Passiv nutzt man im Notfall nach bereits erfolgter Infektion.", "Impfen"),

    # Geschichte
    K("w8_gs10", "definition", "ge-aufklaerung", "Welche drei Staatsgewalten trennt Montesquieu in seiner Gewaltenteilung?", "Legislative (gesetzgebende Gewalt), Exekutive (ausführende Gewalt) und Judikative (rechtsprechende Gewalt).", "So kontrollieren sich die Gewalten gegenseitig (Gegenentwurf zum Absolutismus).", "Aufklärung"),
    K("w8_gs11", "merksatz", "ge-napoleon", "Welche politischen Veränderungen brachte das Jahr 1806 für Bayern unter Minister Montgelas?", "Bayern wurde Königreich im Rheinbund, vergrößerte sein Gebiet und erhielt durch Säkularisation und Reformen ein einheitliches, modernes Staatswesen (1808 erste Verfassung).", "Viele heutige bayerische Strukturen stammen aus dieser Reformzeit.", "Bayern 1806"),
    K("w8_gs12", "warum", "ge-kaiserreich", "Warum schuf Reichskanzler Bismarck in den 1880er-Jahren die Sozialversicherungen (Kranken-, Unfall-, Rentenversicherung)?", "Einerseits um die akute Not der Arbeiter (Soziale Frage) zu mildern, andererseits um der Sozialdemokratie politischen Rückhalt zu entziehen (Zuckerbrot neben dem Sozialistengesetz).", "Sie bildeten die Grundlage des heutigen deutschen Sozialstaats.", "Kaiserreich & Soziale Frage"),

    # Geographie
    K("w8_ge10", "warum", "eo-asien", "Wie entsteht der regenreiche Sommermonsun in Südasien (Indien)?", "Im Sommer erhitzt sich das asiatische Festland stark (Tiefdruck), während über dem Indischen Ozean höherer Druck herrscht — feuchte Meeresluft strömt zum Festland und regnet am Himalaya stark ab.", "Im Winter dreht sich das System um (trockener Nordost-Wintermonsun).", "Monsun"),
    K("w8_ge11", "definition", "eo-amerika", "Nenne je zwei Push- und Pull-Faktoren bei Migration (z. B. Mittelamerika → USA).", "Push-Faktoren (wegdrückend): Armut, Arbeitslosigkeit, Gewalt/Unsicherheit. Pull-Faktoren (anziehend): höhere Löhne, Sicherheit, bessere Bildungschancen.", "Migration entsteht meist aus dem Zusammenspiel beider Faktoren.", "Migration"),

    # Informationstechnologie (WPFG I)
    K("w8_it10", "anwendung", "it-tabellen", "Wann verwendet man in Excel/Calc einen absoluten Zellbezug wie $B$1 statt B1?", "Wenn sich eine Zelle (z. B. fester Steuersatz oder Wechselkurs) beim Kopieren der Formel in andere Zeilen oder Spalten NICHT mitverschieben darf.", "Das $-Zeichen fixiert Spalte und/oder Zeile.", "Tabellenkalkulation"),
    K("w8_it11", "anwendung", "it-tabellen", "Was berechnet die Formel =WENN(B2>=50; \"OK\"; \"Üben\")?", "Sie prüft, ob der Wert in B2 mindestens 50 beträgt; falls ja, gibt sie „OK“ aus, sonst „Üben“.", "Aufbau: =WENN(Prüfung; Dann_Wert; Sonst_Wert).", "WENN-Funktion"),
    K("w8_it12", "definition", "it-netze", "Welche Aufgabe hat DNS (Domain Name System) im Internet?", "DNS übersetzt für Menschen lesbare Domainnamen (z. B. wikipedia.org) in numerische IP-Adressen.", "So finden Router den richtigen Zielserver.", "Datennetze"),

    # Ethik & Religion
    K("w8_et10", "definition", "rk-asien", "Nenne die heiligen Schriften von Judentum, Christentum und Islam.", "Judentum: Tora (Tanach) · Christentum: Bibel (Altes und Neues Testament) · Islam: Koran.", "Alle drei sind abrahamitische, monotheistische Religionen.", "Weltreligionen"),
    K("w8_et11", "merksatz", "eth-sinn", "Was besagt die Goldene Regel, und wie hängt sie mit der Menschenwürde zusammen?", "„Behandle andere so, wie du selbst behandelt werden möchtest“ — sie fordert gegenseitige Achtung und Perspektivwechsel im Sinne der unantastbaren Menschenwürde.", "Grundprinzip vieler Kulturen und Religionen.", "Ethik Grundlagen"),
]
