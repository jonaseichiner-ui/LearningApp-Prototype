# -*- coding: utf-8 -*-
"""
Stage 5 curriculum expansion:
- WPFG I subject focus for Grade 8 Realschule Bavaria
- Full-year chapter/area groupings (BEREICHE_MAP) per subject:
    Subject -> Chapter (e.g. Thermodynamik) -> Subtopics & Mode Selection
- Additional Grade 8 WPFG I topics & freshly authored cards (Englisch, IT, Physik I,
  Mathematik I, Chemie I, Deutsch, Geographie) so the entire school year is covered.

All questions and texts are newly authored from public LehrplanPLUS Bayern outlines.
"""

WPFG1_FAECHER = [
    "physik",
    "mathematik",
    "chemie",
    "deutsch",
    "englisch",
    "geschichte",
    "geographie",
    "biologie",
    "informationstechnologie",
    "ethik",
    "religion-katholisch",
    "religion-evangelisch",
    "musik",
    "kunst",
    "sport",
]

FACH_THEMA_OVERRIDE = {
    "physik": "Klasse 8 (WPFG I): Thermodynamik, Mechanik & Energie, Elektrizitätslehre, Wahlbereich",
    "informationstechnologie": "Klasse 8 (WPFG I): Algorithmen, Tabellen, Datenbanken, CAD & Datennetze",
    "englisch": "Klasse 8: Grammar (Passiv, If-Clauses Typ 3), AE vs. BE, USA, Kanada & Skills",
}


def T(tid, titel, lernziel, text, beispiel, grafik, dauer=8, niveau=2):
    return {
        "id": tid,
        "titel": titel,
        "lernziel": lernziel,
        "text": text,
        "beispiel": beispiel,
        "grafik": grafik,
        "dauer": dauer,
        "niveau": niveau,
    }


def K(cid, typ, topic, frage, antwort, erklaerung, unterthema="WPFG I · Klasse 8"):
    return {
        "id": cid,
        "typ": typ,
        "thema": topic,
        "unterthema": unterthema,
        "frage": frage,
        "antwort": antwort,
        "erklaerung": erklaerung,
    }


