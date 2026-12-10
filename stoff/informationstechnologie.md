# Informationstechnologie — Klasse 8 (Stoff-Modul)

**Thema:** Klasse 8 (WPFG I): Algorithmen, Tabellen, Datenbanken, CAD & Datennetze

**Hinweis:** Der Lehrplan ist modular und nicht nach Jahrgangsstufen sortiert – die Schule waehlt die Module aus.

> **So benutzen:** Lerntext EINMAL kurz lesen, dann die Fragen ohne Blick beantworten.
> Fehler sofort erklären und an Tag 1 / 3 / 7 / 14 wiederholen. Nicht mehrmals durchlesen.

## Quellen

- https://www.lehrplanplus.bayern.de/fachlehrplan/realschule/8/it

**Rechtliches:** Es wurden keine Aufgaben aus Schulbüchern kopiert. Alle Fragen sind neu formuliert; Grundlage sind öffentlich zugängliche Lehrpläne und Materialien.
**Wichtig:** Es zählt, was die Lehrkraft tatsächlich im Unterricht / OneNote behandelt hat.

---

## Programmierung & Algorithmen

**Lernziel:** Ich kenne Sequenz, Auswahl, Wiederholung, Variablen und Operatoren.

**Dauer:** ca. 12 Min · **Niveau:** 2/3 · **Grafik:** `computer`

### Kurz erklärt

Ein Algorithmus ist eine eindeutige Handlungsvorschrift zur Loesung eines Problems. Grundbausteine: Anweisung/Sequenz, einseitige und zweiseitige Auswahl (if/else), Wiederholung mit fester Anzahl oder mit Anfangsbedingung (while).

Variablen haben einen Bezeichner und einen Wert; Operatoren sind Rechen- und Vergleichsoperatoren.

Eingabeereignisse (Benutzereingabe, Sensorwert) und Ausgabeereignisse (Bild, Ton) steuern den Ablauf.

#### Algorithmen: Kontrollstrukturen, Datentypen & Logik (IT 8)

| Konstrukt | Bedeutung | Beispiel / Code-Muster |
|---|---|---|
| Sequenz | Anweisungen werden exakt nacheinander ausgeführt | Eingabe → Berechnung → Ausgabe (EVA) |
| Verzweigung (if / else) | Entscheidung anhand einer Bedingung (wahr/falsch) | wenn punkt >= 50 dann „bestanden“ sonst „üben“ |
| Zählschleife (for) | Wiederholt eine bekannte Anzahl an Durchläufen | für i von 1 bis 10 wiederhole … |
| Bedingte Schleife (while) | Läuft, solange Bedingung wahr ist (kopfgesteuert) | solange rest > 0 wiederhole … |
| Logische Operatoren | AND (beides wahr) · OR (mind. eins wahr) · NOT (kehrt um) | alter >= 14 AND einwilligung == true |

**Beispiel:** Wenn Temperatur > 30, dann Luefter an, sonst aus – eine zweiseitige Auswahl.

### Abfrage-Fragen (3)

**[it01 · definition]** Nenne die algorithmischen Grundbausteine.

- **Antwort:** Anweisung/Sequenz, einseitige und zweiseitige Auswahl, Wiederholung mit fester Anzahl und mit Anfangsbedingung.
- **Erklärung:** Dazu: Eingabe- und Ausgabeereignisse, Operatoren, Variablen.

**[it02 · definition]** Was ist eine Variable?

- **Antwort:** Ein benannter Speicherplatz mit einem Wert, der im Programm verändert werden kann.
- **Erklärung:** Bezeichner + Wertzuweisung, z. B. zaehler = zaehler + 1.

**[w8_it06 · definition]** Was beschreibt das EVA-Prinzip in der Datenverarbeitung?

- **Antwort:** Eingabe → Verarbeitung → Ausgabe: Daten werden eingelesen, vom Programm verarbeitet und als Ergebnis ausgegeben.
- **Erklärung:** Gilt vom Taschenrechner bis zum Webbrowser.

---

## Textverarbeitung & Ergonomie

**Lernziel:** Ich kenne Normen, Objekte, Formatierung und gesundes Arbeiten.

**Dauer:** ca. 10 Min · **Niveau:** 1/3 · **Grafik:** `text`

### Kurz erklärt

Zehnfingersystem, Tastaturbereiche, Griffwege, typische Tastfehler und Korrekturhilfen. Ziel am Ende des Anfangsunterrichts: mindestens 80 Anschlaege/Minute.

Objekte im Dokument: Zeichen, Absatz, Abschnitt, Dokument; dazu Grafik, Tabelle, Kopf- und Fusszeile. Layout, Schreib- und Gestaltungsregeln nach aktuellen Normen.

