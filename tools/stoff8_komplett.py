# -*- coding: utf-8 -*-
"""
Stage 8 LehrplanPLUS Realschule Bayern Grade 8 (WPFG I) completeness pass:
Ensures literally every official Grade 8 topic, subtopic, phenomenon, process, and detail
across all promotion subjects (Vorrückungsfächer) is explicitly covered with explanations,
reference tables, and active-recall cards.

All texts and questions are freshly authored from official LehrplanPLUS outlines.
"""


def T(tid, titel, lernziel, text, beispiel, grafik, dauer=10, niveau=2, tabellen=None):
    d = {
        "id": tid,
        "titel": titel,
        "lernziel": lernziel,
        "text": text,
        "beispiel": beispiel,
        "grafik": grafik,
        "dauer": dauer,
        "niveau": niveau,
    }
    if tabellen:
        d["tabellen"] = tabellen
    return d


def K(cid, typ, topic, frage, antwort, erklaerung, unterthema="LehrplanPLUS · Klasse 8"):
    return {
        "id": cid,
        "typ": typ,
        "thema": topic,
        "unterthema": unterthema,
        "frage": frage,
        "antwort": antwort,
        "erklaerung": erklaerung,
    }


THEMEN_KOMPLETT = {
    "geographie": [
        T(
            "geo-stuerme",
            "Naturgefahren Amerikas: Hurrikan, Tornado, Blizzard & Erdbeben",
            "Entstehung, Aufbau und Auswirkungen von Hurrikans, Tornados, Blizzards, Erdbeben und Vulkanismus in Amerika erklären.",
            "Der Doppelkontinent Amerika ist durch vielfältige Naturrisiken geprägt — vom Pazifischen Feuerring im Westen bis zu schweren Stürmen in der Mitte und an den Küsten:\n"
            "• Hurrikan (tropischer Wirbelsturm): Entsteht über mindestens 26,5 °C warmem tropischem Meerwasser (Atlantik/Karibik/Golf von Mexiko). Feuchte Luft steigt auf, kondensiert (setzt Wärme frei) und gerät durch die Corioliskraft in Rotation. Im Zentrum liegt das ruhige „Auge“, darum die zerstörerische Eyewall mit Orkanböen, Starkregen und Sturmfluten. An Land schwächt er sich ab, weil der Nachschub an warmem Wasser fehlt.\n"
            "• Tornado (Großräumige Windhose): Entsteht besonders in den Inneren Ebenen („Tornado Alley“), da die Rocky Mountains Nord-Süd verlaufen und keine Gebirgsbarriere im Weg steht: Kalte, trockene Polarluft aus Norden prallt auf feuchtwarme Luft vom Golf von Mexiko; starke Höhenwinde kippen die Luftwalze senkrecht. Sehr kleinräumig (wenige 100 m), aber extrem hohe Windgeschwindigkeiten (> 300 km/h).\n"
            "• Blizzard: Schwerer nordamerikanischer Winter- und Schneesturm mit eisigen Polarwinden, starkem Schneefall und Sichtweiten nahe null.\n"
            "• Erdbeben & Vulkanismus: Entlang von Plattengrenzen (z. B. San-Andreas-Verwerfung in Kalifornien, Anden als Faltengebirge) und über Hotspots (Hawaii).\n"
            "• Verwundbarkeit: Ärmere Länder (z. B. Haiti in der Karibik) sind bei gleich starkem Sturm oder Beben deutlich verwundbarer als die USA (schlechtere Bauweise, fehlende Frühwarnung und Katastrophenhilfe).",
            "Hurrikan Katrina (2005, New Orleans) überflutete weite Stadtteile; 2010 traf ein schweres Beben das kaum geschützte Haiti besonders verheerend.",
            "globus",
            11,
            2,
            tabellen=[
                {
                    "titel": "Hurrikan vs. Tornado vs. Blizzard im kompletten Vergleich",
                    "spalten": ["Merkmal", "Hurrikan", "Tornado", "Blizzard"],
                    "zeilen": [
                        ["Entstehungsort", "Tropisches Meer (> 26,5 °C), Atlantik/Karibik", "Land (Tornado Alley / Innere Ebenen)", "Kontinentales Nordamerika (Winter)"],
                        ["Ursache", "Verdunstung + Kondensationswärme + Corioliskraft", "Kalte Polarluft trifft feuchtwarme Golfluft + Windscherung", "Polarer Kaltlufteinbruch + Tiefdruck + starker Schneefall"],
                        ["Ausdehnung & Dauer", "Hunderte Kilometer · Tage bis Wochen", "50 m – 1 km · meist Minuten", "Sehr großräumig · Stunden bis Tage"],
                        ["Hauptgefahren", "Sturmflut, Starkregen, Überschwemmung, Orkan", "Extreme Sog-/Windkräfte (> 300 km/h)", "Kälte, Schneeverwehungen, Stromausfälle"],
                    ],
                }
            ],
        ),
    ],
}