THEMEN_AUSBAU = {
    "physik": [
        T(
            "ph-anomalie",
            "Ausdehnung & Anomalie des Wassers",
            "Längen-/Volumenänderung von Körpern und die Besonderheit von Wasser bei 4 °C erklären.",
            "Fast alle festen, flüssigen und gasförmigen Stoffe dehnen sich beim Erwärmen aus, weil die Teilchen heftiger schwingen und mehr Platz brauchen.\n"
            "Beim Abkühlen ziehen sie sich wieder zusammen – Gase deutlich stärker als Flüssigkeiten und Feststoffe.\n"
            "Wasser ist eine wichtige Ausnahme (Anomalie): Es hat bei +4 °C seine größte Dichte. Kühlt es weiter von 4 °C auf 0 °C ab, dehnt es sich wieder aus!\n"
            "Darum schwimmt Eis oben auf dem See, und am Grund bleibt flüssiges 4-°C-Wasser für Fische übrig.",
            "Eine im Gefrierfach vergessene volle Glasflasche platzt, weil sich Wasser beim Gefrieren zu Eis um ca. 9 % ausdehnt.",
            "anomalie",
            9,
            2,
        ),
        T(
            "ph-kraftwandler",
            "Kraftwandler: Hebel, Flaschenzug & schiefe Ebene",
            "Wirkungsweise von Kraftwandlern beschreiben und die Goldene Regel der Mechanik anwenden.",
            "Kraftwandler wie Hebel, schiefe Ebene oder Flaschenzug verändern Betrag oder Richtung einer Kraft – sie sparen aber niemals Arbeit!\n"
            "Goldene Regel der Mechanik: Was man an Kraft spart, muss man an Weg zusetzen (W = F · s).\n"
            "Beim zweiseitigen Hebel gilt im Gleichgewicht das Hebelgesetz: Kraft · Kraftarm = Last · Lastarm (F₁ · l₁ = F₂ · l₂).\n"
            "Beim Flaschenzug teilt sich die Gewichtskraft auf n tragende Seilstücke: Zugkraft F = F_G / n, dafür ist der Zugweg n-mal so lang.",
            "Um eine 400 N schwere Kiste mit einem 4-Seil-Flaschenzug 1 m hochzuheben, braucht man ideal nur 100 N Zugkraft – zieht aber 4 m Seil durch.",
            "kraftwandler",
            10,
            2,
        ),
        T(
            "ph-leistung",
            "Arbeit, Leistung & Wirkungsgrad",
            "Die physikalischen Größen Arbeit W, Leistung P und Wirkungsgrad η sauber unterscheiden und berechnen.",
            "Mechanische Arbeit W wird verrichtet, wenn eine Kraft F längs eines Weges s wirkt: W = F · s (Einheit: 1 J = 1 N·m).\n"
            "Leistung P gibt an, wie schnell Arbeit verrichtet bzw. Energie übertragen wird: P = W / t (Einheit: 1 Watt = 1 J/s).\n"
            "Energie ist eine Speichergröße, Arbeit eine Übertragungsgröße. Energie geht nie verloren, wird aber oft teilweise in unerwünschte innere Energie (Reibung) entwertet.\n"
            "Der Wirkungsgrad η = E_nutz / E_zu (zwischen 0 und 1 bzw. 0 %–100 %) beschreibt die Effizienz einer Maschine.",
            "Hebt ein Kran 500 N in 5 s um 4 m, leistet er W = 2000 J und P = 2000 J / 5 s = 400 W.",
            "messung",
            10,
            2,
        ),
        T(
            "ph-elektrostatik",
            "Elektrostatik, elektrisches Feld & Influenz",
            "Ladungstrennung, elektrisches Feld und Ladungsverschiebung (Influenz) mit dem Kern-Hülle-Modell erklären.",
            "Atome bestehen aus einem positiv geladenen Kern und negativ geladenen Elektronen in der Hülle. Reiben bewegt äußere Elektronen – nicht die Atomkerne!\n"
            "Gleichnamige Ladungen stoßen sich ab, ungleichnamige ziehen sich an. Jede Ladung ist ein Vielfaches der Elementarladung e.\n"
            "Um einen geladenen Körper existiert ein elektrisches Feld, das Kräfte auf andere Ladungen ausübt.\n"
            "Nähert man einen geladenen Stab einem ungeladenen Leiter, werden dort Elektronen verschoben (Influenz) – ohne direkte Berührung.",
            "Ein geriebener Kunststoffstab zieht Papierschnipsel an, weil er in den Schnipseln Ladungen durch Influenz verschiebt.",
            "elektrostatik",
            9,
            2,
        ),
        T(
            "ph-stromkreis",
            "Elektrischer Stromkreis, Stromstärke & Sicherheit",
            "Elektrischen Strom als gerichtete Teilchenbewegung beschreiben, Stromstärke I messen und Schutzmaßnahmen nennen.",
            "Elektrischer Strom ist die gerichtete Bewegung freier Ladungsträger: in Metallen freie Elektronen, in Flüssigkeiten und Gasen Ionen.\n"
            "Die elektrische Stromstärke I gibt an, wie viel Ladung Q pro Zeit t durch den Leiterquerschnitt fließt: I = Q / t (Einheit: Ampere, A).\n"
            "Ein Stromstärkemessgerät (Amperemeter) wird stets in Reihe zum Verbraucher geschaltet.\n"
            "Ab wenigen zehn Milliampere (ca. 30–50 mA) durch den Körper droht Lebensgefahr; FI-Schutzschalter und Sicherungen schalten bei Fehlern blitzschnell ab.",
            "Fließen 6 C Ladung in 2 s durch ein Kabel, beträgt die Stromstärke I = 6 C / 2 s = 3 A.",
            "stromkreis",
            9,
            2,
        ),
    ],
    "mathematik": [
        T(
            "ma-extremwerte",
            "Quadratische Terme & Extremwerte (Mathe I)",
            "Extremwerte quadratischer Terme der Form ax² + bx + c durch quadratische Ergänzung bestimmen.",
            "Ein quadratischer Term T(x) = a·(x − x_S)² + y_S heißt Scheitelform – an ihr liest man den Extremwert direkt ab.\n"
            "Ist a > 0, besitzt der Term ein Minimum T_min = y_S für x = x_S (Parabel nach oben offen).\n"
            "Ist a < 0, besitzt der Term ein Maximum T_max = y_S für x = x_S (Parabel nach unten offen).\n"
            "Liegt T(x) = ax² + bx + c vor, klammert man zuerst a aus den x-Gliedern aus und ergänzt quadratisch mit +(p/2)² − (p/2)².",
            "T(x) = 2(x − 3)² + 5 hat für x = 3 das Minimum T_min = 5, weil 2(x − 3)² ≥ 0 ist.",
            "koordinaten",
            10,
            3,
        ),
        T(
            "ma-determinante",
            "Geraden & Flächeninhalt mit Determinanten (Mathe I)",
            "Parallele/orthogonale Geraden aufstellen und Dreiecks-/Vierecksflächen im Koordinatensystem berechnen.",
            "Zwei Geraden g₁ und g₂ sind genau dann parallel, wenn ihre Steigungen gleich sind (m₁ = m₂).\n"
            "Sie stehen senkrecht aufeinander (orthogonal), wenn das Produkt ihrer Steigungen −1 ergibt: m₁ · m₂ = −1.\n"
            "Den Flächeninhalt eines Dreiecks ABC berechnet man im Koordinatensystem aus zwei aufspannenden Vektoren u = AB und v = AC per Determinante:\n"
            "A = ½ · |det(u, v)| = ½ · |u_x · v_y − u_y · v_x| (Vektoren gegen den Uhrzeigersinn ordnen!).",
            "Für u = (4|1) und v = (2|5) gilt A = ½ · |4·5 − 1·2| = ½ · 18 = 9 FE.",
            "koordinaten",
            10,
            3,
        ),
    ],
    "englisch": [
        T(
            "en-if3",
            "If-Clauses Type 3 (und Typ 0–2 im Überblick)",
            "Hypothetische Bedingungen in der Vergangenheit korrekt bilden (If + Past Perfect, would have + 3. Form).",
            "Mit If-Sätzen Typ 3 spricht man über etwas, das in der Vergangenheit nicht mehr geändert werden kann (unerfüllbare Bedingung).\n"
            "Aufbau: If-Teil im Past Perfect (had + past participle), Hauptsatz mit would/could/might + have + past participle.\n"
            "Wichtige Falle: Im If-Satz selbst steht niemals „would“!\n"
            "Zur Abgrenzung: Typ 1 (real: Simple Present / will), Typ 2 (unwahrscheinlich jetzt: Simple Past / would + Infinitiv), Typ 3 (verpasst: Past Perfect / would have + 3. Form).",
            "If I had revised the rules, I would have passed the test. (Nicht: *If I would have revised…*)",
            "englisch_grammar",
            9,
            2,
        ),
        T(
            "en-pronomen",
            "Reflexive Pronouns, Each Other & Two Objects",
            "Reflexive/emphatische Pronomen von each other unterscheiden und Verben mit zwei Objekten umstellen.",
            "Reflexivpronomen (myself, yourself, himself/herself/itself, ourselves, yourselves, themselves) nutzt man, wenn Subjekt und Objekt dieselbe Person sind.\n"
            "Als emphatic pronoun betonen sie „selbst / höchstpersönlich“ (I repaired the bike myself).\n"
            "Achtung: „each other“ bedeutet „einander / sich gegenseitig“ (Tom and Mia helped each other ≠ helped themselves!). Manche deutschen reflexiven Verben sind im Englischen nicht reflexiv (to meet, to remember, to feel).\n"
            "Verben mit zwei Objekten (give, send, show, tell): Entweder „give + Person + Sache“ ODER „give + Sache + to/for + Person“.",
            "We wrote each other messages. / She gave her friend a ticket = She gave a ticket to her friend.",
            "sprache",
            8,
            2,
        ),
        T(
            "en-fragen",
            "Subject/Object Questions, Negative Questions & Participles",
            "Fragen nach dem Subjekt ohne do/did bilden, verneinte Fragen verstehen und Partizipien (-ing/-ed) unterscheiden.",
            "Bei einer Object Question fragt man nach dem Objekt → mit Hilfsverb do/does/did (Who did Maya call?).\n"
            "Bei einer Subject Question fragt man nach dem Handelnden (Subjekt) → KEIN do/does/did (Who called Maya?).\n"
            "Negative Questions (Don't you like…?, Didn't he tell you?) drücken Erstaunen aus oder erwarten Zustimmung.\n"
            "Partizipien als Adjektive: -ing beschreibt die Wirkung auf andere (The film was boring), -ed beschreibt das Gefühl einer Person (I was bored).",
            "Who won the match? (Subject Question, kein did) vs. Who did you meet? (Object Question).",
            "sprache",
            8,
            2,
        ),
        T(
            "en-aebe",
            "American vs. British English & Wortbildung",
            "Typische Unterschiede zwischen AE und BE in Wortschatz und Rechtschreibung erkennen und Wortfamilien nutzen.",
            "Im Fokus der 8. Klasse liegen die USA und Kanada – daher begegnet dir häufig American English (AE) im Vergleich zu British English (BE).\n"
            "Typische Wortpaare (AE / BE): elevator/lift, sidewalk/pavement, fall/autumn, soccer/football, truck/lorry, vacation/holiday, movie/film.\n"
            "Typische Schreibweisen (AE / BE): color/colour, center/centre, traveled/travelled, program/programme.\n"
            "Wortbildung hilft beim Textverstehen: Präfixe (un-, dis-, re-), Suffixe (-tion, -able, -ful, -less) und Konversion (to offer → the offer).",
            "AE: „We took the elevator in the fall.“ = BE: „We took the lift in autumn.“",
            "zeitung",
            8,
            1,
        ),
        T(
            "en-kanada",
            "Kanada, Nordamerika-Geschichte & Jugendliteratur",
            "Zentrale historische und kulturelle Themen zu den USA und Kanada auf Englisch sicher beschreiben.",
            "Der Themenbereich Nordamerika verbindet Landeskunde und Geschichte: indigene Bevölkerung (First Nations / Native Americans), europäische Besiedlung, Sklaverei und Bürgerrechtsbewegung.\n"
            "Kanada ist zweisprachig (Englisch und Französisch als Amtssprachen), flächenmäßig das zweitgrößte Land der Erde und stark durch Einwanderung geprägt.\n"
            "In der amerikanischen Jugendliteratur untersucht man Raum, Zeit, Handlung (plot) und Figurenbeziehungen sowie Perspektiven (narrative perspective).",
            "In Canada both English and French are official languages; Ottawa is the capital, Toronto the largest city.",
            "zeitung",
            8,
            2,
        ),
    ],
    "informationstechnologie": [
        T(
            "it-db",
            "Datenbanksysteme: Tabellen, Schlüssel & Abfragen",
            "Relationale Datenbanken aus Tabellen, Datensätzen, Feldern und Primärschlüsseln aufbauen und abfragen.",
            "Eine Datenbank speichert große Datenmengen strukturiert, widerspruchsfrei und schnell durchsuchbar in Tabellen (Relationen).\n"
            "Jede Zeile ist ein Datensatz (Objekt), jede Spalte ein Attribut (Feld mit festgelegtem Datentyp wie Text, Zahl, Datum).\n"
            "Der Primärschlüssel identifiziert jeden Datensatz eindeutig (z. B. KundenNr oder SchülerID – niemals doppelt!).\n"
            "Mit einem Fremdschlüssel verknüpft man zwei Tabellen (Beziehung, z. B. 1:n); Abfragen filtern gezielt (SELECT … FROM … WHERE …).",
            "In einer Ausleih-Datenbank verweist der Fremdschlüssel „BuchID“ in der Ausleih-Tabelle auf den Primärschlüssel der Tabelle „Bücher“.",
            "computer",
            9,
            2,
        ),
        T(
            "it-cad",
            "Technisches Zeichnen & CAD (WPFG I)",
            "Dreitafelprojektion, Bemaßung und Grundkörper im CAD-System korrekt anwenden.",
            "Im technischen Zeichnen und CAD (Computer Aided Design) werden Werkstücke eindeutig in Vorderansicht, Draufsicht und Seitenansicht dargestellt.\n"
            "Sichtbare Kanten zeichnet man als Volllinie, verdeckte Kanten als Strichlinie, Symmetrieachsen als Strichpunktlinie.\n"
            "Maßzahlen stehen immer in Millimeter (ohne „mm“ dahinter) mittig über bzw. links neben der Maßlinie.\n"
            "Im 3D-CAD entstehen Körper oft aus einer 2D-Skizze durch Extrusion (Herausziehen) oder Rotation sowie boolesche Operationen (Vereinigen, Abziehen).",
            "Ein Quader 60 × 40 × 20 mit durchgehender Bohrung Ø 12 wird im CAD durch Extrusion und Abziehen eines Zylinders modelliert.",
            "werk",
            9,
            2,
        ),
    ],
    "chemie": [
        T(
            "ch-katalyse",
            "Katalyse & chemische Fachsprache vertieft",
            "Wirkungsweise von Katalysatoren erklären sowie Summenformeln und binäre Verbindungen benennen.",
            "Ein Katalysator beschleunigt eine chemische Reaktion, indem er einen neuen Reaktionsweg mit geringerer Aktivierungsenergie eröffnet.\n"
            "Wichtig: Der Katalysator nimmt zwar an Zwischenschritten teil, liegt am Ende aber unverändert wieder vor (er wird nicht verbraucht!).\n"
            "Für Reaktionsgleichungen unterscheidet man konsequent zwischen Stoffebene (Wortgleichung) und Teilchenebene (Formelgleichung mit angepassten Koeffizienten).\n"
            "Binäre Verbindungen aus Metall + Nichtmetall erhalten die Endung „-id“ (z. B. Natriumchlorid, Magnesiumoxid).",
            "Im Auto-Katalysator setzen Edelmetalle wie Platin schädliche Abgase schon bei niedrigeren Temperaturen in ungiftigere Stoffe um.",
            "reaktion",
            8,
            2,
        ),
    ],
    "deutsch": [
        T(
            "de-epochen",
            "Aufklärung, Klassik & Zitieren in Textuntersuchungen",
            "Ideale der Aufklärung (Lessing) und Klassik (Goethe) einordnen und Textbelege sauber zitieren.",
            "Die Epoche der Aufklärung (18. Jh.) betont Vernunft, Toleranz und Eigenverantwortung („Habe Mut, dich deines eigenen Verstandes zu bedienen“ – Kant).\n"
            "Im Sturm und Drang sowie der Weimarer Klassik (z. B. Goethe) stehen das Spannungsfeld von Gefühl vs. Vernunft und Humanität im Mittelpunkt.\n"
            "Bei Textanalysen und Stellungnahmen werden Behauptungen immer mit wörtlichen oder sinngemäßen Belegen gestützt.\n"
            "Wörtliche Zitate stehen in Anführungszeichen und erhalten die genaue Zeilen-/Seitenangabe in Klammern (z. B. Z. 12–14).",
            "In Lessings Ringparabel (Nathan der Weise) steht religiöse Toleranz statt Ausgrenzung im Zentrum.",
            "text",
            8,
            2,
        ),
    ],
    "geographie": [
        T(
            "ge-grenzen",
            "USA vs. Brasilien: Wirtschaft, Grenzen & Lebensweisen",
            "Wirtschaftskraft sowie äußere und innere Grenzen in Nord- und Südamerika vergleichen.",
            "Die USA sind eine führende Hochtechnologie- und Dienstleistungsnation mit weltweitem kulturellem Einfluss; Brasilien ist das größte Schwellenland Südamerikas mit starken Rohstoff- und Agrarexporten.\n"
            "In beiden Großräumen gibt es starke soziale Gegensätze zwischen Arm und Reich sowie räumliche Abgrenzungen.\n"
            "Man unterscheidet äußere politische Grenzen (z. B. USA–Mexiko mit Grenzsicherung und Migration) von inneren sozialen Grenzen wie Gated Communities neben Favelas in Metropolen wie São Paulo.",
            "Gated Communities sind abgeschottete, bewachte Wohnanlagen reicher Bewohner inmitten sozial ungleicher Großstädte.",
            "globus",
            8,
            2,
        ),
    ],
}