Ergonomie: Haltung, Bildschirmhoehe, Pausen, Bewegung.

#### Textverarbeitung I & DIN-5008-Briefgestaltung (IT 8 WPFG I)

| Werkzeug / Regel | Zweck & Anwendung | Praxis-Tipp |
|---|---|---|
| Formatvorlagen | Einheitliche Überschriften/Absätze & automatisches Inhaltsverzeichnis | Nie alles manuell fett + größer machen — Vorlagen nutzen! |
| Tabulatoren & Einzüge | Exaktes Ausrichten von Spalten und Beträgen | Nie mit Leerzeichen einrücken! |
| DIN 5008 Geschäftsbrief | Normierte Positionen für Absender, Empfängerfeld, Datum, Betreff, Anrede & Gruß | Bezugszeichenzeile und Seitenränder (links 2,5 cm) beachten |

**Beispiel:** Absatzformat statt 5× Leertaste – sonst zerfaellt das Layout bei jeder Aenderung.

### Abfrage-Fragen (2)

**[it06 · methode]** Nenne vier Regeln für ergonomisches Arbeiten am Computer.

- **Antwort:** Aufrechte Haltung, Bildschirm auf Augenhöhe, Handgelenke gerade, regelmäßige Pausen und Bewegung.
- **Erklärung:** Der Lehrplan nennt außerdem gymnastische Übungen und Arbeitsplatzgestaltung.

**[k8_it01 · merksatz]** Warum setzt man in der Textverarbeitung Formatvorlagen und Tabulatoren statt vieler Leerzeichen ein?

- **Antwort:** Formatvorlagen garantieren einheitliches Aussehen und automatische Inhaltsverzeichnisse; Tabulatoren richten Spalten exakt aus, während Leerzeichen bei Schriftänderungen verrutschen.
- **Erklärung:** Für Geschäftsbriefe gilt zudem die Norm DIN 5008.

---

## Tabellenkalkulation

**Lernziel:** Ich arbeite mit Zellen, Formeln, relativen Bezuegen und Diagrammen.

**Dauer:** ca. 10 Min · **Niveau:** 2/3 · **Grafik:** `gerade`

### Kurz erklärt

Eine Tabelle besteht aus Zellen mit Bezeichnung (z. B. B4). Formeln beginnen mit '=' und verwenden relative Bezuege, die beim Kopieren automatisch angepasst werden; absolute Bezuege werden mit '$' fixiert.

Funktionen: SUMME, MITTELWERT, MIN, MAX, WENN. Aus Daten werden passende Diagramme erstellt.

Typischer Fehler: Zahlen als Text, falscher Bezug beim Kopieren.

#### Tabellenkalkulation: Zellbezüge & Kernfunktionen

| Formel / Bezug | Wirkung beim Kopieren / Berechnung | Beispiel |
|---|---|---|
| Relativer Bezug (A1) | Passt Zeile und Spalte beim Herunter-/Seitwärtsziehen an | =B2*C2 in Zeile 3 wird =B3*C3 |
| Absoluter Bezug ($A$1) | Bleibt beim Kopieren exakt fest (Spalte & Zeile fixiert) | =B2*$E$1 (z. B. fester MwSt-Satz 19 %) |
| SUMME / MITTELWERT | Addiert Bereich / berechnet Durchschnitt | =SUMME(B2:B10) · =MITTELWERT(B2:B10) |
| WENN-Funktion | =WENN(Bedingung; DannWert; SonstWert) | =WENN(C2>=50; "Bestanden"; "Noch üben") |
| ZÄHLENWENN / ANZAHL | Zählt Zellen mit Bedingung / zählt Zahlen im Bereich | =ZÄHLENWENN(D2:D20; "Lücke") |

**Beispiel:** =SUMME(B2:B10) in B11; kopiert nach C11 wird daraus =SUMME(C2:C10).

### Abfrage-Fragen (4)

**[it03 · rechnen]** Was passiert beim Kopieren von =SUMME(B2:B10) von B11 nach C11?

- **Antwort:** Die Formel wird zu =SUMME(C2:C10), weil Bezüge relativ sind.
- **Erklärung:** Mit $B$2 fixierst du einen absoluten Bezug.

**[it04 · fehler]** Warum rechnet eine Tabellenkalkulation manchmal nicht mit 'Zahlen'?

- **Antwort:** Weil sie als Text gespeichert sind (z. B. mit Apostroph, Leerzeichen oder falschem Zahlenformat).
- **Erklärung:** Zellformat prüfen und ggf. in Zahl umwandeln.

**[w8_it10 · anwendung]** Wann verwendet man in Excel/Calc einen absoluten Zellbezug wie $B$1 statt B1?

