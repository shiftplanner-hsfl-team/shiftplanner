# Feedback-Dokumentation ShiftPlanner

Stand: 16.12.2026 · Verantwortlich: Anforderungen (Muhammed Asif Shahul Hameed)

Autoren: Muhammed Asif Shahul Hameed (55 %), Anil Duth (20 %), Mahdi Fazeli (15 %), Bennet Schalow (10 %)

Dieses Dokument sammelt alle Rückmeldungen realer potenzieller Kundinnen und Kunden
(Planer und Mitarbeitende im Einzelhandel, in der Gastronomie und in einem Dienstleistungsbetrieb) und zeigt für jede
Aussage, welche Konsequenz sie für das Produkt hatte – bis zur Umsetzung im Code
(Rückverfolgbarkeit Feedback → Anforderung → Pull Request → Test). Alle Personen sind
pseudonymisiert; Namen und Betriebe werden nicht genannt.

## 1 Vorgehen

| Runde | Zeitraum | Gegenstand | Methode | Rückmeldungen |
|---|---|---|---|---|
| 1 – Erhebung | 08.–13.10.2026 | Problem, Ablauf, Anforderungen | Leitfaden mit Mehrfachauswahl als Interview oder Fragebogen | FB-01 bis FB-07 |
| 2 – Prototyp | 26.10.2026 | erster lauffähiger Prototyp (MVP) | Fragebogen mit vier Screenshots | FB-08 bis FB-11 |
| 3 – Sprint-1-Inkrement | 09.11.2026 | Abgabefrist, Mitarbeiteranlage, ArbZG, Feiertage/Sonntage, manuelle Korrektur | Fragebogen mit Mehrfachauswahl (Planer 8, Mitarbeitende 6 Fragen) | FB-12 bis FB-15 |
| 4 – Aufgabenbasierter Nutzertest | 20.–23.11.2026 | vollständiger Monatsablauf in der Online-Demo (Feedback aus P4) | unmoderierter Test mit Aufgabenblatt: Zeit, Erfolg, SEQ je Aufgabe, UMUX-LITE | FB-16 bis FB-21 |
| 4 – Nachtrag M2 | 03.12.2026 | Aufgabe M2 „eigenen Schichtplan finden“ (Wiederholung) | unmoderierter Test mit Aufgabenblatt, eigenes Konto je Person: Erfolg, Zeit, SEQ | Nachtrag zu FB-17, FB-19, FB-21 |
| 5 – Nutzertest P6 | 03.–07.12.2026 | Monatsablauf nach den Verbesserungen K1–K3 und Praxistest mit eigenem Bedarf (K6) | unmoderierter Test mit Aufgabenblatt, eigenes Konto und eigener Monat je Person, Screenshot als Pflicht; telefonische Nachfrage am 07./08.12. | FB-22 bis FB-27 |

Ab Runde 2 wurden bewusst **dieselben Personen** befragt (Planer 1 und 2 bereits seit Runde 1; ab Runde 4 ergänzt um einen Betrieb aus der Dienstleistung), damit sich Aussagen über
die Zeit vergleichen lassen. Ausgewertet wird je Frage und Gruppe durch Auszählen
(z. B. „2 von 2 Planern“). Widersprüche zwischen Personen werden vom Product Owner
mit Begründung entschieden und hier festgehalten.

## 2 Befragte