BEREICHE_MAP = {
    "physik": [
        {
            "id": "ph-thermo",
            "titel": "Thermodynamik (Wärmelehre)",
            "beschreibung": "Teilchenmodell, innere Energie, Temperaturmessung, Ausdehnung & Anomalie des Wassers, Wärmetransport und Schülerversuche.",
            "topics": ["ph-teilchen", "ph-energie", "ph-messen", "ph-anomalie", "ph-leitung", "ph-stroemung", "ph-strahlung", "ph-versuche"],
        },
        {
            "id": "ph-mech",
            "titel": "Mechanik & Energie",
            "beschreibung": "Kraftwandler (Hebel, Flaschenzug, schiefe Ebene), Arbeit, Leistung, Energieformen, Energieerhaltung & Wirkungsgrad.",
            "topics": ["ph-mechanik", "ph-kraftwandler", "ph-leistung"],
        },
        {
            "id": "ph-el",
            "titel": "Elektrizitätslehre",
            "beschreibung": "Elektrostatik, elektrisches Feld & Influenz, gerichteter Stromfluss, Stromstärke I und elektrische Sicherheit.",
            "topics": ["ph-elektrizitaet", "ph-elektrostatik", "ph-stromkreis"],
        },
        {
            "id": "ph-wahl",
            "titel": "Wahlbereich: Astronomie & Akustik",
            "beschreibung": "Weltbilder, Sonnensystem und Milchstraße oder Schallausbreitung, Frequenz, Amplitude & Gehörschutz.",
            "topics": ["ph-astronomie", "ph-akustik"],
        },
    ],
    "mathematik": [
        {
            "id": "ma-geo",
            "titel": "Geometrie: Vierecke, Drehung & Raum",
            "beschreibung": "Eigenschaften spezieller Vierecke, Drehung & Punktspiegelung (Mathe I), Raumgeometrie, Axialschnitte & Schrägbilder.",
            "topics": ["ma-vierecke", "ma-drehung", "ma-raum", "ma-dreiecke", "ma-konstruktion"],
        },
        {
            "id": "ma-alg",
            "titel": "Terme, Gleichungen & Bruchterme",
            "beschreibung": "Binomische Formeln, quadratische Extremwerte (Mathe I), lineare Gleichungen/Ungleichungen & Bruchterme mit Definitionsmenge.",
            "topics": ["ma-terme", "ma-extremwerte", "ma-gleichungen", "ma-brueche"],
        },
        {
            "id": "ma-fkt",
            "titel": "Lineare Funktionen & Determinanten",
            "beschreibung": "y = mx + t, Steigungsdreiecke, parallele/orthogonale Geraden & Flächenberechnung mit Determinanten (Mathe I).",
            "topics": ["ma-funktionen", "ma-determinante"],
        },
        {
            "id": "ma-stoch",
            "titel": "Daten & Zufall",
            "beschreibung": "Ergebnis, Ereignis, Baumdiagramme, Vierfeldertafeln und relative Häufigkeiten.",
            "topics": ["ma-zufall"],
        },
    ],
    "chemie": [
        {
            "id": "ch-praxis",
            "titel": "Arbeitsweisen, Stoffe & Trennverfahren",
            "beschreibung": "Gefahrstoffe, Laborsicherheit, Kenngrößen, Nachweise (Glimmspan, Knallgas, Kalkwasser) & Trennverfahren.",
            "topics": ["ch-labor", "ch-stoffe", "ch-trennen"],
        },
        {
            "id": "ch-aufbau",
            "titel": "Teilchen, Atombau & Bindungen",
            "beschreibung": "Kern-Hülle-Modell, Periodensystem, Ionengitter, Moleküle, Metallgitter & chemische Formeln.",
            "topics": ["ch-atome", "ch-atom", "ch-bindung"],
        },
        {
            "id": "ch-reakt",
            "titel": "Chemische Reaktion, Katalyse & Stoffumsatz",
            "beschreibung": "Energieumsatz, Katalyse, Verbrennung & Brandschutz sowie Stoffmenge (Mol), molare Masse und Alkane.",
            "topics": ["ch-reaktion", "ch-katalyse", "ch-verbrennung", "ch-stoffumsatz"],
        },
    ],
    "deutsch": [
        {
            "id": "de-lesen-lit",
            "titel": "Lesen, Literatur & Medien",
            "beschreibung": "Lesestrategien, pragmatische Texte & Medienkritik sowie Epochen (Aufklärung/Klassik) und Zitiertechnik.",
            "topics": ["de-lesen", "de-pragmatisch", "de-epochen"],
        },
        {
            "id": "de-schreiben-sprechen",
            "titel": "Schreiben, Argumentieren & Präsentieren",
            "beschreibung": "Inhaltsangabe, Stellungnahme, Argumentationsaufbau, sprachliche Mittel, Debatte, Vortrag & szenisches Spiel.",
            "topics": ["de-schreiben", "de-sprache", "de-sprechen", "de-szenisch"],
        },
        {
            "id": "de-sprache-rs",
            "titel": "Grammatik, Konjunktiv & Rechtschreibung",
            "beschreibung": "Konjunktiv I/II, Satzbau, Infinitiv-/Partizipgruppen, Kommasetzung, Fremdwörter und Textüberarbeitung.",
            "topics": ["de-grammatik", "de-ueberarbeiten"],
        },
    ],
    "englisch": [
        {
            "id": "en-tenses",
            "titel": "Alle Zeitformen (+ / − / ? / Signalwörter)",
            "beschreibung": "Simple Present & Progressive, Simple Past & Progressive (+ unregelmäßige Verben), Present/Past Perfect (since/for) & Future Tenses.",
            "topics": ["en-tenses-present", "en-tenses-past", "en-tenses-perfect", "en-tenses-future"],
        },
        {
            "id": "en-gr",
            "titel": "Grammatik: Passiv, Modals, If-Clauses, Pronomen & Fragen",
            "beschreibung": "Passive Voice (alle Zeiten) & Personal Passive, Modals & Ersatzformen, If-Clauses Typ 0–3, Reflexive/Each Other & Questions.",
            "topics": ["en-passive", "en-modals", "en-if3", "en-pronomen", "en-fragen", "en-grammatik"],
        },
        {
            "id": "en-voc",
            "titel": "Wortschatz: Phrasal Verbs, Linking Words & AE vs. BE",
            "beschreibung": "Phrasal Verbs, Verb + to-infinitive/-ing, Linking Words, Wortbildung und American vs. British English.",
            "topics": ["en-vokabel-bausteine", "en-aebe"],
        },
        {
            "id": "en-land",
            "titel": "USA, Kanada & Jugendliteratur",
            "beschreibung": "Nordamerika-Geschichte, USA & Metropolen, zweisprachiges Kanada, interkulturelle Kompetenzen & Literatur.",
            "topics": ["en-usa", "en-kanada", "en-interkulturell"],
        },
        {
            "id": "en-skill",
            "titel": "Skills: Reading, Writing & Mediation",
            "beschreibung": "Lesetechniken (skimming/scanning), Textproduktion mit Linking Words, Sprachmittlung & Lernstrategien.",
            "topics": ["en-fertigkeiten", "en-methoden"],
        },
    ],
    "geographie": [
        {
            "id": "ge-am",
            "titel": "Doppelkontinent Amerika",
            "beschreibung": "Naturraum, Hurrikans/Tornados/Blizzards & Erdbeben, Besiedlung & Stadtentwicklung, Landwirtschaft/Rohstoffe sowie USA vs. Brasilien & Grenzen.",
            "topics": ["eo-amerika", "geo-stuerme", "eo-staedte", "eo-wirtschaft", "ge-grenzen"],
        },
        {
            "id": "ge-as",
            "titel": "Asien: China, Indien & Russland",
            "beschreibung": "Monsun & Naturräume, Weltwirtschaftsmächte China & Indien, Lebensbedingungen sowie Russland (Taiga, Tundra, Permafrost).",
            "topics": ["eo-asien", "eo-russland"],
        },
        {
            "id": "ge-gl",
            "titel": "Globalisierung & Aktuelle Raumfragen",
            "beschreibung": "Globale Lieferketten im Alltag, aktuelle geographische Fragestellungen und bilinguale Grundlagen.",
            "topics": ["eo-global", "eo-aktuell", "eo-bilingual"],
        },
    ],
    "geschichte": [
        {
            "id": "gs-rev",
            "titel": "Aufklärung & Revolutionen (1776–1789)",
            "beschreibung": "Ideen der Aufklärung, Unabhängigkeit der USA 1776 und die Französische Revolution 1789.",
            "topics": ["ge-aufklaerung", "ge-amerika", "ge-frankreich"],
        },
        {
            "id": "gs-nat",
            "titel": "Napoleon, Restauration & 1848",
            "beschreibung": "Napoleon und Bayern 1806, Wiener Kongress, Hambacher Fest 1832 und Märzrevolution 1848.",
            "topics": ["ge-napoleon", "ge-restauration"],
        },
        {
            "id": "gs-reich",
            "titel": "Industrialisierung & Kaiserreich 1871",
            "beschreibung": "Technischer Wandel, Soziale Frage und Gründung des Deutschen Kaiserreichs 1871.",
            "topics": ["ge-industrie", "ge-kaiserreich"],
        },
        {
            "id": "gs-meth",
            "titel": "Methoden, Längsschnitt & Bilingual",
            "beschreibung": "Quellen, Karikaturen, Zeitstrahl und Längsschnitt zu Kriegen & Freiheitskämpfen.",
            "topics": ["ge-methoden", "ge-kriege", "ge-bilingual"],
        },
    ],
    "biologie": [
        {
            "id": "bi-klein",
            "titel": "Mikroorganismen & Viren",
            "beschreibung": "Aufbau und Vermehrung von Bakterien, Pilzen/Hefen und Viren sowie Rolle in Biotechnologie & Stoffkreisläufen.",
            "topics": ["bi-mikro", "bi-viren"],
        },
        {
            "id": "bi-abw",
            "titel": "Immunsystem, Impfen & Medizin",
            "beschreibung": "Äußere Abwehr, Blut, spezifische Immunreaktion, aktive/passive Immunisierung, Allergien, Antibiotika & HIV.",
            "topics": ["bi-immun", "bi-medizin"],
        },
        {
            "id": "bi-ev",
            "titel": "Mensch, Evolution & Erkenntnisgewinnung",
            "beschreibung": "Entwicklung & Identität, Evolution & Vorläufigkeit biologischen Wissens sowie naturwissenschaftliches Arbeiten.",
            "topics": ["bi-entwicklung", "bi-evolution", "bi-arbeiten"],
        },
    ],
    "informationstechnologie": [
        {
            "id": "it-code",
            "titel": "Algorithmen & Programmierung",
            "beschreibung": "EVA-Prinzip, Sequenz, Verzweigung, Schleifen, Variablen und Operatoren.",
            "topics": ["it-algorithmen"],
        },
        {
            "id": "it-office",
            "titel": "Tabellenkalkulation & Datenbanken",
            "beschreibung": "Formeln, Zellbezüge & WENN-Funktion sowie relationale Tabellen, Primär-/Fremdschlüssel und Abfragen.",
            "topics": ["it-tabellen", "it-db"],
        },
        {
            "id": "it-prax",
            "titel": "Textverarbeitung, CAD & Datennetze",
            "beschreibung": "Dokumentgestaltung, Technisches Zeichnen / CAD (WPFG I), Datennetze, IP und Datenschutz.",
            "topics": ["it-text", "it-cad", "it-grafik", "it-netze"],
        },
    ],
}