- **Antwort:** Wenn sich eine Zelle (z. B. fester Steuersatz oder Wechselkurs) beim Kopieren der Formel in andere Zeilen oder Spalten NICHT mitverschieben darf.
- **Erklärung:** Das $-Zeichen fixiert Spalte und/oder Zeile.

**[w8_it11 · anwendung]** Was berechnet die Formel =WENN(B2>=50; "OK"; "Üben")?

- **Antwort:** Sie prüft, ob der Wert in B2 mindestens 50 beträgt; falls ja, gibt sie „OK“ aus, sonst „Üben“.
- **Erklärung:** Aufbau: =WENN(Prüfung; Dann_Wert; Sonst_Wert).

---

## Datennetze, Sicherheit & Datenschutz

**Lernziel:** Ich erklaere Client/Server, Netze, Verschlüsselung und personenbezogene Daten.

**Dauer:** ca. 10 Min · **Niveau:** 2/3 · **Grafik:** `computer`

### Kurz erklärt

Digitale Geraete und Dienste werden nach Funktionsweise, Kommunikations-/Kooperationsmoeglichkeiten, Sicherheit und Nachhaltigkeit bewertet.

Personenbezogene Daten (z. B. Fotos) duerfen nicht ohne Rechtsgrundlage weitergegeben werden; Passwoerter, Zwei-Faktor-Authentifizierung und Verschluesselung schuetzen.

Quellen kritisch pruefen: Urheber, Aktualitaet, Absicht, Belege.

#### Datennetze & IT-Sicherheit (IT 8)

| Begriff | Aufgabe / Bedeutung | Schutz / Praxis |
|---|---|---|
| IP-Adresse & DNS | IP = eindeutige Netzadresse · DNS übersetzt Domain (z. B. schule.de) in IP | Ohne DNS müsste man Zahlenkolonnen tippen |
| Switch vs. Router | Switch verbindet Geräte im lokalen LAN · Router verbindet verschiedene Netze (LAN ↔ Internet) | Heimrouter enthält oft Switch + WLAN-Access-Point |
| HTTPS & Verschlüsselung | Verschlüsselt Übertragung zwischen Browser und Server (TLS) | Schützt Passwörter in öffentlichen WLANs |
| Phishing & 2FA | Gefälschte Mails/Seiten zum Datendiebstahl · 2FA = zweiter Faktor zusätzlich zum Passwort | Absender & URL prüfen, niemals Passwort weitergeben |

**Beispiel:** Ein Foto enthaelt oft Standortdaten – das ist mehr als nur ein Bild.

### Abfrage-Fragen (2)

**[it05 · definition]** Was sind personenbezogene Daten?

- **Antwort:** Alle Informationen, die sich auf eine identifizierbare Person beziehen – Name, Foto, Standort, IP-Adresse.
- **Erklärung:** Für Fotos anderer brauchst du deren Einwilligung.

**[w8_it12 · definition]** Welche Aufgabe hat DNS (Domain Name System) im Internet?

- **Antwort:** DNS übersetzt für Menschen lesbare Domainnamen (z. B. wikipedia.org) in numerische IP-Adressen.
- **Erklärung:** So finden Router den richtigen Zielserver.

---

## Präsentation, Grafik & CAD

**Lernziel:** Ich erstelle sinnvolle Praesentationen und kenne Grundlagen technischer Zeichnungen.

**Dauer:** ca. 10 Min · **Niveau:** 2/3 · **Grafik:** `bild`

### Kurz erklärt

Praesentation: klare Gliederung, wenig Text pro Folie, passende Visualisierung, Quellenangaben, adressatengerecht.

Computergrafik: Raster- vs. Vektorgrafik, Aufloesung, Dateiformate, Bildrechte.

Technisches Zeichnen (WPFG I / Werken): Ansichten, Massstaebe, Masslinien, Linienarten; einfache Werkstuecke und Funktionsmodelle.

**Beispiel:** Ein Foto wird beim Vergroessern pixelig, eine Vektorgrafik nicht.

### Abfrage-Fragen (2)

**[it07 · definition]** Unterscheide Raster- und Vektorgrafik.

- **Antwort:** Rastergrafik besteht aus Pixeln und wird beim Vergrößern unscharf; Vektorgrafik aus mathematischen Formen und bleibt scharf.
- **Erklärung:** JPEG/PNG = Raster, SVG = Vektor.

**[it08 · definition]** Was gehört in eine gute Präsentation?

- **Antwort:** Klare Gliederung, wenig Text pro Folie, passende Bilder/Grafiken, Quellenangaben, Adressatenbezug.
- **Erklärung:** Nicht vorlesen, was auf der Folie steht.

---