TABELLEN_KOMPLETT = {
    # Geographie 8 (alle Lernbereiche!)
    "eo-amerika": [
        {
            "titel": "Doppelkontinent Amerika: Großlandschaften, Flüsse & Plattentektonik",
            "spalten": ["Teilkontinent", "Wichtige Gebirge & Großlandschaften", "Gewässer & Naturrisiken"],
            "zeilen": [
                ["Nordamerika", "Rocky Mountains, Appalachen, Innere Ebenen (Great Plains)", "Mississippi-Missouri, St.-Lorenz-Strom, Große Seen · San-Andreas-Verwerfung, Hawaii-Vulkanismus"],
                ["Mittel- & Südamerika", "Anden (Faltengebirge), Amazonasbecken, Brasilianisches Bergland", "Amazonas, Paraná, Panama-Kanal · Erdbeben/Vulkane am Pazifischen Feuerring"],
            ],
        }
    ],
    "eo-staedte": [
        {
            "titel": "Amerika: Besiedlung, Sprachen & Stadtentwicklung (Denver, São Paulo, Kanada)",
            "spalten": ["Bereich", "Nordamerika (USA / Kanada)", "Mittel- & Südamerika (z. B. Brasilien)"],
            "zeilen": [
                ["Besiedlung & Sprachen", "Urbevölkerung + europ. Einwanderer → Englisch, Französisch (Québec)", "Urbevölkerung + europ. Kolonisation → Spanisch, Portugiesisch"],
                ["Stadtstrukturen & Wachstum", "Schachbrettgrundriss, CBD (Wolkenkratzer), starke Suburbanisierung (z. B. Denver)", "Kolonialer Kern, rasante Verstädterung (z. B. São Paulo), Favelas neben Gated Communities"],
            ],
        }
    ],
    "eo-wirtschaft": [
        {
            "titel": "Landwirtschaft, Plantagen & Rohstoffe in Amerika",
            "spalten": ["Wirtschaftsform", "Region & Produkte", "Chancen & ökologische Folgen"],
            "zeilen": [
                ["Agrobusiness (Great Plains)", "Innere Ebenen USA/Kanada: Mais, Weizen, Rinderzucht", "Hohe Erträge durch Mechanisierung; Gefahr von Bodenerosion & Grundwasserrückgang"],
                ["Plantagen & Rohstoffe", "Mittel-/Südamerika: Kakao, Bananen, Soja · Kupfer, Silber, Erdöl, Holz", "Regenwaldabholzung in Amazonien; Fair Trade & FSC als nachhaltige Alternative"],
            ],
        }
    ],
    "eo-global": [
        {
            "titel": "Globale Produktketten, Entwicklungsindikatoren & Nachhaltigkeit",
            "spalten": ["Begriff / Indikator", "Bedeutung", "Beispiel / Maßnahme"],
            "zeilen": [
                ["Produktkette (z. B. Jeans/Handy)", "Rohstoffgewinnung → Verarbeitung/Nähen → Transport → Handel → Entsorgung", "Seltene Erden (Kongo) → Montage (China) → Verkauf (EU)"],
                ["HDI (Human Development Index)", "Misst Lebenserwartung, Bildung und Pro-Kopf-Einkommen (0 bis 1)", "Aussagekräftiger als reines BIP; zeigt Bildung als Entwicklungsschlüssel"],
                ["Ökologischer Fußabdruck", "Fläche an Erde/Wasser, die ein Lebensstil für Ressourcen & CO₂ braucht", "Länger nutzen, reparieren, regional/saisonal kaufen"],
                ["Nachhaltigkeits-Siegel", "Fair Trade (faire Preise/Löhne) · FSC (Holz) · MSC (Fischfang)", "Siegelkriterien kritisch prüfen (Kontrolle, Mindeststandards)"],
            ],
        }
    ],
    "eo-asien": [
        {
            "titel": "China & Indien: Länderkennzahlen, Standortfaktoren & Lebensbedingungen",
            "spalten": ["Kriterium", "China", "Indien"],
            "zeilen": [
                ["Großlandschaften & Städte", "Himalaya, Tibet, Lössplateau, Jangtsekiang · Peking, Shanghai, Shenzhen", "Himalaya, Dekkan-Hochland, Ganges · Neu-Delhi, Mumbai, Bengaluru"],
                ["Wirtschaft & Standortfaktoren", "Sonderwirtschaftszonen an der Küste, Joint Ventures, Elektronik/Industrie", "IT- & Softwarezentrum (Bengaluru), englische Sprache, niedrige Löhne"],
                ["Bevölkerung & Probleme", "Folgen früherer Ein-Kind-Politik (Überalterung), Luft-/Wasserverschmutzung", "Sehr junge, wachsende Bevölkerung; Stadt-Land-Gegensätze, Kinderarbeit/UN-Kinderrechte"],
            ],
        }
    ],
    "eo-russland": [
        {
            "titel": "Russland & GUS: Ökologische Eingriffe (Aralsee) & Verflechtung",
            "spalten": ["Aspekt", "Fakten", "Folgen"],
            "zeilen": [
                ["Aralsee (Zentralasien/GUS)", "Zuflüsse (Amudarja/Syrdarja) für Baumwollbewässerung umgeleitet", "See um > 80 % geschrumpft, Versalzung, Fischerei zerstört"],
                ["Wirtschaftliche Verflechtung", "Rohstoffexport (Gas, Öl, Metalle) nach Europa/EU und zunehmend China", "Hohe Abhängigkeit von Rohstoffpreisen und Politik"],
            ],
        }
    ],

    # Chemie 8 I
    "ch-atom": [
        {
            "titel": "Atommodelle (Dalton, Rutherford, Energiestufen, Kugelwolken) & Isotope",
            "spalten": ["Modell / Begriff", "Kernaussage / Aufbau", "Was erklärt es?"],
            "zeilen": [
                ["Rutherford (Kern-Hülle)", "Streuversuch an Goldfolie → winziger + Kern (p⁺, n⁰), fast leere − Hülle (e⁻)", "Erklärt, warum fast alle Alpha-Teilchen gerade durchfliegen"],
                ["Energiestufen / Kugelwolken", "e⁻ auf Energiestufen (2, 8, …); 1. Stufe 1 KW, 2. Stufe 4 KW (je max. 2 e⁻)", "Ionisierungsenergie, Flammenfärbung, PSE-Perioden & Edelgasregel"],
                ["Isotope", "Gleiche Protonenzahl (Ordnungszahl), verschiedene Neutronenzahl", "Erklärt nicht-ganzzahlige molare Massen im PSE (z. B. Cl 35,45 g/mol)"],
            ],
        }
    ],
    "ch-reaktion": [
        {
            "titel": "Synthese, Analyse, Verbrennung, Abgaskat & Explosionen",
            "spalten": ["Konzept", "Erklärung & Formelbeispiel", "Besonderheit / Anwendung"],
            "zeilen": [
                ["Synthese vs. Analyse", "Synthese: Elemente → Verbindung (2 H₂ + O₂ → 2 H₂O) · Analyse: Zerlegung (2 H₂O → 2 H₂ + O₂)", "Volumenverhältnis H₂ : O₂ bei Wasseranalyse = 2 : 1!"],
                ["Exotherm vs. Endotherm", "Exotherm: Energie wird frei (ΔE < 0) · Endotherm: Energie nötig (ΔE > 0)", "Aktivierungsenergie E_A nötig; Katalysator senkt E_A"],
                ["Vollständige vs. unvollst. Verbr.", "Genug O₂ → CO₂ + H₂O · O₂-Mangel → giftiges CO + Ruß (C)", "Abgaskatalysator + Partikelfilter senken Schadstoffe"],
                ["Explosion & Brandschutz", "Sehr große Oberfläche (z. B. Mehlstaub) + richtiges Gas-Luft-Gemisch", "Gegenmaßnahmen: Brennstoff / O₂ / Zündtemperatur entziehen"],
            ],
        }
    ],
    "ch-trennen": [
        {
            "titel": "Zusammensetzung der Luft & Linde-Verfahren",
            "spalten": ["Gas in trockener Luft", "Volumenanteil / Siedepunkt", "Trennung (Linde-Verfahren)"],
            "zeilen": [
                ["Stickstoff (N₂)", "ca. 78 % · −196 °C", "Luft stark abkühlen & verflüssigen, dann fraktionierte Destillation"],
                ["Sauerstoff (O₂)", "ca. 21 % · −183 °C", "N₂ siedet zuerst bei −196 °C und entweicht; flüssiges O₂ bleibt zurück"],
                ["Argon/Edelgase & CO₂", "ca. 0,9 % Ar · ca. 0,04 % CO₂", "CO₂ vorher abtrennen, sonst gefriert es als Trockeneis in den Rohren"],
            ],
        }
    ],

    # Biologie 8
    "bi-entwicklung": [
        {
            "titel": "Eireifezyklus (ca. 28 Tage) & Verhütungsmethoden im Überblick",
            "spalten": ["Phase / Methode", "Hormonelle Steuerung / Wirkprinzip", "Wichtiger Hinweis"],
            "zeilen": [
                ["Menstruation (Tag 1–5)", "Abstoßung der alten Gebärmutterschleimhaut", "Neuer Zyklus beginnt am 1. Blutungstag"],
                ["Follikelphase & Eisprung (~14)", "FSH/Östrogen bauen auf; LH-Peak löst Eisprung aus", "Befruchtung ~24 h nach Eisprung möglich (Spermien leben 3–5 Tage!)"],
                ["Gelbkörperphase (Tag 15–28)", "Progesteron bereitet Einnistung vor", "Ohne Befruchtung sinken Hormone → neue Blutung"],
                ["Kondom / Pille / Spirale", "Barriere / hemmt Eisprung / verhindert Einnistung", "Nur das Kondom schützt auch vor HIV & STIs!"],
            ],
        }
    ],
    "bi-evolution": [
        {
            "titel": "Evolution: Mechanismen, Belege & Menschwerdung",
            "spalten": ["Begriff / Beleg", "Erklärung", "Beispiel"],
            "zeilen": [
                ["Darwin: Mutation & Selektion", "Zufällige Mutation → Vielfalt → Umwelt wählt besser Angepasste (höherer Fortpflanzungserfolg)", "Birkenspanner auf dunklen vs. hellen Baumstämmen"],
                ["Mosaikformen & Fossilien", "Zeigen Merkmale zweier Tierklassen zugleich (Übergangsform)", "Archaeopteryx (Reptil: Zähne/Schwanzwirbel + Vogel: Federn)"],
                ["Homologie vs. Analogie", "Homolog: gleicher Grundbauplan (gemeinsamer Vorfahre) · Analog: gleiche Funktion, versch. Bauplan", "Homolog: Menschenarm / Walflosse · Analog: Maulwurf- vs. Maulwurfsgrillen-Grabbein"],
                ["Rudimentäre Organe & Mensch", "Zurückgebildete Merkmale ohne alte Hauptfunktion · Mensch & Menschenaffen verwandt", "Steißbein, Blinddarmfortsatz · Aufrechter Gang, Gehirnwachstum, Werkzeug, Sprache"],
            ],
        }
    ],
    "bi-mikro": [
        {
            "titel": "Mikroorganismen in Ökosystem & Biotechnologie + Virenvermehrung",
            "spalten": ["Thema", "Ablauf / Rolle", "Beispiel"],
            "zeilen": [
                ["Destruenten (Stoffkreislauf)", "Bakterien & Pilze zersetzen totes organisches Material heterotroph zu Mineralstoffen", "Kompost, Waldboden (Schließen des Kreislaufs für Pflanzen)"],
                ["Biotechnologie", "Gezielte Nutzung von Enzymen/Stoffwechsel von Hefen & Bakterien", "Hefegärung (Brot/Alkohol), Milchsäurebakterien (Joghurt/Sauerkraut), Penicillin"],
                ["Virenzyklus (lytisch)", "1. Andocken (Schlüssel-Schloss) → 2. Erbgut einschleusen → 3. Wirtszelle baut Viren → 4. Zelle platzt", "Erklärt Wirtsspezifität (warum manche Viren nur bestimmte Zellen befallen)"],
            ],
        }
    ],

    # Mathematik 8 I
    "ma-vierecke": [
        {
            "titel": "Haus der Vierecke: Symmetrie, Seiten & Winkel im Vergleich",
            "spalten": ["Viereck", "Seiten & Parallelität", "Symmetrie & Winkel"],
            "zeilen": [
                ["Quadrat", "4 gleich lange Seiten, Gegenseiten parallel", "4 Symmetrieachsen, punktsymmetrisch, vier 90°-Winkel"],
                ["Rechteck", "Gegenseiten gleich lang & parallel", "2 Mittelachsen, punktsymmetrisch, vier 90°-Winkel"],
                ["Raute (Rhombus)", "4 gleich lange Seiten, Gegenseiten parallel", "2 Diagonalen als Achsen, punktsymmetrisch, Diagonalen ⊥"],
                ["Parallelogramm", "Gegenseiten gleich lang & parallel", "Punktsymmetrisch, Gegenwinkel gleich groß"],
                ["Drachenviereck / Trapez", "Drachen: je 2 Nachbarseiten gleich · Trapez: ein Paar Seiten ∥", "Drachen: 1 Diagonale als Achse · Gleichsch. Trapez: 1 Mittelachse"],
            ],
        }
    ],
    "ma-zufall": [
        {
            "titel": "Daten & Zufall: Grundbegriffe, Baumdiagramm & Vierfeldertafel",
            "spalten": ["Begriff / Darstellung", "Definition / Regel", "Beispiel"],
            "zeilen": [
                ["Ergebnis vs. Ereignis", "Ergebnis ω = einzelner Ausgang · Ereignis E = Menge günstiger Ergebnisse", "Würfel: Ergebnis {4}; Ereignis „gerade“ = {2, 4, 6}"],
                ["Absolute & relative Häufigkeit", "h_n(E) = Trefferzahl / Gesamtzahl n (Wert zwischen 0 und 1 bzw. 0 %–100 %)", "12 Treffer bei 50 Würfen → 12/50 = 0,24 = 24 %"],
                ["Baumdiagramm & Vierfeldertafel", "Mehrstufige Zufallsexperimente bzw. zwei Merkmale übersichtlich kreuzen", "Zeilen- und Spaltensummen ergeben jeweils Gesamtzahl bzw. 100 %"],
            ],
        }
    ],

    # Physik 8 I
    "ph-astronomie": [
        {
            "titel": "Weltbilder & Aufbau unseres Sonnensystems (Wahlbereich 4.1)",
            "spalten": ["Thema", "Merkmale", "Vertreter / Fakten"],
            "zeilen": [
                ["Geozentrisch vs. Heliozentrisch", "Geozentrisch: Erde im Mittelpunkt · Heliozentrisch: Sonne im Mittelpunkt", "Ptolemäus vs. Kopernikus, Galilei, Kepler (Ellipsenbahnen)"],
                ["Sonnensystem", "4 innere Gesteinsplaneten + 4 äußere Gas-/Eisriesen + Monde/Kometen", "Merkur, Venus, Erde, Mars | Jupiter, Saturn, Uranus, Neptun"],
                ["Milchstraße & Weltall", "Spiralgalaxie mit > 100 Mrd. Sternen", "Sterne entstehen aus Gaswolken (Kernfusion H → He)"],
            ],
        }
    ],
    "ph-akustik": [
        {
            "titel": "Akustik: Schallausbreitung, Frequenz, Amplitude & Schutz (Wahlbereich 4.2)",
            "spalten": ["Größe / Begriff", "Bedeutung & Werte", "Alltag & Phänomen"],
            "zeilen": [
                ["Frequenz f & Tonhöhe", "Schwingungen pro Sekunde in Hertz (Hz) · Je höher f, desto höher der Ton", "Hörbereich Mensch: ~20 Hz bis 20 000 Hz (> 20 kHz = Ultraschall)"],
                ["Amplitude & Lautstärke", "Schwingungsweite bestimmt Schalldruckpegel in Dezibel (dB)", "Ab ~85 dB dauerhaft Gehörschäden (Gehörschutz, Ruhezeiten!)"],
                ["Schallgeschwindigkeit", "Braucht Medium (im Vakuum KEIN Schall!): Luft ~343 m/s · Wasser ~1500 m/s · Stahl ~5000 m/s", "Blitz & Donner (3 s Abstand ≈ 1 km); Sonar / Fledermaus-Echo"],
                ["Doppler-Effekt", "Bewegte Schallquelle staucht Wellen vorn (höher) und dehnt hinten (tiefer)", "Vorbeifahrendes Martinshorn: erst höher, dann tiefer"],
            ],
        }
    ],

    # Geschichte 8
    "ge-methoden": [
        {
            "titel": "Methoden Geschichte 8: Quellenkritik, Karikaturen & Denkmäler",
            "spalten": ["Quellenart", "Analyseschritte", "Beispiel aus Klasse 8"],
            "zeilen": [
                ["Textquelle", "1. W-Fragen (Urheber, Auftraggeber, Adressat, Zeit) · 2. Inhalt/Absicht · 3. Historischer Kontext & Bewertung", "Menschenrechtserklärung 1789, Bismarck-Reden"],
                ["Karikatur / Historiengemälde", "1. Beschreiben (Figuren, Symbole, Übertreibung) · 2. Deuten (Kritik/Inszenierung) · 3. Urteilen", "Proklamation des Kaiserreichs 1871 (Anton von Werner: bewusste Inszenierung!)"],
                ["Historische Denkmäler", "Entstehungszeit & Absicht vs. heutige Sichtweise unterscheiden", "Walhalla bei Regensburg, Völkerschlachtdenkmal Leipzig"],
            ],
        }
    ],
    "ge-kriege": [
        {
            "titel": "Längsschnitte Geschichte 8: Freiheit & Kriege",
            "spalten": ["Längsschnitt", "Kernfragen & Einsichten", "Historische Beispiele"],
            "zeilen": [
                ["Protest, Aufstand & Revolution", "Motivationen für Widerstand gegen rechtliche/soziale Ungleichheit", "1776 USA · 1789 Frankreich · Vormärz & 1848/49"],
                ["Kriege & ihre Folgen", "Unterschied zwischen wahren Auslösern und öffentlicher Rechtfertigung; irreparable Folgen für Zivilisten & Umwelt", "Kreuzzüge, Dreißigjähriger Krieg → Einsatz für friedliche Konfliktlösung"],
            ],
        }
    ],

    # Deutsch 8
    "de-schreiben": [
        {
            "titel": "Schreibformen Deutsch 8: Protokoll, Inhaltsangabe, Stellungnahme & Kurzbewerbung",
            "spalten": ["Textsorte", "Pflichtaufbau & Sprache", "Typische Fehler vermeiden"],
            "zeilen": [
                ["Protokoll (Verlaufs-/Ergebnis-)", "Kopf (Datum, Ort, Teilnehmer, Leitung, Protokollant) · Tagesordnungspunkte · sachlich", "Keine eigene Meinung, Ergebnisse klar trennen"],
                ["Inhaltsangabe", "Basissatz (Autor, Titel, Textsorte, Thema, Jahr) · Hauptteil im Präsens · indirekte Rede", "Keine wörtliche Rede, keine Spannung aufbauen"],
                ["Stellungnahme / Leserbrief", "Anlass/These → geordnete Argumente (Behauptung + Begründung + Beispiel/Beleg) → Fazit/Appell", "Gegenargumente fair einbeziehen (Sanduhr-/Steigerungsprinzip)"],
                ["Kurzbewerbung (Praktikum)", "DIN-Briefkopf · Bezug/Motivation · eigene Stärken/Erfahrungen · höflicher Schluss + Lebenslauf", "Keine Rechtschreibfehler, konkreten Betrieb ansprechen"],
            ],
        }
    ],
    "de-sprechen": [
        {
            "titel": "Kommunikation, Debatte & Medienkritik (Deutsch 8)",
            "spalten": ["Bereich", "Kernregeln", "Beispiel / Fachbegriff"],
            "zeilen": [
                ["Gestörte Kommunikation", "Störquellen: Lärm, Sprachbarrieren, fehlende Wertschätzung, Sender-Empfänger-Missverständnis", "Lösung: aktiv zuhören, Ich-Botschaften, Paraphrasieren"],
                ["Rezeptionssteuerung Medien", "Schlagzeilen, Layout, Bildauswahl, Ressorts steuern Aufmerksamkeit und Meinung", "Urheberrecht achten; Fakt vs. Meinung in Print & Online trennen"],
                ["Fremdwörter & Varietäten", "Franz. Fremdwörter (Engagement, Niveau), Anglizismen, Fach-/Umgangssprache, Soziolekt", "Adressaten- und situationsangemessen einsetzen"],
            ],
        }
    ],
    "de-ueberarbeiten": [
        {
            "titel": "Rechtschreibung & Zeichensetzung: Ausnahmeregeln Klasse 8",
            "spalten": ["Regelbereich", "Rechtschreib-/Kommaregel", "Beispiel"],
            "zeilen": [
                ["Superlative mit „am“", "Wird nach „am“ im Superlativ kleingeschrieben", "am besten, am schnellsten (Ausnahme: Am Besten fehlt es oft → Substantiv!)"],
                ["Adjektive bei Eigennamen", "Adjektive als fester Titel-/Namensbestandteil werden großgeschrieben", "Karl der Große, der Zweite Weltkrieg, Nürnberger Straße"],
                ["Apposition & Infinitivgruppen", "Nachgestellte Erläuterungen (Apposition) & Infinitivgruppen mit um/ohne/statt/als/außer durch Komma trennen", "München, die Hauptstadt Bayerns, liegt an der Isar."],
            ],
        }
    ],

    # Informationstechnologie (IT 8)
    "it-text": [
        {
            "titel": "Textverarbeitung I & DIN-5008-Briefgestaltung (IT 8 WPFG I)",
            "spalten": ["Werkzeug / Regel", "Zweck & Anwendung", "Praxis-Tipp"],
            "zeilen": [
                ["Formatvorlagen", "Einheitliche Überschriften/Absätze & automatisches Inhaltsverzeichnis", "Nie alles manuell fett + größer machen — Vorlagen nutzen!"],
                ["Tabulatoren & Einzüge", "Exaktes Ausrichten von Spalten und Beträgen", "Nie mit Leerzeichen einrücken!"],
                ["DIN 5008 Geschäftsbrief", "Normierte Positionen für Absender, Empfängerfeld, Datum, Betreff, Anrede & Gruß", "Bezugszeichenzeile und Seitenränder (links 2,5 cm) beachten"],
            ],
        }
    ],

    # Ethik & Religion
    "eth-glueck": [
        {
            "titel": "Glück, Bedürfnispyramide (Maslow) & Jugendschutz (Ethik 8)",
            "spalten": ["Konzept / Denker", "Kernaussage", "Alltagsbezug"],
            "zeilen": [
                ["Maslowsche Bedürfnispyramide", "Stufen: 1. Physiologisch → 2. Sicherheit → 3. Sozial → 4. Wertschätzung → 5. Selbstverwirklichung", "Untere Stufen sichern zuerst Überleben; Sinn entsteht oben"],
                ["Flow (Csikszentmihalyi)", "Völliges Aufgehen in einer Tätigkeit bei optimaler Herausforderung (weder Langeweile noch Überforderung)", "Sport, Musik, Programmieren, kreatives Gestalten"],
                ["Jugendschutz & Strafmündigkeit", "Rechte/Pflichten steigen mit Alter · Strafmündigkeit in Deutschland ab 14 Jahren (§ 19 StGB)", "Jugendschutzgesetz regelt Ausgehzeiten, Medien (FSK/USK), Alkohol/Tabak"],
            ],
        }
    ],
    "re-luther": [
        {
            "titel": "Reformation (Martin Luther), Ökumene & Diakonie (Ev. Rel. 8)",
            "spalten": ["Thema", "Kernaussagen", "Begriffe & Beispiele"],
            "zeilen": [
                ["4× „sola“ der Reformation", "solus Christus · sola scriptura (Bibel) · sola gratia (Gnade) · sola fide (Glaube)", "Kritik an Ablasshandel; Priestertum aller Getauften; Bibelübersetzung"],
                ["Ökumene („Einheit in Vielfalt“)", "Zusammenarbeit der Konfessionen (ev.-luth., kath., orthodox, Freikirchen)", "Taizé, YMCA/CVJM, lokale ökumenische Gottesdienste"],
                ["Diakonie (Nächstenliebe)", "Doppelgebot der Liebe (Lk 10,27) & Barmherziger Samariter praktisch gelebt", "Wichern, Wilhelm Löhe, Florence Nightingale, Pflege/Beratung heute"],
            ],
        }
    ],
    "rk-sakramente": [
        {
            "titel": "Die 7 Sakramente, Gottesbilder & Propheten (Kath. Rel. 8)",
            "spalten": ["Bereich", "Inhalte", "Bedeutung"],
            "zeilen": [
                ["Zeichen · Symbol · Sakrament", "Sakramente sind wirksame Heilszeichen der Begegnung mit Gott (Jesus = Ursakrament)", "7 Sakramente: Taufe, Firmung, Eucharistie, Buße, Krankensalbung, Ehe, Weihe"],
                ["Gottesbilder & Bilderverbot", "Jede Rede von Gott ist nur analog; Bilderverbot in Judentum & Islam schützt vor Festlegung", "Biblische Bilder: Hirte, Vater/Mutter, Fels, Quelle des Lebens"],
                ["Propheten & Gerechtigkeit", "Struktur: Botenformel → Klagewort → Droh-/Heilswort (Amos, Jesaja, Jeremia)", "Moderne Zeugen: Oscar Romero, Martin Luther King, Malala Yousafzai"],
            ],
        }
    ],
}