KARTEN_AUSBAU = {
    "physik": [
        K("w8_ph01", "warum", "ph-anomalie", "Warum schwimmt Eis auf flüssigem Wasser und wieso gefriert ein tiefer See meist nicht bis zum Grund?", "Weil Wasser bei +4 °C seine größte Dichte hat; beim weiteren Abkühlen bis 0 °C dehnt es sich aus, sodass Eis geringere Dichte besitzt und oben schwimmt, während unten 4 °C warmes Wasser bleibt.", "Diese Anomalie des Wassers schützt Fische im Winter vor dem Erfrieren.", "Anomalie des Wassers"),
        K("w8_ph02", "fehler", "ph-anomalie", "Typischer Fehler: Dehnen sich alle Flüssigkeiten beim Abkühlen immer weiter zusammen?", "Nein – Wasser zieht sich nur bis +4 °C zusammen und dehnt sich zwischen +4 °C und 0 °C wieder aus (Anomalie des Wassers).", "Darum platzen volle Wasserflaschen im Gefrierfach.", "Anomalie des Wassers"),
        K("w8_ph03", "merksatz", "ph-kraftwandler", "Wie lautet die Goldene Regel der Mechanik für Kraftwandler?", "Was man an Kraft spart, muss man an Weg zusetzen (die verrichtete Arbeit W = F · s bleibt im Idealfall gleich).", "Kein Hebel und kein Flaschenzug kann Arbeit einsparen.", "Kraftwandler"),
        K("w8_ph04", "rechnen", "ph-kraftwandler", "Eine Kiste mit Gewichtskraft 600 N soll mit einem 3-Seil-Flaschenzug um 2 m gehoben werden. Wie groß sind Zugkraft F und Zugweg s (ohne Reibung)?", "Zugkraft F = 600 N / 3 = 200 N; Zugweg s = 3 · 2 m = 6 m.", "W = F · s = 200 N · 6 m = 1200 J, genau wie 600 N · 2 m.", "Flaschenzug"),
        K("w8_ph05", "rechnen", "ph-kraftwandler", "Ein zweiseitiger Hebel hat links Kraftarm l₁ = 0,6 m und rechts Lastarm l₂ = 0,2 m mit Last F₂ = 300 N. Welche Kraft F₁ hält ihn im Gleichgewicht?", "F₁ = (F₂ · l₂) / l₁ = (300 N · 0,2 m) / 0,6 m = 100 N.", "Dreimal längerer Kraftarm bedeutet nur ein Drittel der Kraft.", "Hebelgesetz"),
        K("w8_ph06", "definition", "ph-leistung", "Wie grenzt man Arbeit W und Leistung P voneinander ab, und wie lauten ihre Formeln?", "Arbeit W = F · s (Einheit Joule, J) beschreibt die übertragene Energie; Leistung P = W / t (Einheit Watt, W) beschreibt, wie schnell diese Arbeit verrichtet wird.", "Große Leistung bedeutet viel Energieumsatz in kurzer Zeit.", "Arbeit & Leistung"),
        K("w8_ph07", "rechnen", "ph-leistung", "Ein Motor erhält 500 J elektrische Energie und gibt 350 J nutzbare Hubarbeit ab. Wie groß ist sein Wirkungsgrad η?", "η = E_nutz / E_zu = 350 J / 500 J = 0,70 = 70 %.", "Die restlichen 150 J gehen z. B. durch Reibung als Wärme an die Umgebung.", "Wirkungsgrad"),
        K("w8_ph08", "warum", "ph-elektrostatik", "Was passiert auf Teilchenebene, wenn ein Kunststoffstab durch Reiben negativ aufgeladen wird?", "Reibung überträgt Elektronen aus der Atomhülle auf den Stab; der Stab hat dann Elektronenüberschuss, während der Reibungspartner Elektronenmangel (positive Ladung) behält.", "Positive Atomkerne bleiben im Festkörper an ihrem Platz.", "Elektrostatik"),
        K("w8_ph09", "definition", "ph-elektrostatik", "Was versteht man unter elektrischer Influenz?", "Die Verschiebung freier Ladungen innerhalb eines Leiters durch ein äußeres elektrisches Feld, ohne dass ein direkter Kontakt stattfindet.", "Dadurch werden z. B. leichte Papierschnipsel von einem geladenen Kamm angezogen.", "Influenz"),
        K("w8_ph10", "rechnen", "ph-stromkreis", "Durch einen Draht fließt in 4 Sekunden eine Ladung von 12 C. Wie groß ist die elektrische Stromstärke I?", "I = Q / t = 12 C / 4 s = 3 A.", "1 Ampere entspricht 1 Coulomb Ladung pro Sekunde.", "Stromstärke"),
        K("w8_ph11", "fehler", "ph-stromkreis", "Wie muss ein Stromstärkemessgerät (Amperemeter) in den Stromkreis geschaltet werden, und warum darf es nie parallel zur Quelle angeschlossen werden?", "Es wird in Reihe zum Verbraucher geschaltet; parallel zur Quelle würde wegen des sehr kleinen Innenwiderstands ein gefährlicher Kurzschluss entstehen.", "Stromstärke fließt DURCH das Amperemeter – daher Reihenschaltung.", "Stromstärkemessung"),
    ],
    "mathematik": [
        K("w8_ma01", "rechnen", "ma-extremwerte", "Bestimme Extremwertart, Extremwert und zugehöriges x für T(x) = −3(x + 2)² + 7.", "Maximum T_max = 7 für x = −2.", "Da der Faktor a = −3 < 0 ist, öffnet die Parabel nach unten → Maximum bei x = −2.", "Quadratische Terme"),
        K("w8_ma02", "rechnen", "ma-extremwerte", "Bringe T(x) = 2x² − 12x + 23 durch quadratische Ergänzung in Scheitelform und lies das Minimum ab.", "T(x) = 2(x² − 6x) + 23 = 2[(x − 3)² − 9] + 23 = 2(x − 3)² + 5 → T_min = 5 für x = 3.", "Erst den Vorfaktor 2 aus den x-Gliedern ausklammern, dann mit (6/2)² = 9 ergänzen.", "Quadratische Ergänzung"),
        K("w8_ma03", "fehler", "ma-extremwerte", "Worauf muss man achten, wenn man aus T(x) = 4(x − 1)² − 9 das Minimum abliest?", "Das Minimum liegt bei x = +1 (Vorzeichen in der Klammer umkehren!), und der Minimalwert ist −9.", "Für x = 1 wird die Klammer (x − 1)² gleich 0.", "Scheitelform"),
        K("w8_ma04", "rechnen", "ma-determinante", "Eine Gerade g hat die Steigung m₁ = 2. Welche Steigung m₂ hat jede zu g senkrechte (orthogonale) Gerade?", "m₂ = −0,5 (bzw. −1/2), weil m₁ · m₂ = −1 gelten muss.", "Negativer Kehrwert: Vorzeichen umdrehen und Zähler/Nenner tauschen.", "Orthogonale Geraden"),
        K("w8_ma05", "rechnen", "ma-determinante", "Berechne den Flächeninhalt des Dreiecks mit den aufspannenden Vektoren u = (5|1) und v = (2|4).", "A = ½ · |5 · 4 − 1 · 2| = ½ · |20 − 2| = 9 FE.", "Mit der zweireihigen Determinante |u_x · v_y − u_y · v_x| spart man aufwendige Höhenberechnungen.", "Determinante"),
    ],
    "englisch": [
        K("w8_en01", "merksatz", "en-if3", "Wie bildet man einen If-Clause Type 3 und wann benutzt man ihn?", "If + Past Perfect (had + 3. Verbform), Hauptsatz: would/could/might + have + 3. Verbform – für unerfüllbare Bedingungen in der Vergangenheit.", "Beispiel: If she had left earlier, she would have caught the train.", "If-Clauses Typ 3"),
        K("w8_en02", "rechnen", "en-if3", "Ergänze korrekt (Type 3): „If we ____ (check) the map, we ____ (not get) lost.“", "If we had checked the map, we would not have got(ten) lost.", "Niemals „would“ im if-Teil verwenden!", "If-Clauses Typ 3"),
        K("w8_en03", "fehler", "en-if3", "Was ist falsch an dem Satz: „If Tom would have studied more, he passed the exam“?", "Im if-Teil steht Past Perfect (had studied) statt would have; im Hauptsatz steht would have passed: „If Tom had studied more, he would have passed the exam.“", "Typ-3-Regel: had + 3. Form im if-Teil, would have + 3. Form im Hauptsatz.", "If-Clauses Typ 3"),
        K("w8_en04", "definition", "en-grammatik", "Wann verwendet man das Personal Passive (z. B. „He is said to be…“) statt des normalen Passivs?", "Wenn man Meinungen, Gerüchte oder Berichte über eine Person wiedergibt: Subjekt + is/are said/believed/known + to-Infinitiv.", "Statt „People say that he lives in NYC“ schreibt man „He is said to live in NYC“.", "Personal Passive"),
        K("w8_en05", "rechnen", "en-grammatik", "Setze ins Passiv: „Someone stole my bike yesterday.“", "My bike was stolen yesterday.", "Das Objekt „my bike“ wird Subjekt; da „yesterday“ Simple Past verlangt, nutzt man was + 3. Form (stolen).", "Passiv"),
        K("w8_en06", "fehler", "en-pronomen", "Worin liegt der Bedeutungsunterschied zwischen „They blamed themselves“ und „They blamed each other“?", "„themselves“ bedeutet: jeder gab sich selbst die Schuld; „each other“ bedeutet: sie gaben sich gegenseitig die Schuld.", "each other = einander (wechselseitig); themselves = sich selbst.", "Pronomen"),
        K("w8_en07", "fehler", "en-pronomen", "Warum ist „We met us at the station“ falsches Englisch?", "„to meet“ wird im Englischen ohne Reflexivpronomen verwendet – richtig heißt es „We met at the station“ (oder „met each other“).", "Typische Übersetzungsfalle aus dem Deutschen („wir trafen uns“).", "Reflexivverben"),
        K("w8_en08", "anwendung", "en-pronomen", "Forme mit zwei Objekten um (mit Präposition): „My uncle sent me a postcard from Toronto.“", "My uncle sent a postcard to me from Toronto.", "Steht das Sachobjekt vor dem Personenobjekt, braucht man meist „to“ (give/send/show) oder „for“ (buy/cook).", "Verbs with two objects"),
        K("w8_en09", "merksatz", "en-fragen", "Wann braucht man bei englischen Fragen KEIN Hilfsverb do/does/did?", "Bei Subject Questions, in denen who oder what selbst das Subjekt (der Handelnde) ist – z. B. „Who broke the window?“.", "Fragt man nach dem Objekt („Who did you call?“), bleibt do/does/did nötig.", "Subject/Object Questions"),
        K("w8_en10", "fehler", "en-fragen", "Erkläre den Unterschied zwischen „an exciting book“ und „an excited reader“.", "Das -ing-Partizip (exciting) beschreibt, welche Wirkung etwas hat; das -ed-Partizip (excited) beschreibt, wie sich jemand fühlt.", "Ebenso: boring (langweilig) vs. bored (gelangweilt).", "Partizipien"),
        K("w8_en11", "definition", "en-aebe", "Nenne vier typische Vokabelpaare zwischen American English (AE) und British English (BE).", "elevator / lift · sidewalk / pavement · fall / autumn · truck / lorry (auch vacation / holiday, soccer / football).", "AE und BE unterscheiden sich in Wortschatz, Rechtschreibung (color/colour) und Aussprache.", "AE vs. BE"),
        K("w8_en12", "anwendung", "en-aebe", "Wie lautet die britische Schreibweise zu den AE-Wörtern „center“, „color“ und „traveled“?", "centre, colour, travelled.", "AE nutzt oft -er, -or und einfaches -l; BE nutzt -re, -our und doppeltes -ll.", "AE vs. BE"),
        K("w8_en13", "definition", "en-kanada", "Welche beiden Amtssprachen hat Kanada, wie heißt seine Hauptstadt und warum spielt Französisch dort eine wichtige Rolle?", "Amtssprachen sind Englisch und Französisch; Hauptstadt ist Ottawa; besonders in Québec prägen Nachfahren französischer Siedler Kultur und Sprache.", "Toronto ist die größte Stadt, Ottawa die Hauptstadt.", "Kanada"),
        K("w8_en14", "merksatz", "en-fertigkeiten", "Wofür stehen die Lesetechniken skimming und scanning?", "Skimming = überfliegend lesen, um die Hauptaussage (gist) zu erfassen; Scanning = gezielt nach einzelnen Fakten, Zahlen oder Namen suchen.", "Vor dem Detail-Lesen spart skimming/scanning viel Zeit in Tests.", "Lesetechniken"),
    ],
    "informationstechnologie": [
        K("w8_it01", "definition", "it-db", "Was ist der Unterschied zwischen Datensatz, Attribut und Primärschlüssel in einer Datenbanktabelle?", "Ein Datensatz ist eine Zeile (ein Objekt), ein Attribut ist eine Spalte (eine Eigenschaft), und der Primärschlüssel identifiziert jeden Datensatz eindeutig.", "Zwei Schüler können gleich heißen – daher braucht man eine eindeutige SchülerID als Primärschlüssel.", "Datenbanksysteme"),
        K("w8_it02", "warum", "it-db", "Wozu braucht man in relationalen Datenbanken einen Fremdschlüssel?", "Er verknüpft Datensätze einer Tabelle eindeutig mit dem Primärschlüssel einer anderen Tabelle, um doppelte Datenspeicherung (Redundanz) zu vermeiden.", "Beispiel: In der Bestelltabelle steht nur die KundenNr, nicht jedes Mal Name und Adresse.", "Fremdschlüssel"),
        K("w8_it03", "anwendung", "it-db", "Was bewirkt die Abfrage „SELECT Name FROM Schueler WHERE Klasse = '8a'“?", "Sie gibt aus der Tabelle „Schueler“ die Namen aller Datensätze aus, bei denen im Feld „Klasse“ der Wert „8a“ steht.", "SELECT wählt Spalten, FROM die Tabelle und WHERE filtert Zeilen.", "SQL-Abfragen"),
        K("w8_it04", "merksatz", "it-cad", "Welche drei Linienarten unterscheidet man beim Technischen Zeichnen für sichtbare Kanten, verdeckte Kanten und Symmetrieachsen?", "Volllinie für sichtbare Kanten, Strichlinie für verdeckte Kanten, Strichpunktlinie für Symmetrie- bzw. Mittelachsen.", "Ohne diese Normung könnten Werkstätten Baupläne missverstehen.", "Technisches Zeichnen"),
        K("w8_it05", "fehler", "it-cad", "Was ist beim Bemaßen technischer Zeichnungen an Maßzahlen unbedingt zu beachten?", "Maßzahlen stehen in Millimeter (ohne Einheit „mm“), zentriert über waagerechten bzw. links neben senkrechten Maßlinien.", "Einheit „mm“ weglassen, weil Millimeter der verbindliche Standard im Maschinenbau/CAD ist.", "Bemaßung"),
        K("w8_it06", "definition", "it-algorithmen", "Was beschreibt das EVA-Prinzip in der Datenverarbeitung?", "Eingabe → Verarbeitung → Ausgabe: Daten werden eingelesen, vom Programm verarbeitet und als Ergebnis ausgegeben.", "Gilt vom Taschenrechner bis zum Webbrowser.", "EVA-Prinzip"),
    ],
    "chemie": [
        K("w8_ch01", "definition", "ch-katalyse", "Wie wirkt ein Katalysator und warum wird er in einer Reaktionsgleichung nicht als Ausgangsstoff verbraucht?", "Er setzt die Aktivierungsenergie herab, indem er einen günstigeren Reaktionsweg ermöglicht, und geht aus der Reaktion chemisch unverändert wieder hervor.", "Deshalb steht der Katalysator oft über dem Reaktionspfeil statt auf der Eduktseite.", "Katalyse"),
        K("w8_ch02", "anwendung", "ch-katalyse", "Wie lautet die Formelgleichung für die Reaktion von Wasserstoff und Sauerstoff zu Wasser?", "2 H₂ + O₂ → 2 H₂O.", "Links und rechts müssen gleich viele Atome jeder Sorte stehen (4 H-Atome, 2 O-Atome).", "Formelgleichung"),
        K("w8_ch03", "definition", "ch-katalyse", "Worin unterscheidet sich eine Verhältnisformel (z. B. NaCl) von einer Molekülformel (z. B. CO₂)?", "Die Molekülformel gibt die genaue Atomzahl in einem einzelnen Molekül an; die Verhältnisformel gibt das kleinste Zahlenverhältnis der Ionen im Ionengitter an.", "Bei Salzen wie NaCl gibt es keine einzelnen Moleküle, sondern riesige Ionengitter.", "Formelsprache"),
    ],
    "deutsch": [
        K("w8_de01", "merksatz", "de-epochen", "Welche Grundideen prägen die Epoche der Aufklärung im 18. Jahrhundert?", "Vertrauen auf den eigenen Verstand, religiöse und menschliche Toleranz sowie eigenverantwortliches Handeln.", "Leitsatz nach Kant: „Habe Mut, dich deines eigenen Verstandes zu bedienen!“", "Aufklärung"),
        K("w8_de02", "anwendung", "de-epochen", "Wie belegt man eine Textaussage in einer Textuntersuchung formal richtig?", "Behauptung formulieren, genaues wörtliches Zitat in Anführungszeichen (oder sinngemäßen Beleg mit „vgl.“) anfügen und Zeilen- oder Seitenzahl in Klammern angeben.", "Ohne Beleg bleibt jede Deutung nur eine unbewiesene Behauptung.", "Zitiertechnik"),
    ],
    "geographie": [
        K("w8_ge01", "definition", "ge-grenzen", "Was unterscheidet äußere politische Grenzen von inneren sozialen Grenzen am Beispiel Amerikas?", "Äußere Grenzen trennen Staaten politisch (z. B. USA–Mexiko); innere Grenzen entstehen innerhalb von Städten zwischen Arm und Reich (z. B. Gated Communities neben Favelas).", "Beide Grenzformen zeigen wirtschaftliche und soziale Ungleichheiten im Raum.", "Grenzen in Amerika"),
        K("w8_ge02", "warum", "ge-grenzen", "Warum zählt Brasilien trotz großer Städte und Industrie als Schwellenland statt als Industrieland wie die USA?", "Trotz starker Rohstoff- und Agrarexporte gibt es große regionale und soziale Gegensätze (Armut, informelle Siedlungen, geringeres Pro-Kopf-Einkommen).", "Die USA hingegen sind geprägt von Hochtechnologie, Dienstleistungen und hohem Wohlstandsniveau – bei dennoch spürbarer sozialer Spannbreite.", "USA vs. Brasilien"),
    ],
}