| ID | Rolle | Branche und Größe | Methode | Datum | Dauer | Durchgeführt von |
|---|---|---|---|---|---|---|
| FB-01 | Planer 1 | Einzelhandel, 16–30 MA | Fragebogen | 08.10.2026 | 20 min | Anil |
| FB-02 | Planer 2 | Einzelhandel, 5–15 MA | Interview live | 09.10.2026 | 20 min | Asif |
| FB-03 | Mitarbeiter 1 | Gastronomie, Vollzeit | Fragebogen | 09.10.2026 | 15 min | Anil |
| FB-04 | Mitarbeiter 2 | Einzelhandel, Vollzeit | Fragebogen | 09.10.2026 | 10 min | Anil |
| FB-05 | Mitarbeiter 3 | Einzelhandel, Studierend | Telefoninterview | 12.10.2026 | 10 min | Asif |
| FB-06 | Planer 3 | Einzelhandel, 6–15 MA | Fragebogen | 12.10.2026 | 15 min | Mahdi |
| FB-07 | Mitarbeiter 4 | Werkstudent | Fragebogen | 13.10.2026 | 10 min | Bennet |
| FB-08 | Planer 1 (wie FB-01) | Einzelhandel, 16–30 MA | Fragebogen mit Prototyp | 26.10.2026 | – | Mahdi |
| FB-09 | Mitarbeiter 5 | Einzelhandel, Vollzeit | Fragebogen mit Prototyp | 26.10.2026 | – | Mahdi |
| FB-10 | Planer 2 (wie FB-02) | Einzelhandel, 5–15 MA | Fragebogen mit Prototyp | 26.10.2026 | – | Asif |
| FB-11 | Mitarbeiter 6 | Einzelhandel, Vollzeit | Fragebogen mit Prototyp | 26.10.2026 | – | Asif |
| FB-12 | Planer 1 (wie FB-01, FB-08) | Einzelhandel, 16–30 MA | Fragebogen zum Sprint-1-Inkrement | 09.11.2026 | 20 min | Anil |
| FB-13 | Mitarbeiter 5 (wie FB-09) | Einzelhandel, Vollzeit | Fragebogen zum Sprint-1-Inkrement | 09.11.2026 | 20 min | Anil |
| FB-14 | Planer 2 (wie FB-02, FB-10) | Einzelhandel, 5–15 MA | Fragebogen zum Sprint-1-Inkrement | 09.11.2026 | 20 min | Asif |
| FB-15 | Mitarbeiter 6 (wie FB-11) | Einzelhandel, Vollzeit | Fragebogen zum Sprint-1-Inkrement | 09.11.2026 | 20 min | Asif |
| FB-16 | Planer 2 (wie FB-02, FB-10, FB-14) | Einzelhandel, 5–15 MA | Aufgabenbasierter Test (P1–P3) | 20.–23.11.2026 | 40 min | Asif |
| FB-17 | Mitarbeiter 6 (wie FB-11, FB-15) | Einzelhandel, Vollzeit | Aufgabenbasierter Test (M1–M2) | 20.–23.11.2026 | 20 min | Asif |
| FB-18 | Planer 1 (wie FB-01, FB-08, FB-12) | Einzelhandel, 16–30 MA | Aufgabenbasierter Test (P1–P3) | 20.–23.11.2026 | 65 min | Anil |
| FB-19 | Mitarbeiter 5 (wie FB-09, FB-13) | Einzelhandel, Vollzeit | Aufgabenbasierter Test (M1–M2) | 20.–23.11.2026 | 15 min | Anil |
| FB-20 | Planer 4 (neu) | Dienstleistung | Aufgabenbasierter Test (P1–P3) | 20.–23.11.2026 | 25 min | Bennet |
| FB-21 | Mitarbeiter 4 (wie FB-07) | Dienstleistung, Werkstudent | Aufgabenbasierter Test (M1–M2) | 20.–23.11.2026 | 10 min | Bennet |
| FB-22 | Planer 2 (wie FB-16) | Einzelhandel, 5–15 MA | Aufgabenbasierter Test (P1–P4) | 03.12.2026 | 29 min | Mahdi |
| FB-23 | Mitarbeiter 6 (wie FB-17) | Einzelhandel, Vollzeit | Aufgabenbasierter Test (M1) | 03.12.2026 | 10 min | Mahdi |
| FB-24 | Planer 1 (wie FB-18) | Einzelhandel, 16–30 MA | Aufgabenbasierter Test (P1–P4) | 03.12.2026 | 45 min | Anil |
| FB-25 | Mitarbeiter 5 (wie FB-19) | Einzelhandel, Vollzeit | Aufgabenbasierter Test (M1) | 03.12.2026 | 5 min | Anil |
| FB-26 | Planer 4 (wie FB-20) | Dienstleistung | Aufgabenbasierter Test (P1–P4) | 07.12.2026 | 45 min | Bennet |
| FB-27 | Mitarbeiter 4 (wie FB-21) | Dienstleistung, Werkstudent | Aufgabenbasierter Test (M1) | 07.12.2026 | 10 min | Bennet |