## Datenbanksysteme: Tabellen, Schlüssel & Abfragen

**Lernziel:** Relationale Datenbanken aus Tabellen, Datensätzen, Feldern und Primärschlüsseln aufbauen und abfragen.

**Dauer:** ca. 9 Min · **Niveau:** 2/3 · **Grafik:** `computer`

### Kurz erklärt

Eine Datenbank speichert große Datenmengen strukturiert, widerspruchsfrei und schnell durchsuchbar in Tabellen (Relationen).

Jede Zeile ist ein Datensatz (Objekt), jede Spalte ein Attribut (Feld mit festgelegtem Datentyp wie Text, Zahl, Datum).

Der Primärschlüssel identifiziert jeden Datensatz eindeutig (z. B. KundenNr oder SchülerID – niemals doppelt!).

Mit einem Fremdschlüssel verknüpft man zwei Tabellen (Beziehung, z. B. 1:n); Abfragen filtern gezielt (SELECT … FROM … WHERE …).

**Beispiel:** In einer Ausleih-Datenbank verweist der Fremdschlüssel „BuchID“ in der Ausleih-Tabelle auf den Primärschlüssel der Tabelle „Bücher“.

### Abfrage-Fragen (3)

**[w8_it01 · definition]** Was ist der Unterschied zwischen Datensatz, Attribut und Primärschlüssel in einer Datenbanktabelle?

- **Antwort:** Ein Datensatz ist eine Zeile (ein Objekt), ein Attribut ist eine Spalte (eine Eigenschaft), und der Primärschlüssel identifiziert jeden Datensatz eindeutig.
- **Erklärung:** Zwei Schüler können gleich heißen – daher braucht man eine eindeutige SchülerID als Primärschlüssel.

**[w8_it02 · warum]** Wozu braucht man in relationalen Datenbanken einen Fremdschlüssel?

- **Antwort:** Er verknüpft Datensätze einer Tabelle eindeutig mit dem Primärschlüssel einer anderen Tabelle, um doppelte Datenspeicherung (Redundanz) zu vermeiden.
- **Erklärung:** Beispiel: In der Bestelltabelle steht nur die KundenNr, nicht jedes Mal Name und Adresse.

**[w8_it03 · anwendung]** Was bewirkt die Abfrage „SELECT Name FROM Schueler WHERE Klasse = '8a'“?

- **Antwort:** Sie gibt aus der Tabelle „Schueler“ die Namen aller Datensätze aus, bei denen im Feld „Klasse“ der Wert „8a“ steht.
- **Erklärung:** SELECT wählt Spalten, FROM die Tabelle und WHERE filtert Zeilen.

---

## Technisches Zeichnen & CAD (WPFG I)

**Lernziel:** Dreitafelprojektion, Bemaßung und Grundkörper im CAD-System korrekt anwenden.

**Dauer:** ca. 9 Min · **Niveau:** 2/3 · **Grafik:** `werk`

### Kurz erklärt

Im technischen Zeichnen und CAD (Computer Aided Design) werden Werkstücke eindeutig in Vorderansicht, Draufsicht und Seitenansicht dargestellt.

Sichtbare Kanten zeichnet man als Volllinie, verdeckte Kanten als Strichlinie, Symmetrieachsen als Strichpunktlinie.

Maßzahlen stehen immer in Millimeter (ohne „mm“ dahinter) mittig über bzw. links neben der Maßlinie.

Im 3D-CAD entstehen Körper oft aus einer 2D-Skizze durch Extrusion (Herausziehen) oder Rotation sowie boolesche Operationen (Vereinigen, Abziehen).

**Beispiel:** Ein Quader 60 × 40 × 20 mit durchgehender Bohrung Ø 12 wird im CAD durch Extrusion und Abziehen eines Zylinders modelliert.

### Abfrage-Fragen (2)

**[w8_it04 · merksatz]** Welche drei Linienarten unterscheidet man beim Technischen Zeichnen für sichtbare Kanten, verdeckte Kanten und Symmetrieachsen?

- **Antwort:** Volllinie für sichtbare Kanten, Strichlinie für verdeckte Kanten, Strichpunktlinie für Symmetrie- bzw. Mittelachsen.
- **Erklärung:** Ohne diese Normung könnten Werkstätten Baupläne missverstehen.

**[w8_it05 · fehler]** Was ist beim Bemaßen technischer Zeichnungen an Maßzahlen unbedingt zu beachten?

- **Antwort:** Maßzahlen stehen in Millimeter (ohne Einheit „mm“), zentriert über waagerechten bzw. links neben senkrechten Maßlinien.
- **Erklärung:** Einheit „mm“ weglassen, weil Millimeter der verbindliche Standard im Maschinenbau/CAD ist.

---