KARTEN_KOMPLETT = [
    # Geographie 8 — Stürme, Erdbeben, Produktketten, China/Indien, Aralsee
    K("k8_ge01", "warum", "geo-stuerme", "Wie entsteht ein Hurrikan, und warum schwächt er sich über dem Festland ab?", "Er entsteht über mindestens 26,5 °C warmem tropischem Meerwasser durch aufsteigende feuchte Luft, Kondensationswärme und Corioliskraft; über Land fehlt der Nachschub an warmem Wasser.", "Im ruhigen Zentrum liegt das „Auge“, umgeben von der gefährlichen Eyewall.", "Hurrikans"),
    K("k8_ge02", "definition", "geo-stuerme", "Warum entstehen in den Inneren Ebenen der USA („Tornado Alley“) besonders häufig Tornados?", "Weil die Rocky Mountains Nord-Süd verlaufen: Kalte trockene Polarluft aus Norden prallt dort ungehindert auf feuchtwarme Luft vom Golf von Mexiko, was mit Höhenwinden zu extremen Wirbeln führt.", "Tornados sind kleinräumiger als Hurrikans, erreichen aber über 300 km/h.", "Tornados"),
    K("k8_ge03", "definition", "geo-stuerme", "Was ist ein Blizzard, und worin liegt der Unterschied zu einem Hurrikan?", "Ein Blizzard ist ein großräumiger nordamerikanischer Winter-/Schneesturm mit eisiger Polarluft und starkem Schneefall (Sicht nahe null) — im Gegensatz zum warmen tropischen Hurrikan.", "Blizzards verursachen oft tagelange Stromausfälle und Verkehrschaos.", "Blizzards"),
    K("k8_ge04", "warum", "geo-stuerme", "Warum ist eine ärmere Region (z. B. Haiti) bei einem Hurrikan oder Erdbeben stärker verwundbar als die USA?", "Wegen schlechterer Bauqualität, fehlender Frühwarnsysteme, unzureichender Schutzräume und schwächerer Katastrophenhilfe.", "Verwundbarkeit hängt nicht nur von der Naturgewalt, sondern auch vom Entwicklungsstand ab.", "Verwundbarkeit"),
    K("k8_ge05", "definition", "eo-global", "Welche fünf Stationen durchläuft die globale Produktkette einer Jeans oder eines Smartphones?", "Rohstoffgewinnung → Verarbeitung/Produktion → Transport → Vertrieb/Verkauf → Nutzung & Entsorgung/Recycling.", "Dabei entstehen oft ökologische Schäden und ungleiche Löhne entlang der Lieferkette.", "Produktkette"),
    K("k8_ge06", "definition", "eo-global", "Was messen der HDI (Human Development Index) und der Ökologische Fußabdruck?", "Der HDI bewertet den Entwicklungsstand eines Landes anhand von Lebenserwartung, Bildung und Einkommen; der Ökologische Fußabdruck misst den Ressourcen- und Flächenverbrauch eines Lebensstils.", "Siegel wie Fair Trade, FSC (Holz) und MSC (Fisch) unterstützen Nachhaltigkeit.", "Nachhaltigkeit"),
    K("k8_ge07", "warum", "eo-russland", "Welche Ursache hat das Schrumpfen des Aralsees in der GUS?", "Die Zuflüsse (Amudarja und Syrdarja) wurden massiv für die künstliche Bewässerung großer Baumwollfelder umgeleitet, sodass der See zu über 80 % austrocknete und versalzte.", "Klassisches Beispiel für folgenschwere Eingriffe des Menschen in den Naturraum.", "Aralsee"),

    # Chemie 8 I — Linde, Atommodelle, Isotope, Wasseranalyse, Explosion
    K("k8_ch01", "definition", "ch-trennen", "Aus welchen Hauptbestandteilen besteht trockene Luft, und wie trennt man sie im Linde-Verfahren?", "Rund 78 % Stickstoff, 21 % Sauerstoff, ~0,9 % Argon/Edelgase und ~0,04 % CO₂; durch Verflüssigung der Luft und anschließende Destillation bei −196 °C (N₂) bzw. −183 °C (O₂).", "Vor der Abkühlung müssen Wasserdampf und CO₂ entfernt werden.", "Linde-Verfahren"),
    K("k8_ch02", "merksatz", "ch-atom", "Welche Schlussfolgerung zog Rutherford aus seinem Goldfolien-Streuversuch?", "Da fast alle Alpha-Teilchen die Folie ungehindert durchquerten und nur wenige stark abgelenkt wurden, besitzt das Atom einen winzigen, massereichen, positiv geladenen Kern und eine fast leere Elektronenhülle.", "Kern-Hülle-Modell statt massiver Kugel nach Dalton.", "Rutherford"),
    K("k8_ch03", "definition", "ch-atom", "Was sind Isotope, und was erklären sie im Periodensystem?", "Atome desselben Elements mit gleicher Protonenzahl (Ordnungszahl), aber unterschiedlicher Neutronenzahl; sie erklären nicht-ganzzahlige molare Massen im PSE (z. B. Chlor 35,45 g/mol).", "Z. B. ¹²C und ¹⁴C haben beide 6 Protonen.", "Isotope"),
    K("k8_ch04", "rechnen", "ch-reaktion", "Welches Volumenverhältnis von Wasserstoff zu Sauerstoff entsteht bei der Analyse von Wasser (2 H₂O → 2 H₂ + O₂)?", "2 : 1 (doppelt so viel Wasserstoffvolumen wie Sauerstoffvolumen).", "Nachweis: Knallgasprobe für H₂, Glimmspanprobe für O₂.", "Wasseranalyse"),
    K("k8_ch05", "warum", "ch-reaktion", "Warum sind eine große Oberfläche (z. B. Mehlstaub) und ein Zündfunke im richtigen Mischungsverhältnis explosionsgefährlich?", "Durch die extrem große Oberfläche können sehr viele Teilchen gleichzeitig schlagartig mit Sauerstoff reagieren — es entsteht schlagartig große Hitze und Gasdruck.", "Vorbeugung: Staub absaugen, Zündquellen vermeiden, lüften.", "Explosion"),

    # Biologie 8 — Eireifezyklus, Verhütung, Evolution
    K("k8_bi01", "merksatz", "bi-entwicklung", "Welches Verhütungsmittel schützt als einziges Alltagsmittel sowohl vor Schwangerschaft als auch vor HIV/STIs, und wann findet im 28-Tage-Zyklus meist der Eisprung statt?", "Das Kondom (Barrieremethode); der Eisprung findet etwa um den 14. Zyklustag statt (gesteuert durch LH/FSH).", "Die Pille verhindert durch Hormone den Eisprung, schützt aber nicht vor Infektionen.", "Eireifezyklus & Verhütung"),
    K("k8_bi02", "definition", "bi-evolution", "Erkläre den Unterschied zwischen Homologie und Analogie an je einem Beispiel.", "Homologe Organe haben denselben Grundbauplan durch gemeinsame Abstammung (z. B. Menschenarm und Walflosse); analoge Organe haben ähnliche Funktion bei verschiedenem Grundbauplan (z. B. Grabbein Maulwurf vs. Maulwurfsgrille).", "Mosaikformen wie der Archaeopteryx belegen Übergänge zwischen Tierklassen.", "Evolution"),
    K("k8_bi03", "definition", "bi-evolution", "Wie erklärt Darwins Evolutionstheorie die Entwicklung neuer Arten?", "Durch zufällige Mutationen und Rekombination entstehen vielfältige Nachkommen; durch Selektion setzen sich Individuen mit Vorteilen in ihrer Umwelt häufiger durch und geben ihre Merkmale weiter.", "Keine zielgerichtete Anpassung aus „Wollen“, sondern ungerichtete Variation + Selektion.", "Darwin"),

    # Physik 8 I — Akustik, Astronomie
    K("k8_ph01", "definition", "ph-akustik", "Welche Größe bestimmt bei Schall die Tonhöhe und welche die Lautstärke?", "Die Frequenz f (in Hertz, Hz) bestimmt die Tonhöhe; die Amplitude (Schwingungsweite, gemessen als Pegel in dB) bestimmt die Lautstärke.", "Menschlicher Hörbereich ca. 20 Hz bis 20 000 Hz; im Vakuum breitet sich kein Schall aus.", "Akustik"),
    K("k8_ph02", "definition", "ph-astronomie", "Worin unterscheiden sich geozentrisches und heliozentrisches Weltbild?", "Im geozentrischen Weltbild (Ptolemäus) steht die Erde im Zentrum; im heliozentrischen Weltbild (Kopernikus, Galilei, Kepler) kreisen die Planeten um die Sonne.", "Unser Sonnensystem hat 4 innere Gesteins- und 4 äußere Gas-/Eisriesen.", "Astronomie"),

    # Deutsch 8 — Protokoll, Ausnahmeregeln
    K("k8_de01", "definition", "de-schreiben", "Welche Pflichtangaben gehören in den Kopf eines Protokolls, und wie unterscheidet man Verlaufs- und Ergebnisprotokoll?", "Kopf: Art des Protokolls, Datum, Ort, Beginn/Ende, Teilnehmer, Leitung, Protokollant. Ein Verlaufsprotokoll hält Diskussionsschritte chronologisch fest; ein Ergebnisprotokoll nur die Beschlüsse.", "Immer sachlich und ohne eigene Wertung formulieren.", "Protokoll"),
    K("k8_de02", "anwendung", "de-ueberarbeiten", "Wie schreibt man in „am besten“ und „Karl der Große“ die Adjektive, und warum?", "„am besten“ kleingeschrieben (Superlativ mit „am“); „Karl der Große“ großgeschrieben (Adjektiv als fester Bestandteil eines Eigennamens/Titels).", "Weitere Ausnahmen: Straßen-/Ortsnamen mit -er („Nürnberger Straße“) schreibt man groß.", "Rechtschreibung"),

    # Informationstechnologie & Ethik/Religion
    K("k8_it01", "merksatz", "it-text", "Warum setzt man in der Textverarbeitung Formatvorlagen und Tabulatoren statt vieler Leerzeichen ein?", "Formatvorlagen garantieren einheitliches Aussehen und automatische Inhaltsverzeichnisse; Tabulatoren richten Spalten exakt aus, während Leerzeichen bei Schriftänderungen verrutschen.", "Für Geschäftsbriefe gilt zudem die Norm DIN 5008.", "Textverarbeitung"),
    K("k8_et01", "definition", "re-luther", "Wofür stehen die vier reformatorischen Prinzipien („solus Christus, sola scriptura, sola gratia, sola fide“) nach Martin Luther?", "Allein durch Christus, allein durch die Heilige Schrift (Bibel), allein aus Gottes Gnade und allein durch den Glauben wird der Mensch vor Gott gerecht — nicht durch gekaufte Ablassbriefe.", "Dazu gehört das Priestertum aller Getauften.", "Reformation"),
    K("k8_et02", "definition", "rk-sakramente", "Nenne die sieben Sakramente der katholischen Kirche.", "Taufe, Firmung, Eucharistie, Buße (Beichte), Krankensalbung, Ehe und Weihe.", "Sakramente sind sichtbare Heilszeichen der Begegnung von Gott und Mensch.", "Sakramente"),
    K("k8_et03", "definition", "eth-glueck", "Was beschreibt Mihaly Csikszentmihalyi mit dem Glückskonzept „Flow“, und ab welchem Alter ist man in Deutschland strafmündig?", "„Flow“ ist das völlige, glückliche Aufgehen in einer genau passend herausfordernden Tätigkeit; die Strafmündigkeit beginnt in Deutschland mit 14 Jahren (§ 19 StGB).", "Ethik verknüpft Glücksvorstellungen, Werte und Verantwortung im Jugendalter.", "Glück & Recht"),
]