**Einschränkungen:** Die Planer kommen überwiegend aus dem Einzelhandel; seit Runde 4 ist ein
Dienstleistungsbetrieb beteiligt (FB-20, FB-26). Insgesamt wurden zehn Personen aus fünf Betrieben befragt,
sieben davon mehrfach. Bis Runde 3 kamen die meisten Rückmeldungen als Fragebogen. Zu den Planerfragen der Runde 1 liegen keine
Originalnotizen vor. Runde 3 hat nur zwei Planer – bei 1 : 1-Widersprüchen entscheidet
der Product Owner (Abschnitt 4). In Runde 4 waren die Antworten zur Aufgabe M2 nicht auswertbar (aus der Erinnerung statt in der App, von der Betreuung eingetragen); zwei Betriebe nutzten denselben Demomonat. Details und Konsequenzen stehen in `docs/testing/nutzertests/ergebnisse_p5.md`, Abschnitt 5. In Runde 5 widersprechen sich bei einzelnen Personen Angabe und Screenshot (Konto von FB-24, Zeitangaben von FB-26); die Auswertung folgt dann dem Screenshot (`ergebnisse_p6.md`, Abschnitt 5).

## 3 Ergebnisse und Konsequenzen

### Runde 1 – Erhebung (FB-01 bis FB-07)

| Quelle | Rückmeldung | Konsequenz | Umsetzung |
|---|---|---|---|
| Planer (FB-01/02/06), 3 von 3 | Priorität 1–3 je Slot „sehr sinnvoll“ | REQ-06, REQ-08 (MVP) | Prototyp, PR #1 |
| Planer (FB-01/02/06), 3 von 3 | Arbeitszeitgesetz zwingend | REQ-12 → nach Feedback P2 Rahmenbedingung RB-01 | PR #31 |
| Planer (FB-01/02/06), 3 von 3 | Plan muss manuell korrigierbar sein | REQ-11 Must, Sprint 1 | PR #41, #42 (DEF-01) |
| Planer (FB-01/02/06) | faire Rotation gewünscht | REQ-16 Fairness-Historie (später) | Backlog #7 |
| Planer (FB-01/02/06) | Zustimmung von Geschäftsführung/Zentrale nötig | REQ-18 Genehmigung (Could), RB-04 | Backlog #9 |
| Mitarbeitende (FB-03/04/05/07), 4 von 4 | Smartphone-Nutzung | QR-02 mobile Eingabe ab 360 px | Prototyp, UI-Test |
| Mitarbeitende (FB-03/04/05/07), 3 von 4 | Verfügbarkeiten nur für den Chef, Datenschutz | QR-03 Zugriffsschutz, QR-04 ohne Pflichtgründe, RB-02 | Prototyp, Tests |
| Mitarbeitende (FB-03/04/05/07) | Plan 1–2 Wochen vorher; Frist 2–4 Wochen vorher | REQ-05 Abgabefrist, REQ-15 Veröffentlichung | PR #29 (Frist), PR #41 (REQ-15) |
| Alle (FB-01 bis FB-07) | Schichttausch und Krankmeldung fehlen | REQ-19, REQ-20 (später) | Backlog #10, #11 |

### Runde 2 – Prototyp (FB-08 bis FB-11)

| Quelle | Rückmeldung | Konsequenz | Umsetzung |
|---|---|---|---|
| Planer (FB-08, FB-10) | sonntags gelegentlich geöffnet | REQ-22 Öffnungstage (neu, Sprint 1) | PR #32 |
| Planer (FB-08, FB-10), 1 : 1 | Plan nach Frist **bzw.** erst wenn alle abgegeben haben | ABW-01 entschieden: Frist bleibt Soll, zusätzlich frühere Erzeugung bei vollständiger Abgabe (REQ-05 AK 4) | PR #29 |
| Planer (FB-08, FB-10) | nächste Funktionen: ArbZG (5 Punkte), Veröffentlichung, manuelle Korrektur (je 3) | Sprint 1 bestätigt (RB-01, REQ-11); REQ-15 zuerst in Sprint 2 | PR #31, #2 |
| Mitarbeitende (FB-09, FB-11) | Monatseingabe dauert über 10 Minuten | REQ-23 Wochenmuster (neu); QR-05 im Nutzertest messen | Backlog #13 (Sprint 2) |
| Mitarbeitende (FB-09, FB-11) | keine Gründe, nur Chef sieht Angaben „sehr wichtig“ | QR-03, QR-04, RB-02 bestätigt | Prototyp |
| Planer (FB-08, FB-10) | Planansicht, unbesetzte Schichten, Bedarf verständlich | REQ-04, REQ-09, REQ-10 validiert | Prototyp |

