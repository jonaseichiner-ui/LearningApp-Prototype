# -*- coding: utf-8 -*-
"""
Complete English grammar, all tenses & forms (+ / - / ? / spelling / signal words),
irregular verbs, modals & substitutes, passive across tenses, phrasal verbs, linking words,
and Grade 8 core vocabulary — plus structured reference tables (TABELLEN_EXTRA) across subjects.

All exercises and explanations are freshly authored for Grade 8 Realschule Bavaria.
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


def K(cid, typ, topic, frage, antwort, erklaerung, unterthema="Englisch · Alle Formen"):
    return {
        "id": cid,
        "typ": typ,
        "thema": topic,
        "unterthema": unterthema,
        "frage": frage,
        "antwort": antwort,
        "erklaerung": erklaerung,
    }


THEMEN_ENGLISCH = [
    T(
        "en-tenses-present",
        "Simple Present & Present Progressive (alle Formen)",
        "Jede Form (+ / − / ? / Kurzantwort), Rechtschreibregeln, Signalwörter und State Verbs sicher anwenden.",
        "Das Simple Present benutzt man für Gewohnheiten, regelmäßige Abläufe, allgemeine Fakten und feste Fahrpläne.\n"
        "Bildung (+): Grundform (Infinitiv) — bei he / she / it kommt ein -s dran! Ausnahmen: nach Zischlaut (-ch, -sh, -s, -x, -o) → -es (watches, goes); nach Konsonant + y → -ies (tries, studies; aber plays!).\n"
        "Verneinung (−): don't (I/you/we/they) oder doesn't (he/she/it) + Grundform OHNE -s! Frage (?): Do / Does + Subjekt + Grundform OHNE -s? Ausnahme: to be (am/is/are, am not/isn't/aren't, Am I…?/Is she…?) braucht kein do/does.\n"
        "Das Present Progressive benutzt man für Handlungen, die genau JETZT passieren, vorübergehend sind oder fest mit jemandem verabredet wurden.\n"
        "Bildung: am / is / are + verb-ing. Schreibregeln: stummes -e fällt weg (make → making), kurzer betonter Vokal + einfacher Konsonant wird verdoppelt (sit → sitting, run → running), -ie wird zu -y (lie → lying).\n"
        "Wichtig: State Verbs (Zustandsverben wie know, believe, understand, love, like, hate, want, need, own, mean) stehen normalerweise NICHT im Progressive!",
        "Simple Present: She always studies at 5 p.m. — Does she study? — She doesn't study.\nPresent Progressive: Look! She is studying right now. (Nicht: *I am knowing the answer.*)",
        "englisch_grammar",
        12,
        2,
        tabellen=[
            {
                "titel": "Simple Present vs. Present Progressive — alle Formen im Überblick",
                "spalten": ["Form / Merkmal", "Simple Present", "Present Progressive"],
                "zeilen": [
                    ["Aussage (+)", "I/you/we/they play · he/she/it plays", "I am playing · he/she/it is playing · we/you/they are playing"],
                    ["Verneinung (−)", "don't play · he/she/it doesn't play", "I'm not playing · isn't playing · aren't playing"],
                    ["Frage (?)", "Do you play? · Does he play?", "Are you playing? · Is he playing?"],
                    ["Kurzantwort", "Yes, he does. / No, he doesn't.", "Yes, he is. / No, he isn't."],
                    ["Rechtschreibung", "watch→watches · try→tries · go→goes", "make→making · sit→sitting · lie→lying"],
                    ["Signalwörter", "always, usually, often, sometimes, never, every day", "now, right now, at the moment, Look!, Listen!, today"],
                    ["Satzstellung", "Häufigkeitsadverb VOR Vollverb (often goes), NACH be (is always)", "am/is/are + Subjekt + -ing bei Fragen"],
                ],
            }
        ],
    ),
    T(
        "en-tenses-past",
        "Simple Past & Past Progressive (+ unregelmäßige Verben)",
        "Simple Past und Past Progressive in jeder Form bilden, unregelmäßige Verben beherrschen und when/while unterscheiden.",
        "Das Simple Past steht für abgeschlossene Handlungen in der Vergangenheit (oft mit fester Zeitangabe: yesterday, last week, two years ago, in 2020, when).\n"
        "Regelmäßige Verben: Infinitiv + -ed (work → worked). Schreibregeln: -e → + -d (live → lived), Konsonant + y → -ied (try → tried), kurzer betonter Vokal + Konsonant → Verdopplung (stop → stopped, travel → travelled BE / traveled AE).\n"
        "Unregelmäßige Verben haben eine eigene 2. Verbform in Aussagen (+) — in Verneinung (didn't + Grundform!) und Frage (Did + Subjekt + Grundform?) steht wieder der Infinitiv!\n"
        "Ausnahme to be: I/he/she/it was (wasn't), we/you/they were (weren't) — kein did!\n"
        "Das Past Progressive (was / were + verb-ing) beschreibt eine Handlung, die zu einem Zeitpunkt in der Vergangenheit gerade im Gange war.\n"
        "Zusammenspiel: while + Past Progressive (längere Hintergrundhandlung) vs. when + Simple Past (plötzliche Unterbrechung).",
        "While Tom was cooking (Hintergrund), his phone rang (Unterbrechung). — Did he answer? — No, he didn't hear it.",
        "englisch_grammar",
        12,
        2,
        tabellen=[
            {
                "titel": "Simple Past & Past Progressive — Formen + 20 wichtige unregelmäßige Verben",
                "spalten": ["Zeit / Verb", "Aussage (+) / 1.–3. Form", "Verneinung (−) & Frage (?) / Deutsch"],
                "zeilen": [
                    ["Simple Past (regelm.)", "worked / stopped / studied", "didn't work · Did you work? · Yes, I did."],
                    ["to be (Simple Past)", "was (I/he/she/it) · were (you/we/they)", "wasn't / weren't · Was she…? · Were they…?"],
                    ["Past Progressive", "was/were + verb-ing (was reading)", "wasn't/weren't reading · Was he reading?"],
                    ["be · go · see · do", "was/were–been · went–gone · saw–seen · did–done", "sein · gehen · sehen · tun"],
                    ["have · make · take · give", "had–had · made–made · took–taken · gave–given", "haben · machen · nehmen · geben"],
                    ["know · think · buy · bring", "knew–known · thought–thought · bought–bought · brought–brought", "wissen · denken · kaufen · bringen"],
                    ["write · speak · tell · say", "wrote–written · spoke–spoken · told–told · said–said", "schreiben · sprechen · erzählen · sagen"],
                    ["find · leave · lose · win", "found–found · left–left · lost–lost · won–won", "finden · verlassen · verlieren · gewinnen"],
                ],
            }
        ],
    ),
    T(
        "en-tenses-perfect",
        "Present Perfect & Past Perfect (+ since / for)",
        "Present Perfect (Simple/Progressive) und Past Perfect bilden sowie since/for und Abgrenzung zum Simple Past meistern.",
        "Das Present Perfect verbindet Vergangenheit und Gegenwart: Das Ergebnis zählt JETZT, oder eine Handlung hat in der Vergangenheit begonnen und dauert noch an.\n"
        "Bildung: have / has + past participle (3. Verbform). Verneinung: haven't / hasn't + 3. Form. Frage: Have / Has + Subjekt + 3. Form?\n"
        "Signalwörter: already (schon), just (gerade), yet (in Frage: schon / in Verneinung: noch nicht), ever, never, so far, recently.\n"
        "Zeitangaben: since + Zeitpunkt (since 2022, since Monday, since I was ten) vs. for + Zeitraum/Dauer (for two years, for ten minutes).\n"
        "Present Perfect Progressive (have/has + been + verb-ing) betont die lange Dauer bis jetzt (It has been raining for hours).\n"
        "Das Past Perfect (had + 3. Form, verneint hadn't + 3. Form) ist die Vorvergangenheit: Was schon VOR einem anderen Ereignis der Vergangenheit passiert war (mit after, before, when, by the time).",
        "I have lived here since 2020 / for six years. — Past Perfect: After Mia had finished her homework, she went out.",
        "englisch_grammar",
        11,
        2,
        tabellen=[
            {
                "titel": "Present Perfect vs. Simple Past vs. Past Perfect",
                "spalten": ["Zeitform", "Bildung (+ / − / ?)", "Wann benutzen? & Signalwörter"],
                "zeilen": [
                    ["Present Perfect Simple", "have/has + V₃ · haven't/hasn't + V₃ · Have/Has + S + V₃?", "Bezug zu jetzt / Dauer bis jetzt: since, for, already, just, yet, ever, never"],
                    ["Present Perfect Prog.", "have/has been + -ing", "Dauer einer Handlung bis jetzt betonen: how long, for hours, all day"],
                    ["Simple Past", "V₂ / -ed · didn't + V₁ · Did + S + V₁?", "Abgeschlossen mit festem Zeitpunkt: yesterday, last week, ago, in 2019"],
                    ["Past Perfect", "had + V₃ · hadn't + V₃ · Had + S + V₃?", "Vorvergangenheit (passierte noch früher): after, before, by the time"],
                ],
            }
        ],
    ),
    T(
        "en-tenses-future",
        "Future Tenses: will, going to & Present Tenses for Future",
        "Alle drei Zukunftsformen unterscheiden und in Aussage, Verneinung und Frage korrekt bilden.",
        "Im Englischen wählt man die Zukunftsform nach der Situation:\n"
        "1) will-future (will / won't + Infinitiv): für spontane Entscheidungen im Gesprächsmoment, Versprechen, Angebote sowie Vermutungen/Vorhersagen ohne sichtbaren Beweis (I think, I hope, maybe, probably).\n"
        "2) going-to-future (am/is/are + going to + Infinitiv): für feste Absichten/Pläne (I'm going to study medicine) und Vorhersagen mit klarem Anzeichen JETZT (Look at the clouds — it's going to rain!).\n"
        "3) Present Progressive (am/is/are + -ing): für fest vereinbarte Termine mit Zeit/Ort/Personen (We're meeting at 5 p.m. tomorrow).\n"
        "4) Simple Present: für feste Fahrpläne, Stundenpläne und Öffnungszeiten (The bus leaves at 7:45).",
        "Phone rings: „I'll get it!“ (spontan) · „Next summer we're going to visit Vancouver.“ (Plan) · „The flight leaves at 9 a.m.“ (Flugplan).",
        "englisch_grammar",
        9,
        2,
        tabellen=[
            {
                "titel": "Zukunftsformen im direkten Vergleich",
                "spalten": ["Form", "Bildung (+ / − / ?)", "Typische Verwendung"],
                "zeilen": [
                    ["will-future", "will + V₁ · won't + V₁ · Will + S + V₁?", "Spontan, Versprechen, Vermutung (I think, probably)"],
                    ["going-to-future", "am/is/are + going to + V₁ · isn't going to…", "Fester Plan/Absicht, klares Anzeichen jetzt"],
                    ["Present Progressive", "am/is/are + -ing (+ Zukunftszeit)", "Fest abgemachter Termin (tomorrow at 6 p.m.)"],
                    ["Simple Present", "V₁ / V₁+s (Do/Does…)", "Fahrplan, Stundenplan, offizielles Programm"],
                ],
            }
        ],
    ),
    T(
        "en-modals",
        "Modal Verbs & Ersatzformen (alle Zeiten)",
        "can, must, may, should samt Verneinungen und Ersatzformen in Vergangenheit/Zukunft korrekt nutzen.",
        "Modale Hilfsverben (can, could, may, might, must, should, will, would) haben drei Sonderregeln: kein -s bei he/she/it, kein to danach (außer ought to), und kein do/does/did!\n"
        "Da sie keinen Infinitiv und kein Past Participle haben, nutzt man in Vergangenheit, Zukunft und nach anderen Verben Ersatzformen:\n"
        "• can → be able to (I will be able to help / I was able to swim)\n"
        "• must → have to (I had to learn / I will have to wait)\n"
        "• may (dürfen) → be allowed to (We were allowed to stay / won't be allowed to)\n"
        "Riesige Falle bei der Verneinung: „mustn't“ bedeutet VERBOTEN (du darfst nicht!). „needn't“ oder „don't/doesn't have to“ bedeutet NICHT NÖTIG (du musst nicht).",
        "You mustn't use your phone in class (Verbot!) vs. You don't have to bring a dictionary (nicht nötig).",
        "englisch_grammar",
        9,
        2,
        tabellen=[
            {
                "titel": "Modal Verbs & ihre Ersatzformen (alle Zeiten)",
                "spalten": ["Bedeutung", "Gegenwart (Modal)", "Verneinung (Achtung!)", "Ersatzform (Past / Future / Inf.)"],
                "zeilen": [
                    ["Fähigkeit", "can", "can't / cannot", "be able to (was able to / will be able to)"],
                    ["Pflicht / Müssen", "must", "needn't / don't have to (= nicht nötig!)", "have to (had to / will have to)"],
                    ["Verbot", "—", "mustn't (= darf nicht!)", "not be allowed to"],
                    ["Erlaubnis", "may / can", "may not / can't", "be allowed to (was allowed to / will be allowed to)"],
                    ["Ratschlag", "should", "shouldn't", "ought to"],
                ],
            }
        ],
    ),
    T(
        "en-passive",
        "Passive Voice (alle Zeitformen) & Personal Passive",
        "Aktivsätze in jeder Zeitform ins Passiv umformen und das Personal Passive bilden.",
        "Beim Passiv steht die Handlung oder das Ergebnis im Vordergrund, nicht der Handelnde. Will man den Handelnden doch nennen, hängt man „by + Person/Sache“ an.\n"
        "Grundformel für ALLE Zeiten: Form von „to be“ (in der passenden Zeitform!) + past participle (3. Verbform).\n"
        "• Simple Present: is / are + V₃ (English is spoken here.)\n"
        "• Simple Past: was / were + V₃ (The bridge was built in 1937.)\n"
        "• Present Perfect: has / have been + V₃ (The letter has been sent.)\n"
        "• will-future: will be + V₃ (The results will be published tomorrow.)\n"
        "• Modalverb: can/must/should be + V₃ (This rule must be learned.)\n"
        "Verben mit zwei Objekten: Meist wird die Person Subjekt (I was offered a job). Personal Passive: He is said / believed / known to + Infinitiv (bzw. to have + V₃ für Vergangenheit).",
        "Active: Someone has repaired my bike. → Passive: My bike has been repaired.\nPersonal Passive: People say Canada is huge. → Canada is said to be huge.",
        "englisch_grammar",
        10,
        2,
        tabellen=[
            {
                "titel": "Passive Voice in allen Zeitformen",
                "spalten": ["Zeitform", "Aktiv (Beispiel)", "Passiv: to be + 3. Form (V₃)"],
                "zeilen": [
                    ["Simple Present", "They make cars here.", "Cars are made here."],
                    ["Present Progressive", "They are painting the room.", "The room is being painted."],
                    ["Simple Past", "Someone stole my bag.", "My bag was stolen."],
                    ["Present Perfect", "She has written the email.", "The email has been written."],
                    ["Past Perfect", "They had closed the gate.", "The gate had been closed."],
                    ["will-future", "They will open the park.", "The park will be opened."],
                    ["Modalverb", "You must finish it.", "It must be finished."],
                ],
            }
        ],
    ),
    T(
        "en-vokabel-bausteine",
        "Phrasal Verbs, Verb + Infinitive/-ing & Linking Words",
        "Wichtige Phrasal Verbs, Verb-Konstruktionen und Textverknüpfer (Linking Words) sicher im Kontext einsetzen.",
        "Für gute Texte und Hör-/Leseverstehen in Klasse 8 braucht man mehr als Einzelvokabeln:\n"
        "1) Phrasal Verbs (Verb + Präposition/Adverb mit neuer Bedeutung): give up (aufgeben), look after (aufpassen auf), look forward to + -ing (sich freuen auf), find out (herausfinden), turn down (ablehnen/leiser stellen), run out of (etwas geht aus), put off (verschieben), get on with (auskommen mit).\n"
        "2) Verb + to-infinitive vs. Verb + -ing: Nach want, decide, hope, promise, plan, refuse, manage folgt to + Infinitiv (decided to go). Nach enjoy, avoid, mind, suggest, finish, keep, can't stand folgt -ing (enjoyed reading). Achtung bei remember/stop: stop smoking (aufhören zu rauchen) vs. stop to smoke (anhalten, um zu rauchen)!\n"
        "3) Linking Words für Aufsätze & Stellungnahmen: Addition (moreover, in addition, furthermore), Gegensatz (however, although, even though, despite + Nomen/-ing, on the one hand … on the other hand), Grund/Folge (because, because of + Nomen, therefore, as a result).",
        "Although it was raining, we went hiking. = Despite the rain, we went hiking. — I'm looking forward to seeing you!",
        "sprache",
        10,
        2,
        tabellen=[
            {
                "titel": "Wichtige Phrasal Verbs & Linking Words (Klasse 8)",
                "spalten": ["Kategorie", "Englisch (Ausdruck)", "Bedeutung & Beispiel"],
                "zeilen": [
                    ["Phrasal Verb", "give up / find out / look after", "aufgeben / herausfinden / sich kümmern um"],
                    ["Phrasal Verb", "run out of / put off / turn down", "ausgehen (Vorrat) / verschieben / ablehnen"],
                    ["Phrasal Verb", "look forward to + -ing", "sich freuen auf (I look forward to hearing from you)"],
                    ["Verb + to-inf.", "decide, hope, plan, promise, want, refuse", "She promised to help me."],
                    ["Verb + -ing", "enjoy, avoid, suggest, finish, mind, keep", "Would you mind opening the window?"],
                    ["Linking (Gegensatz)", "however, although, despite + noun/-ing", "jedoch, obwohl, trotz (Despite the traffic…)"],
                    ["Linking (Folge/Plus)", "therefore, as a result, furthermore", "deshalb, infolgedessen, außerdem"],
                ],
            }
        ],
    ),
]


KARTEN_ENGLISCH = [
    # en-tenses-present
    K("w8_en20", "merksatz", "en-tenses-present", "Wie bildet man Aussage (+), Verneinung (−) und Frage (?) im Simple Present bei he/she/it?", "Aussage: Verb + -s/-es/-ies (he plays, watches, tries); Verneinung: doesn't + Infinitiv ohne -s; Frage: Does + Subjekt + Infinitiv ohne -s?", "Das -s wandert in Frage und Verneinung ins Hilfsverb does/doesn't – niemals doppelt!", "Simple Present"),
    K("w8_en21", "fehler", "en-tenses-present", "Korrigiere den Satz: „Does she likes music? No, she don't.“", "Does she like music? No, she doesn't.", "Nach Does steht der reine Infinitiv (like), und bei she heißt die Kurzantwort doesn't.", "Simple Present"),
    K("w8_en22", "rechnen", "en-tenses-present", "Bilde die 3. Person Singular (he/she) und die -ing-Form zu: study, watch, sit, make, lie.", "Simple Present: studies, watches, sits, makes, lies. Present Progressive: studying, watching, sitting, making, lying.", "Konsonant+y → -ies; Zischlaut → -es; kurzer betonter Vokal → Verdopplung (sitting); stummes -e weg (making); -ie → -y (lying).", "Rechtschreibregeln"),
    K("w8_en23", "fehler", "en-tenses-present", "Warum ist „I am knowing the answer right now“ falsch, und wie heißt es richtig?", "„know“ ist ein State Verb (Zustandsverb) und steht normalerweise nicht im Progressive → richtig: „I know the answer right now.“", "Weitere State Verbs: believe, understand, love, like, hate, want, need, own.", "State Verbs"),
    K("w8_en24", "anwendung", "en-tenses-present", "Wohin gehört das Häufigkeitsadverb „always“ in den Sätzen „She is late“ und „He helps me“?", "She is always late (NACH to be) · He always helps me (VOR dem Vollverb).", "Bei Hilfsverben (am/is/are/can/have) steht das Adverb dahinter, beim Vollverb davor.", "Satzstellung"),

    # en-tenses-past
    K("w8_en25", "merksatz", "en-tenses-past", "Wie bildet man Verneinung (−) und Frage (?) im Simple Past bei Vollverben und bei „to be“?", "Vollverben: didn't + Infinitiv / Did + Subjekt + Infinitiv? Bei „to be“: wasn't / weren't / Was / Were + Subjekt?", "Nach did/didn't steht wieder die 1. Form (Infinitiv), niemals die 2. Form!", "Simple Past"),
    K("w8_en26", "rechnen", "en-tenses-past", "Nenne 2. Form (Simple Past) und 3. Form (Past Participle) von: go, see, buy, write, know, speak.", "go–went–gone · see–saw–seen · buy–bought–bought · write–wrote–written · know–knew–known · speak–spoke–spoken.", "Diese Grundverben braucht man ständig für Simple Past, Perfect und Passive.", "Unregelmäßige Verben"),
    K("w8_en27", "rechnen", "en-tenses-past", "Nenne 2. und 3. Form von: take, give, think, bring, catch, teach, leave, lose.", "take–took–taken · give–gave–given · think–thought–thought · bring–brought–brought · catch–caught–caught · teach–taught–taught · leave–left–left · lose–lost–lost.", "Achte auf den Unterschied brought (bring) vs. bought (buy)!", "Unregelmäßige Verben"),
    K("w8_en28", "anwendung", "en-tenses-past", "Setze korrekt ein (Simple Past oder Past Progressive): „While we ____ (walk) home, it suddenly ____ (start) to rain.“", "While we were walking home, it suddenly started to rain.", "Längere Hintergrundhandlung = Past Progressive (were walking); plötzliche Unterbrechung = Simple Past (started).", "Past Progressive"),

    # en-tenses-perfect
    K("w8_en29", "definition", "en-tenses-perfect", "Wie unterscheidet man „since“ und „for“ beim Present Perfect? Gib je zwei Beispiele.", "since + Zeitpunkt (Beginn, z. B. since 2021, since Monday); for + Zeitraum/Dauer (z. B. for three years, for ten minutes).", "Merksatz: since = Startpunkt, for = Frist/Dauer.", "since & for"),
    K("w8_en30", "fehler", "en-tenses-perfect", "Warum ist „I have seen him yesterday“ falsch, und wie heißt der Satz richtig?", "„yesterday“ ist ein fester Zeitpunkt in der abgeschlossenen Vergangenheit → Simple Past nötig: „I saw him yesterday.“", "Signalwörter yesterday, last week, ago, in 2020 verlangen immer Simple Past.", "Present Perfect vs. Past"),
    K("w8_en31", "merksatz", "en-tenses-perfect", "Wann benutzt man das Past Perfect (had + 3. Form), und welche Signalwörter passen dazu?", "Für die Vorvergangenheit: eine Handlung, die schon VOR einem anderen Ereignis in der Vergangenheit stattfand (Signalwörter: after, before, by the time).", "Beispiel: When we arrived at the cinema, the film had already started.", "Past Perfect"),

    # en-tenses-future
    K("w8_en32", "anwendung", "en-tenses-future", "Welche Zukunftsform passt jeweils: 1) spontane Hilfe an der Tür, 2) geplanter Kanada-Urlaub, 3) dunkle Wolken am Himmel, 4) Zugabfahrt um 8:15 Uhr?", "1) will-future (I'll open it) · 2) going-to-future (we're going to visit) · 3) going-to-future (it's going to rain) · 4) Simple Present (the train leaves at 8:15).", "Spontan/Vermutung → will; Plan/Anzeichen → going to; Termin → Present Progressive; Fahrplan → Simple Present.", "Future Tenses"),

    # en-modals
    K("w8_en33", "fehler", "en-modals", "Erkläre den Bedeutungsunterschied zwischen „You mustn't go“ und „You don't have to go (needn't go)“.", "„mustn't“ bedeutet Verbot (du darfst nicht gehen!); „don't have to / needn't“ bedeutet nicht nötig (du musst nicht gehen, darfst aber).", "Die häufigste Übersetzungsfalle aus dem Deutschen („du musst nicht“ ≠ mustn't)!", "Modals"),
    K("w8_en34", "rechnen", "en-modals", "Setze in die Vergangenheit (Simple Past) und Zukunft (will-future): „She must wait“ und „He can swim“.", "Past: She had to wait · He was able to swim (oder could). Future: She will have to wait · He will be able to swim.", "Ersatzformen: must → have to, can → be able to, may → be allowed to.", "Ersatzformen"),

    # en-passive
    K("w8_en35", "rechnen", "en-passive", "Setze ins Passiv: 1) They speak French in Québec. 2) Someone built this tower in 1890. 3) They will open the museum next week.", "1) French is spoken in Québec. 2) This tower was built in 1890. 3) The museum will be opened next week.", "Passiv-Formel in jeder Zeit: to be (in der passenden Zeit) + 3. Verbform.", "Passive alle Zeiten"),

    # en-vokabel-bausteine
    K("w8_en36", "definition", "en-vokabel-bausteine", "Nenne die deutsche Bedeutung dieser 5 Phrasal Verbs: give up, look after, find out, put off, run out of.", "give up = aufgeben · look after = aufpassen auf / sich kümmern um · find out = herausfinden · put off = verschieben · run out of = etwas geht aus.", "Phrasal Verbs kommen in Texten und Mediation-Aufgaben sehr häufig vor.", "Phrasal Verbs"),
    K("w8_en37", "fehler", "en-vokabel-bausteine", "Worin unterscheidet sich „I stopped smoking“ von „I stopped to smoke“?", "„stopped smoking“ = ich habe mit dem Rauchen aufgehört; „stopped to smoke“ = ich blieb stehen, um zu rauchen.", "Nach stop + -ing beendet man eine Tätigkeit; stop + to-infinitive nennt den Zweck des Anhaltens.", "Infinitive vs. -ing"),
    K("w8_en38", "anwendung", "en-vokabel-bausteine", "Ergänze korrekt („although“ oder „despite“): 1) ____ the heavy rain, they played soccer. 2) ____ it rained heavily, they played soccer.", "1) Despite the heavy rain (Nomen!) · 2) Although it rained heavily (ganzer Nebensatz!).", "although + Subjekt + Verb; despite / in spite of + Nomen oder -ing-Form.", "Linking Words"),
]


TABELLEN_EXTRA = {
    "en-if3": [
        {
            "titel": "Alle 4 If-Clauses (Typ 0, 1, 2, 3) im Vergleich",
            "spalten": ["Typ", "If-Teil (Bedingung)", "Hauptsatz (Folge)", "Bedeutung & Beispiel"],
            "zeilen": [
                ["Typ 0 (Fakt)", "Simple Present", "Simple Present", "Naturgesetz/immer wahr: If you heat ice, it melts."],
                ["Typ 1 (Real)", "Simple Present", "will / can / must + V₁", "Wahrscheinlich: If it rains, we'll stay inside."],
                ["Typ 2 (Irreal jetzt)", "Simple Past (were)", "would / could + V₁", "Unwahrscheinlich/jetzt anders: If I had a car, I would drive."],
                ["Typ 3 (Verpasst)", "Past Perfect (had + V₃)", "would / could have + V₃", "Vergangen, nicht änderbar: If I had studied, I would have passed."],
            ],
        }
    ],
    "en-pronomen": [
        {
            "titel": "Personal-, Possessiv- & Reflexivpronomen komplett",
            "spalten": ["Subjekt", "Objekt", "Possessiv (vor Nomen / alleinstehend)", "Reflexiv / Emphatic"],
            "zeilen": [
                ["I", "me", "my / mine", "myself"],
                ["you", "you", "your / yours", "yourself / yourselves"],
                ["he / she / it", "him / her / it", "his / her(hers) / its", "himself / herself / itself"],
                ["we", "us", "our / ours", "ourselves"],
                ["they", "them", "their / theirs", "themselves (≠ each other!)"],
            ],
        }
    ],
    "en-aebe": [
        {
            "titel": "American English (AE) vs. British English (BE) — wichtigste Paare",
            "spalten": ["Deutsch", "American English (AE)", "British English (BE)"],
            "zeilen": [
                ["Aufzug / Bürgersteig", "elevator / sidewalk", "lift / pavement"],
                ["Herbst / Ferien", "fall / vacation", "autumn / holiday"],
                ["LKW / U-Bahn", "truck / subway", "lorry / underground (tube)"],
                ["Kino / Film", "movie theater / movie", "cinema / film"],
                ["Wohnung / Pommes", "apartment / french fries", "flat / chips"],
                ["Rechtschreibung", "color, center, traveled, program", "colour, centre, travelled, programme"],
            ],
        }
    ],
    "ph-kraftwandler": [
        {
            "titel": "Formelsammlung Physik 8 (Mechanik, Wärmelehre, Elektrizität)",
            "spalten": ["Größe", "Formel & Zeichen", "Einheit"],
            "zeilen": [
                ["Mechanische Arbeit", "W = F · s", "1 J (Joule) = 1 N·m"],
                ["Leistung", "P = W / t = ΔE / t", "1 W (Watt) = 1 J/s"],
                ["Wirkungsgrad", "η = E_nutz / E_zu", "ohne Einheit (0 bis 1 bzw. %)"],
                ["Hebelgesetz", "F₁ · l₁ = F₂ · l₂", "N · m = N · m"],
                ["Elektrische Stromstärke", "I = Q / t", "1 A (Ampere) = 1 C/s"],
                ["Temperatur-Umrechnung", "T (in K) = ϑ (in °C) + 273,15", "K (Kelvin) / °C"],
            ],
        }
    ],
    "ma-terme": [
        {
            "titel": "Binomische Formeln, Potenz- & Klammerregeln (Mathe 8 I)",
            "spalten": ["Regel", "Formel", "Beispiel"],
            "zeilen": [
                ["1. Binomische Formel", "(a + b)² = a² + 2ab + b²", "(x + 3)² = x² + 6x + 9"],
                ["2. Binomische Formel", "(a − b)² = a² − 2ab + b²", "(2x − 5)² = 4x² − 20x + 25"],
                ["3. Binomische Formel", "(a + b)(a − b) = a² − b²", "(x + 4)(x − 4) = x² − 16"],
                ["Scheitelform (Extremwert)", "T(x) = a(x − x_S)² + y_S", "a > 0 → Min y_S; a < 0 → Max y_S bei x = x_S"],
            ],
        }
    ],
    "de-grammatik": [
        {
            "titel": "Konjunktiv I (indirekte Rede) & Konjunktiv II (Irrealis)",
            "spalten": ["Form", "Bildung", "Beispiel & Ersatzregel"],
            "zeilen": [
                ["Konjunktiv I (Präsens)", "Präsensstamm + -e / -est / -e / -en / -et / -en", "Sie sagt, er komme heute. (Ersatz mit K II, falls gleich Indikativ!)"],
                ["Konjunktiv I (Verg.)", "sei / habe + Partizip II", "Er behauptet, er habe nichts gewusst."],
                ["Konjunktiv II (Gegenw.)", "Präteritumstamm + Umlaut + -e (oder würde + Inf.)", "Wenn ich Zeit hätte, ginge ich mit / würde ich mitgehen."],
                ["Konjunktiv II (Verg.)", "wäre / hätte + Partizip II", "Wenn du gelernt hättest, wäre es leicht gewesen."],
            ],
        }
    ],
}
