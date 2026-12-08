# Ergebnisse Akzeptanztests mit Nutzenden – Durchgang P6

Erfasst von: Muhammed Asif Shahul Hameed (Anforderungen) · QS: Anil Duth · Stand: 08.12.2026 · Testplan: `testplan_nutzertests.md` (v2.0) · Testfälle: TC-M-01, TC-M-03 bis TC-M-05 und K6 (`testfaelle.md`, Abschnitt 5)

Der zweite aufgabenbasierte Durchgang misst mit denselben Personen und denselben Aufgaben wie in P5, ob die Verbesserungen K1 bis K3 die Bedienung erleichtern, und ergänzt mit Aufgabe P4 einen Praxistest mit dem realistischen Bedarf der eigenen Filiale (K6). Dieses Dokument enthält ausschließlich die zurückgemeldeten Werte, die eingereichten Screenshots und die Antworten auf telefonische Nachfragen vom 07. und 08.12.2026. Abweichungen vom Testplan und Widersprüche zwischen Angaben und Screenshots sind in Abschnitt 5 offen dokumentiert.

## 1 Durchführung

| Kennung | Rolle | Betrieb (pseudonymisiert in `feedback.md`) | FB-Nr. | Betreut von | Demokonto / Monat | Tag | Gerät (Angabe) |
|---|---|---|---|---|---|---|---|
| NT-P1 | Planung | Einzelhandel (wie FB-16) | FB-22 | Mahdi | planung1 / Februar 2027 | 03.12. | Laptop |
| NT-M1 | Mitarbeitende | Einzelhandel (wie FB-17) | FB-23 | Mahdi | mia.hansen / Februar 2027 | 03.12. | iPhone, Safari |
| NT-P2 | Planung | Einzelhandel (wie FB-18) | FB-24 | Anil | planung2 laut Testperson, Screenshots zeigen nora.krueger (Abschnitt 5) / März 2027 | 03.12. | Laptop, Chrome |
| NT-M2 | Mitarbeitende | Einzelhandel (wie FB-19) | FB-25 | Anil | tom.weber / März 2027 | 03.12. | iPhone, Chrome |
| NT-P3 | Planung | Dienstleistung (wie FB-20) | FB-26 | Bennet | planung3 / April 2027 | 07.12. | Laptop, Safari |
| NT-M3 | Mitarbeitende | Dienstleistung (wie FB-21) | FB-27 | Bennet | lina.schulz / April 2027 | 07.12. | Laptop, Safari |