### Runde 3 – Sprint-1-Inkrement (FB-12 bis FB-15)

**Planer (FB-12, FB-14)**

| Frage | FB-12 (Planer 1) | FB-14 (Planer 2) | Ergebnis | Konsequenz |
|---|---|---|---|---|
| Abgabefrist mit Sperre und früherer Erzeugung | passt genau so | passt genau so | 2 von 2 bestätigt | ABW-01 validiert (PR #29) |
| Frist vor Monatsbeginn | 7 Tage | 14 Tage | unterschiedlich | keine Änderung: Frist bleibt frei wählbar (REQ-05) |
| Mitarbeitende anlegen (Vertragsart, Stunden, Qualifikationen) | reicht so | reicht so | 2 von 2 bestätigt | ABW-02 validiert (PR #30) |
| ArbZG-Prüfung in der Planerzeugung (unbesetzt statt Verstoß) | genau richtig | genau richtig | 2 von 2 bestätigt | RB-01 als harte Regel validiert (PR #31) |
| Feiertage markiert, Sonntage einzeln öffnen | passt | passt | 2 von 2 bestätigt | RB-03 und REQ-22 validiert (PR #31, #32) |
| Manuelle Korrektur mit Regelverstoß | **komplett blockieren** | **Warnung, Änderung möglich** | Widerspruch 1 : 1 | PO-Entscheidung E-01 (Abschnitt 4) → REQ-11 |
| Ausprobieren im eigenen Betrieb | ja | ja | 2 von 2 positiv | – |
| Was fehlt für den echten Einsatz? | keine Angabe | „nichts“ | – | – |

**Mitarbeitende (FB-13, FB-15)**

| Frage | FB-13 (Mitarbeiter 5) | FB-15 (Mitarbeiter 6) | Ergebnis | Konsequenz |
|---|---|---|---|---|
| Sperre nach Fristablauf | fair | fair, wenn ich vorher erinnert werde | 2 von 2 akzeptiert | REQ-24 Erinnerung (neu, #33) |
| Kanal für Erinnerung | Push-Nachricht | E-Mail | beide Kanäle | REQ-24 mit Kanalwahl |
| Keine Einteilung bei < 11 h Ruhezeit | möchte selbst entscheiden | gut so | 1 : 1 | PO-Entscheidung E-02: keine Änderung (RB-01) |
| Information über Änderungen des Chefs | ja, gesammelt | ja, sofort | 2 von 2 gewünscht | REQ-25 Benachrichtigung mit Einstellung (neu, #34) |
| Lieber als bisheriges Verfahren | eher ja | ja | 2 von 2 positiv | – |
| Weitere Wünsche | „bis jetzt gar nicht“ | „nichts“ | – | – |

### Runde 4 – Aufgabenbasierter Nutzertest (FB-16 bis FB-21)

Umsetzung des Feedbacks aus P4 (Prof. Petersen: Feedback künftig über Aufgaben auf der Website erheben). Drei Planungspersonen und drei Mitarbeitende lösten ohne Hilfe Aufgaben in der Online-Demo. Messwerte vollständig in `docs/testing/nutzertests/ergebnisse_p5.md`.

| Aussage / Messung | FB-16 / FB-17 | FB-18 / FB-19 | FB-20 / FB-21 | Ergebnis | Konsequenz |
|---|---|---|---|---|---|
| Alle Aufgaben ohne Hilfe gelöst (P1–P3, M1) | ja | ja | ja | 12 von 12 | Kernabläufe validiert |
| Monatsplanung P1–P3 (QR-06 ≤ 30 min) | 40 min | 65 min | 25 min | 1 von 3 | QR-06 nicht erfüllt → K2, Neumessung in P6 |
| 10 Verfügbarkeiten eintragen (QR-05 ≤ 5 min) | 10 min | 5 min | 5 min | 2 von 3 | weiter beobachten (P6) |
| „Musste erst einmal durchgucken, wo was kommt“ | Planer | Planer, Mitarbeiter | Planer | 4 von 6 | K2 „Nächste Schritte“ (#51) |
| Wochenwechsel erfordert zusätzlich „Anzeigen“ | – | Planer | – | 1 von 6 | K1 sofortige Aktualisierung (#50) |
| Gesamtzahl vs. Kassenqualifikation unklar | – | Planer | – | 1 von 6 | K3 Hinweis im Bedarfsformular (#52) |
| Veröffentlichen braucht mehrere Schritte | – | Planer | – | 1 von 6 | K4 keine Änderung (E-04) |
| Schichten in den Kalender übernehmen | – | – | Mitarbeiter | 1 von 6 | K5 REQ-26 (Could, #53) |
| „Müsste es in der Praxis testen“ | – | – | Planer | 1 von 3 Planern | K6 Planungsdurchlauf mit realitätsnahen Daten in P6 |
| Funktionen erfüllen Anforderungen (1–7) | 5 / 5 | 6 / 6 | 4 / 6 | Ø 5,3 | Ziel ≥ 5 erfüllt |
| Einfach zu benutzen (1–7) | 6 / 6 | 5 / 5 | 5 / 6 | Ø 5,5 | Ziel ≥ 5 erfüllt |
| Was fehlt für den Einsatz? | „nichts“ / „nichts“ | „nichts Wesentliches“ / „nichts“ | Praxistest / Kalender | – | K5, K6 |

**Nachtrag M2 (03.12.2026, dieselben Mitarbeitenden).** Im ersten Durchgang war M2 nicht auswertbar, weil die Antworten aus der Erinnerung kamen (`ergebnisse_p5.md`, Abschnitt 5). In der Wiederholung mit eigenem Konto je Person und ohne Beispielantworten lösten alle drei die Aufgabe vollständig richtig.

| Aussage / Messung | FB-17 | FB-19 | FB-21 | Ergebnis | Konsequenz |
|---|---|---|---|---|---|
| Eigene Schichten 09.–14.11. richtig benannt | 6 von 6 Tagen | 6 von 6 Tagen | 6 von 6 Tagen | 3 von 3, TC-M-02 bestanden | Ansicht „Meine Schichten“ bleibt unverändert |
| Dauer / SEQ (1–7) | 3 min / 7 | 2 min / 7 | 4 min / 7 | sehr leicht | – |
| Was war unklar? | „nichts“ | „nichts“ | „nichts“ | – | – |
| Screenshot als Nachweis | fehlt | fehlt | fehlt | 0 von 3 | P6: Screenshot als Pflichtfeld, Bogen nur mit Screenshot annehmen |

### Runde 5 – Nutzertest P6 (FB-22 bis FB-27)

Dieselben sechs Personen lösten dieselben Aufgaben wie in Runde 4, diesmal mit eigenem Konto und eigenem Monat je Person; die Planungspersonen ergänzten in Aufgabe P4 den realistischen Bedarf ihrer Filiale (K6). Messwerte, Screenshots und Abweichungen vollständig in `docs/testing/nutzertests/ergebnisse_p6.md`.

| Aussage / Messung | FB-22 / FB-23 | FB-24 / FB-25 | FB-26 / FB-27 | Ergebnis | Konsequenz |
|---|---|---|---|---|---|
| Alle Aufgaben ohne Hilfe gelöst (P1–P3, M1) | ja | ja | ja | 12 von 12 | Kernabläufe erneut validiert |
| Monatsplanung P1–P3 (QR-06 ≤ 30 min) | 19 min (P5: 40) | 30 min (P5: 65) | 35 min | 2 von 3 (P5: 1 von 3) | Wirkung von K1–K3 belegt; K7–K9 adressieren die Restzeit in P2 |
| 10 Verfügbarkeiten eintragen (QR-05 ≤ 5 min) | 10 min | 5 min | 10 min | 1 von 3 (P5: 2 von 3) | DEF-05 beheben (#88, behoben mit #101); QR-05 bleibt offen |
| SEQ Median über P1–P3, M1 | 7, 6, 7 / 7 | 6, 4, 7 / 6 | 5, 5, 7 / 6 | Median 6 (P5: 5) | – |
| UMUX-LITE Anforderungen / einfach (Ø) | 7 / 7 · 7 / 7 | 6 / 6 · 7 / 6 | 6 / 5 · 7 / 6 | Ø 6,7 / 6,2 (P5: 5,3 / 5,5) | – |
| „Kein Dropdown, Monat musste eingegeben werden“ (Safari) | – | – | Planer, Mitarbeiterin | 2 von 6 | DEF-05 Monatsauswahl (#88, behoben mit #101) |
| Unbesetzte Schicht erst nach Wochenwechsel sichtbar | – | Planer | – | 1 von 3 Planern | K7 Kachel „Unbesetzt“ führt zur Liste (#90, umgesetzt mit #104) |
| Mix für jeden Tag einzeln umständlich | – | – | Planer | 1 von 3 Planern | K8 Backlog (#91) |
| Zulässige Person bei Korrektur ausprobieren | – | – | Planer | 1 von 3 Planern | K9 Backlog (#92) |
| Individuelle Schichtzeiten gewünscht | – | Planer | – | 1 von 3 Planern | K10 Backlog (#93), Vorlagen bereits frei definierbar |
| Kalenderexport gewünscht | – | Mitarbeiter | – | 1 von 3 (2. Nennung nach FB-21) | REQ-26 bestätigt (#53) |
| Plan aus P4 so veröffentlichen? | mit kleinen Änderungen | mit kleinen Änderungen | ja | 1 × ja, 2 × kleine Änderungen | K6 erfüllt; Änderungen = K10 bzw. Besetzung mit drei Personen (mit Mix abbildbar) |
| Was fehlt für den Einsatz? | – / – | individuelle Schichtzeiten / Kalender | Datenschutz, Fehlerfreiheit / „wirkt praxistauglich“ | – | K10, REQ-26; RB-02 und Testbericht P6 |

## 4 Entscheidungen des Product Owners

**E-01 Manuelle Korrektur bei Regelverstoß (09.11.2026, FB-12 vs. FB-14)**
Gesetzliche Verstöße (RB-01) werden bei der manuellen Korrektur **blockiert**; weiche
Hinweise (Person nicht verfügbar, nur Priorität 3, Urlaub, fehlende Qualifikation)
erscheinen als **Warnung**, die Änderung ist möglich.
*Begründung:* RB-01 ist eine nicht verhandelbare Rahmenbedingung; beide Planer halten
die harte Prüfung bei der Planerzeugung für „genau richtig“. Planer 1 ist damit vollständig,
Planer 2 für alle zulässigen Änderungen erfüllt. *Folge:* zwei zusätzliche
Akzeptanzkriterien in REQ-11 (Kommentar in Issue #2).

**E-02 Ruhezeit selbst bestimmen (09.11.2026, FB-13)**
Der Wunsch, trotz weniger als 11 Stunden Ruhezeit eingeteilt zu werden, wird **nicht
umgesetzt**. *Begründung:* § 5 ArbZG gilt zwingend; Beschäftigte können darauf nicht
verzichten. Die Rückmeldung bleibt hier dokumentiert; RB-01 bleibt unverändert.

**E-03 Neue Anforderungen aus Runde 3 (09.11.2026)**
REQ-24 „Erinnerung vor Ablauf der Abgabefrist“ (Should, Sprint 3, #33) und
REQ-25 „Benachrichtigung bei Planänderungen“ (Could, später nach REQ-15, #34).

**E-04 Konsequenzen aus dem Nutzertest P5 (23.11.2026, FB-16 bis FB-21)**
K1–K3 werden vor P6 umgesetzt (#50, #51, #52), weil sie die Erstnutzung erleichtern und QR-06 verfehlt wurde. K4 (mehrstufiges Veröffentlichen) wird **nicht geändert**: Die Vorschau mit Bestätigung verhindert, dass ein unvollständiger oder veralteter Plan versehentlich an alle Mitarbeitenden geht (REQ-15); zwei von drei Planungspersonen fanden P3 unproblematisch. K5 wird als REQ-26 „Kalenderexport“ (Could, später, #53) aufgenommen. K6: In P6 durchläuft eine Planungsperson einen vollständigen Monat mit realitätsnahen Daten.

**E-05 Konsequenzen aus dem Nutzertest P6 (08.12.2026, FB-22 bis FB-27)**
DEF-05 (Monatsauswahl in Safari, #88), DEF-06 („1 Positionen“, #89) und K7 (Kachel „Unbesetzt“ führt direkt zur Liste, #90) werden **vor P7** umgesetzt. K8 (Mix für die ganze Woche, #91), K9 (nur geeignete Personen bei der Korrektur, #92) und K10 (abweichende Schichtzeiten je Tag, #93) kommen in den **Backlog** (Could, nach dem Projekt); K11 bestätigt REQ-26 (#53). *Begründung:* DEF-05 und DEF-06 sind echte Defekte mit geringem Aufwand, DEF-05 betrifft alle Safari-Nutzenden auf dem Mac. K7 setzt bei P2 an, der schwierigsten Aufgabe in P6, und ist klein. K8 und K9 wären Komfortfunktionen mit größerem Aufwand; der Kernablauf gelingt ohne sie (P1 und P2 von allen gelöst). In der verbleibenden Woche bis zur Abgabe hat die Behebung von Defekten Vorrang. QR-05 wird nicht nachträglich als erfüllt gewertet; mit DEF-05 wird die eindeutig belegte Ursache behoben. *Umsetzung:* DEF-05 mit PR #101, DEF-06 und K7 mit PR #104 (beide am 14.12.2026 gemergt).

## 5 Rückverfolgbarkeit Feedback → Anforderung → Umsetzung → Test

| Feedback | Anforderung | Pull Request | Tests (Auswahl) |
|---|---|---|---|
| FB-03/04/05/07, FB-08/10 | REQ-05, REQ-07 AK 2 (ABW-01) | #29 | `DeadlineTests` (8 Tests) |
| FB-01/02/06 | REQ-02 (ABW-02) | #30 | `EmployeeManagementTests` (5 Tests) |
| FB-01/02/06, Feedback P2 | RB-01, RB-03 | #31 | `ArbZGRuleTests`, `ArbZGPlanningTests`, `HolidayCalendarTests` |
| FB-08, FB-10 | REQ-22 | #32 | `OpeningDayTests` (4 Tests) |
| FB-01/02/06, FB-12/14 | REQ-11 (+ E-01) | #41, #42 (DEF-01) | `ManualCorrectionTests`, Akzeptanztest `Req11CorrectionTests` |
| FB-03/04/05/07 | REQ-15 (Veröffentlichung, Hinweis < 14 Tage) | #41, #66 (DEF-02) | `PublicationTests`, `PublicationLeadTimeTests`, Akzeptanztest `Req15PublicationTests` |
| FB-13, FB-15 | REQ-24, REQ-25 | – | Backlog |
| FB-16, FB-18 bis FB-20 | K1–K3 (#50–#52), QR-06 | #76, #81/#82, #84 | TC-K-114, TC-A-K2-1 bis TC-A-K2-4, TC-A-K3-1, TC-UI-11 bis TC-UI-13; Neumessung in P6: QR-06 2 von 3 (`ergebnisse_p6.md`) |
| FB-21 | REQ-26 (#53) | – | Backlog |
| FB-17, FB-19, FB-21 (Nachtrag M2) | REQ-10, REQ-15, QR-02 | – (keine Änderung nötig) | TC-M-02 bestanden; Unit-Tests TC-U-107 bis TC-U-114 (`published_timetable`) |
| FB-26, FB-27 | DEF-05 (#88), QR-05 | #101 | Unit `MonthNavigationTests` (3 Tests), Akzeptanz `MonthSelectionTests`, UI `test_month_selection_and_navigation`; Neumessung QR-05 steht aus |
| FB-22, FB-24, FB-26 (Screenshots) | DEF-06 (#89) | #104 | Akzeptanz `CountTextTests`, `OneUnfilledPositionTests` |
| FB-24 | K7 (#90), QR-06 | #104 | Akzeptanz `test_unfilled_tile_links_to_all_weeks_before_plan_table` |
| FB-26 | K8 (#91), K9 (#92) | – | Backlog |
| FB-24 | K10 (#93) | – | Backlog |
| FB-21, FB-25 | REQ-26 (#53) | – | Backlog |

Die vollständige Liste aller Anforderungen mit Quellen steht im Anforderungsdokument
(Abschnitt 10, Rückverfolgbarkeit).