Die Aufgabenblätter wurden am 03.12.2026 nach dem Deploy von K1–K3 (#81/#82), der Korrektur der Startseite (#84) und den Testdaten (#83) versendet. Die Betreuung von Deichmann übernahm Mahdi statt wie im Testplan vorgesehen Asif. Jede Testperson hatte ein eigenes Konto und einen eigenen Monat; damit ist der Fehler aus P5 (gemeinsamer Testmonat) behoben. Die Demo war bei allen Durchläufen erreichbar; NT-M2 bemerkte, dass der erste Aufruf etwas dauerte (Ruhezustand der kostenlosen Demo).

## 2 Aufgabenergebnisse

Dauer aus den eingetragenen Uhrzeiten (Ende − Beginn); SEQ = Single Ease Question, 1 = sehr schwer … 7 = sehr leicht. In Klammern der Wert aus P5.

| Testfall | Aufgabe | NT-P1 / NT-M1 | NT-P2 / NT-M2 | NT-P3 / NT-M3 | Erfolg |
|---|---|---|---|---|---|
| TC-M-03 | P1 Bedarf eintragen und auf den Monat übernehmen | 4 min · SEQ 7 (20 · 5) | 8 min · SEQ 6 (30 · 4) | 15 min · SEQ 5 (10 · 4) | 3 von 3 |
| TC-M-04 | P2 Plan erzeugen und Lücke manuell schließen | 7 min · SEQ 6 (10 · 6) | 20 min · SEQ 4 (25 · 4) | 15 min · SEQ 5 (5 · 6) | 3 von 3 |
| TC-M-05 | P3 Plan veröffentlichen | 8 min¹ · SEQ 7 (10 · 6) | 2 min · SEQ 7 (10 · 5) | 5 min · SEQ 7 (10 · 5) | 3 von 3 |
| TC-M-01 | M1 Verfügbarkeiten (10 Slots) eintragen und abgeben | 10 min² · SEQ 7 (10 · 6) | 5 min · SEQ 6 (5 · 5) | 10 min · SEQ 6 (5 · 6) | 3 von 3³ |
| K6 | P4 Praxistest mit eigenem Bedarf (zweite Woche) | 10 min · SEQ 6 | 15 min · SEQ 5 | 10 min · SEQ 6 | 3 von 3 |

¹ Laut Bogen 20:13–20:53; nach telefonischer Nachfrage enthielt die Zeit eine Pause, reine Bearbeitungszeit 8 min. Der Screenshot bestätigt die Veröffentlichung um 20:53. ² Laut Bogen „21:20–20:30“; nach Nachfrage 21:20–21:30 (Screenshot 21:30). ³ NT-M1 hat nach eigener Angabe bewusst eigene Wünsche statt der vorgegebenen Prioritäten eingetragen (4 von 10 Slots wie vorgegeben); die Abgabe ist laut Screenshot erfolgt. Die Dauer ist mit den anderen Werten vergleichbar, weil ebenfalls zehn Slots ausgefüllt und abgegeben wurden.

**Kontrolle an den Screenshots:** Alle drei Planungspersonen haben genau die vorbereitete Lückenschicht besetzt: NT-P1 die Spätschicht am 12.02.2027 mit Tom, NT-P2 die Spätschicht am 12.03.2027 mit Jonas, NT-P3 die Spätschicht am 16.04.2027 mit Tom Weber. NT-P1 und NT-P2 belegen die Veröffentlichung mit Screenshot („Veröffentlicht · 03.12. · 20:53“ bzw. „Der Plan wurde für Mitarbeitende veröffentlicht“, 22:23). NT-M1 und NT-M2 zeigen den Status „Abgegeben“; die Einträge von NT-M2 und NT-M3 entsprechen der Vorgabe. NT-P1 hat den Qualifikationsmix (1 × Kasse) auch für die Spätschicht gesetzt, obwohl die Aufgabe ihn nur für die Frühschicht vorsah; der Plan wurde dadurch nicht schlechter (95 von 96 Positionen besetzt).

## 3 Qualitätsanforderungen und Gesamturteil

| Anforderung / Kennzahl | P5 | **P6** | Ziel | Ergebnis P6 |
|---|---|---|---|---|
| QR-06 Planungsaufwand (P1 + P2 + P3) | 40 / 65 / 25 min · 1 von 3 | **19 / 30 / 35 min** | ≤ 30 min | **2 von 3 erfüllt** – verbessert |
| QR-05 Eingabeaufwand (M1, 10 Slots) | 10 / 5 / 5 min · 2 von 3 | **10 / 5 / 10 min** | ≤ 5 min | **1 von 3 erfüllt – nicht erfüllt** |
| Aufgabenerfolg P1–P3, M1 | 12 von 12 | **12 von 12** | alle | erfüllt |
| SEQ über die 12 Aufgaben P1–P3, M1 | Median 5 | 4, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 7 → **Median 6** | Median ≥ 5 | **erfüllt** – verbessert |
| UMUX-LITE „Funktionen erfüllen meine Anforderungen“ | Ø 5,3 | 7, 6, 6 (Planung) · 7, 7, 7 (Mitarbeitende) → **Ø 6,7** | Ø ≥ 5 | **erfüllt** – verbessert |
| UMUX-LITE „einfach zu benutzen“ | Ø 5,5 | 7, 6, 5 (Planung) · 7, 6, 6 (Mitarbeitende) → **Ø 6,2** | Ø ≥ 5 | **erfüllt** – verbessert |
| K6 Praxistest: „Würden Sie diesen Wochenplan so veröffentlichen?“ | – | 1 × ja (NT-P3), 2 × mit kleinen Änderungen | dokumentiert | dokumentiert |

**Wirkung der Verbesserungen aus P5.** P1, in P5 mit SEQ 4–5 die schwierigste Aufgabe, erreicht jetzt SEQ 5–7; der Hinweis im Bedarfsformular (K3) hat gewirkt, auch wenn NT-P3 die Eingabe des Mixes für jeden Tag weiterhin umständlich findet (K8). P3 wurde von allen drei Planungspersonen mit SEQ 7 bewertet und dauerte zwei bis acht Minuten; NT-P2 nannte ausdrücklich den direkt sichtbaren Button und die eindeutige grüne Bestätigung. Die Startseite mit „Nächste Schritte“ (K2) und die Korrektur aus #84 haben den Weg zum Veröffentlichen also klar gemacht. Zum Wochenwechsel (K1) gab es keine Beschwerde mehr. Schwierigste Aufgabe ist jetzt P2 (Median SEQ 5): Die unbesetzte Schicht lag in einer anderen Woche als der angezeigten (K7), und bei der manuellen Korrektur musste ausprobiert werden, wer zulässig ist (K9).

**QR-06** ist in zwei von drei Fällen erfüllt; bei Netto sank die Zeit von 65 auf 30 Minuten, bei Deichmann von 40 auf 19 Minuten. NT-P3 brauchte 35 Minuten; der P5-Wert dieses Betriebs (25 min) ist nicht vergleichbar, weil damals Bedarf und Plan einer anderen Testperson im selben Monat schon vorhanden waren. Ein Teil der Zeit entfiel auf die Monatsauswahl in Safari (DEF-05, laut Nachfrage etwa eine Minute), der größere Teil auf P1 und P2 (je 15 min, K8 und K9). QR-06 beschreibt den regelmäßigen Monatsablauf, gemessen wurde weiterhin die Bearbeitung ohne Einweisung.

**QR-05** ist nur in einem von drei Fällen erfüllt (P5: zwei von drei). Die beiden Überschreitungen liegen bei zehn Minuten. Bei NT-M3 kostete die Monatsauswahl in Safari etwa eine Minute (DEF-05); NT-M1 hat statt der Vorgabe eigene Wünsche abgewogen. Weil die Messung Anmeldung und Monatswahl einschließt und die kostenlose Demo nach Ruhezeit langsam startet, misst sie mehr als die reine Eingabe. Wir werten QR-05 trotzdem ehrlich als **nicht erfüllt** und beheben mit DEF-05 die eindeutig belegte Ursache.

## 4 Befunde und Konsequenzen

| Nr. | Person / Aufgabe | Beobachtung | Art | Konsequenz (PO-Entscheidung E-05, 08.12.2026) | Issue |
|---|---|---|---|---|---|
| DEF-05 | NT-M3, NT-P3 / Monatswahl | „War nicht ganz klar, dass man den Monat eingeben muss und kein Dropdown oder ähnliches kam.“ Ursache: Das Feld `type="month"` zeigt in Safari auf dem Mac keine Auswahl, nur ein Textfeld. | Defekt, mittel | **vor P7 beheben:** Monat als Auswahlliste bzw. mit ← / → | #88 |
| DEF-06 | alle Planungspersonen (Screenshots) | Kachel zeigt „1 Positionen“. | Defekt, gering | **vor P7 beheben** | #89 |
| K7 | NT-P2 / P2 | Unbesetzte Schicht erst nach Wochenwechsel oder Scrollen sichtbar. | Bedienproblem | **vor P7:** Kachel „Unbesetzt“ führt direkt zur Liste | #90 |
| K8 | NT-P3 / P1 | Kassenqualifikation über den Mix für jeden Tag einzeln einzutragen ist umständlich. | Bedienproblem | Backlog (Could) | #91 |
| K9 | NT-P3 / P2 | Für jede Person ausprobieren, ob sie zulässig ist, ist umständlich; die Hinweise selbst sind „verständlich und sinnvoll“. | Bedienproblem | Backlog (Could) | #92 |
| K10 | NT-P2 / P4, Abschluss | Wunsch nach individuellen Schichtzeiten statt drei fester Zeitfenster. | Wunsch | Backlog (Could). Schichtvorlagen mit beliebigen Zeiten sind bereits möglich (REQ-03); neu wären abweichende Zeiten je Tag. | #93 |
| K11 | NT-M2 / Abschluss | Export bzw. Synchronisation mit dem Smartphone-Kalender. | Wunsch | bestätigt REQ-26 (zweite Nennung), bleibt Backlog | #53 |
| K12 | NT-P3 / Abschluss | Für den Einsatz: Sicherstellung des Datenschutzes und nahezu fehlerfreie Funktion. | Hinweis | keine neue Funktion: DSGVO-Rahmenbedingung RB-02, Zugriffsschutz QR-03/QR-04 und 304 automatisierte Tests (`teststand_p6.md`) | – |
| – | NT-P1 / P4 | Realer Bedarf: drei Personen je Schicht (1 Verkauf, 1 Kasse, 1 ohne Vorgabe). | Praxistest | mit dem vorhandenen Mix abbildbar; keine Änderung | – |

## 5 Abweichungen und Widersprüche in der Durchführung

**Konto NT-P2.** Laut telefonischer Nachfrage hat sich die Planerin mit `planung2` angemeldet. Beide Screenshots zeigen jedoch unten links „Nora Krüger“; ein Konto `planung2` würde dort „Planung 2“ anzeigen (vgl. Screenshot von NT-P1: „Planung 1“). Wir werten die Screenshots als den stärkeren Beleg: Vermutlich wurde das auf der Anmeldeseite angezeigte Demokonto verwendet. Weil die Person ausschließlich im eigenen Monat (März 2027) gearbeitet hat, sind die Messwerte trotzdem verwertbar; die Regel „eigenes Konto“ ist für diese Person aber nicht belegt.

**Reihenfolge bei Deichmann.** Der Plan für Februar wurde am 03.12. um 20:13 erzeugt, NT-M1 gab erst zwischen 21:20 und 21:30 ab. Die Planungsperson musste deshalb die offene Abgabe bestätigen, und die Verfügbarkeiten von NT-M1 sind im Plan nicht enthalten. Bei Netto und in der Dienstleistung gaben die Mitarbeitenden wie vorgesehen vor der Planung ab.

**Zeitangaben und Screenshots NT-P3.** Laut Nachfrage wurde am 07.12. von 13:30 bis 14:15 getestet. Der eingereichte Plan-Screenshot zeigt jedoch einen am 07.12. um 18:15 erzeugten Plan mit der manuell besetzten Lücke; er ist also später entstanden, nachdem der Plan erneut erzeugt und die Lücke erneut besetzt wurde. Der Screenshot nach P2 fehlt (laut Nachfrage nicht mehr vorhanden); das erste Bild zeigt das Bedarfsformular aus P1. Die Zeiten von NT-P3 beruhen damit auf Selbstauskunft.

**Weitere Abweichungen.** NT-M3 testete auf dem Laptop statt auf dem Smartphone; auf ihrem Screenshot ist der Status „Abgegeben“ nicht zu sehen, die Abgabe wurde telefonisch bestätigt. NT-M1 trug bewusst eigene Prioritäten statt der vorgegebenen ein und kreuzte „Screenshot beigefügt“ nicht an, obwohl einer beilag. Die Uhrzeitangaben einzelner Bögen weichen um wenige Minuten von den Zeitstempeln der Screenshots ab (NT-P2: P3 bis 22:17, veröffentlicht 22:23).

**Bewertung der Datenqualität.** Gegenüber P5 hat sich die Durchführung deutlich verbessert: Jede Person arbeitete in einem eigenen Monat, alle Bögen wurden von den Testpersonen selbst ausgefüllt, und von neun geforderten Screenshots liegen sieben vor (in P5: keiner). NT-P3 reichte statt der Screenshots nach P2 und P3 ein Bild des Bedarfsformulars und einen später entstandenen Plan ein. Die verbleibenden Widersprüche betreffen Konto und Zeitangaben einzelner Personen, nicht den Aufgabenerfolg: Er ist für fünf Personen per Screenshot und für NT-P3 durch das Plan-Bild mit besetzter Lücke sowie die telefonische Nachfrage belegt.

**Lehre für weitere Tests:** Die Anmeldeseite der Demo zeigt das Konto „nora.krueger“ an; bei Nutzertests sollte sie keine Demozugänge anzeigen, damit nur das Konto vom Aufgabenblatt genutzt wird. Zeitangaben werden künftig zusätzlich mit den Zeitstempeln der Screenshots abgeglichen.
