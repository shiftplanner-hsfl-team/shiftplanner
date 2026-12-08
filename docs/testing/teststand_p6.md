# Testbericht P6 – Nutzertests & Reifegrad

Verantwortlich: Anil Duth (Qualitätssicherung) · Stand: 08.12.2026 (Version 2: Abschnitt 5.2 mit den Ergebnissen des Nutzertests P6, Defekte DEF-05 und DEF-06 ergänzt) · Grundlage: `testkonzept.md`, `testfaelle.md` (v1.4), `review_richtlinie.md`, `teststand_p5.md`

Dieser Bericht fasst den Teststand zu P6 zusammen. Gegenüber P5 setzt er das Feedback von Prof. Petersen um, dass die Unit-Tests die zahlenmäßig größte Teststufe sein müssen, und dokumentiert die seit P5 umgesetzten Verbesserungen aus dem Nutzertest (K1–K3). Alle Zahlen stammen aus dem zitierten CI-Lauf, einer lokalen Gegenprobe mit demselben Commit bzw. den verlinkten Dokumenten.

## 1 Testobjekt und Testlauf

| Feld | Wert |
|---|---|
| Testobjekt | `main`, Commit `af9ee68` (nach PR #80), Online-Demo https://shiftplanner-demo-93eu.onrender.com (Deploy vom 03.12.2026) |
| CI-Lauf | GitHub Actions, Lauf 47161084652 vom 03.12.2026, 18:19 Uhr – **erfolgreich** |
| Jobs | `test` (Ruff, Django-Checks, Migrationsprüfung, Unit-Tests als eigener Schritt, Backend mit SQLite inkl. Abdeckung, Browser mit Chromium) · `Backend mit PostgreSQL` (PostgreSQL 18) |
| Lokale Gegenprobe | 03.12.2026, gleicher Commit: 291 Backendtests, OK |

## 2 Ergebnisse je Teststufe

| Stufe | Testfälle | bestanden | fehlgeschlagen | Änderung seit P5 |
|---|---|---|---|---|
| Unit (TC-U) | **125** | 125 | 0 | **+105** (PR #78) |
| Komponente (TC-K) | 118 | 118 | 0 | +5 (PR #76, #83) |
| Akzeptanz automatisiert (TC-A) | 48 | 48 | 0 | +5 (PR #81/#82, #84) |
| **Backend gesamt** | **291** | **291** | **0** | +115 |
| Oberfläche (TC-UI) | 13 | 13 | 0 | +3 (PR #76, #81/#82) |
| **Automatisiert gesamt** | **304** | **304** | **0** | P5: 186 |

**Testpyramide:** Seit PR #78 ist die Unit-Ebene mit 125 Tests die größte Stufe, vor 118 Komponenten-, 48 Akzeptanz- und 13 Oberflächentests. Jede öffentliche Methode aus `rules.py`, `services.py`, `autofill.py`, `corrections.py`, `publications.py`, `forms.py`, den Hilfsfunktionen in `views.py` und dem Template-Filter hat mindestens einen eigenen Unit-Test (TC-U-21 bis TC-U-125, `testfaelle.md` Abschnitt 1.3). Die Unit-Tests laufen ohne Datenbank in rund einer Sekunde und erscheinen in der CI als eigener Schritt „Unit-Tests (Basis der Testpyramide, ohne Datenbank)“, damit ihre Anzahl im Protokoll direkt sichtbar ist.

Die 291 Backendtests verteilen sich auf `apps/planning/tests.py` (110, davon 6 Unit-Tests), `apps/planning/test_companies.py` (14), `tests/unit/` (119) und `tests/acceptance/` (48). **Alle 43 Akzeptanzkriterien der umgesetzten Anforderungen und die 5 neuen Akzeptanztests zu K2/K3 sind bestanden.**

## 3 Abdeckung (strukturbasierter Test)

| Messgröße (`coverage.py`, App `apps`, ohne Migrationen und `tests.py`) | P5 (23.11.) | **P6 (03.12.)** |
|---|---|---|
| Anweisungsabdeckung | 97,3 % (1.305 von 1.341) | **97,7 %** (1.349 von 1.381) |
| Zweigabdeckung | 93,3 % (321 von 344) | **93,8 %** (332 von 354) |
| Kombinierter Wert (Anzeige in CI, `fail_under = 90`) | 96 % | **97 %** |

Die Unit-Tests allein erreichen 54 % Anweisungsabdeckung. Das ist erwartet: Sie prüfen die Logik der einzelnen Methoden ohne Datenbank; das Lesen und Schreiben der Datenbank (z. B. `generate_plan`, `publish_plan`) prüfen die Komponententests.

## 4 Defekte

| ID | Beschreibung | gefunden durch | Schwere | Status | Ticket / Nachweis |
|---|---|---|---|---|---|
| DEF-01 | Manuelle Korrektur bricht unter PostgreSQL mit HTTP 500 ab | Online-Demo (11.11.) | hoch | behoben (PR #42) | #63 |
| DEF-02 | Kein Hinweis bei Veröffentlichung < 14 Tage vor Planbeginn | Akzeptanztest TC-A-15-1b | mittel | behoben (PR #66) | #64 |
| DEF-03 | UI-Test `test_mobile_360_and_keyboard_login` schlägt sporadisch fehl | CI (P4) | gering | offen, beobachtet; im Lauf 47161084652 bestanden | #39 |
| **DEF-04** | Die neue Startseite („Nächste Schritte“, K2) wertete „Unbesetzte Schichten prüfen“ nur als erledigt, wenn **keine** Position unbesetzt war. Bei zulässigen unbesetzten Schichten (REQ-09) hätte der Button „Nächster Schritt“ die Planung dauerhaft zu den offenen Positionen statt zum Veröffentlichen geführt – im Nutzertest P6 genau in Aufgabe P3. | **Code-Review** zu PR #82 (03.12.2026, Asif) | mittel | **behoben** (PR #84, 03.12.2026) vor dem Deploy für den Nutzertest | Review-Kommentar #82; Regressionsschutz TC-A-K2-3, TC-A-K2-4 |
| **DEF-05** | Monatsauswahl (`<input type="month">`) zeigt in Safari auf dem Mac keine Auswahl, nur ein Textfeld; der Monat muss im Format `JJJJ-MM` eingetippt werden | **Nutzertest P6** (NT-M3, NT-P3, 07.12.) | mittel | offen, Behebung vor P7 (E-05) | #88 |
| **DEF-06** | Kachel „Unbesetzt“ zeigt „1 Positionen“ | Nutzertest P6 (Screenshots aller Planungspersonen) | gering | offen, Behebung vor P7 (E-05) | #89 |

**Bedeutung von DEF-04:** Der Fehler wurde nicht durch einen Test, sondern durch ein Review nach der Prüfliste in `review_richtlinie.md` gefunden: Die Prüfung „Verhalten entspricht der Anforderung“ (REQ-09 erlaubt unbesetzte Schichten) deckte eine Lücke auf, die die vorhandenen Tests nicht abfragten. Er wurde am selben Tag behoben, mit zwei Akzeptanztests abgesichert und vor dem Deploy für den Nutzertest ausgeliefert. Das zeigt den Nutzen der seit P5 eingeführten Review-Richtlinie (`review_ergebnisse_p6.md`).

## 5 Akzeptanztests mit Nutzenden

### 5.1 Wiederholung M2 (03.12.2026)

Aufgabe M2 „eigenen Schichtplan finden“ war in P5 nicht auswertbar. In der Wiederholung mit eigenem Konto je Person haben alle drei Mitarbeitenden ihre Schichten in „Meine Schichten“ vollständig richtig benannt (je 6 von 6 Tagen, 2–4 min, SEQ 7). **TC-M-02 bestanden (3 von 3).** Einschränkung: Screenshots wurden nicht eingereicht; Details in `nutzertests/ergebnisse_p5.md`, Abschnitt 6.

### 5.2 Nutzertest P6 (05.–07.12.2026)

Durchführung nach `nutzertests/testplan_nutzertests.md` (v2.0) am 03. und 07.12.2026: dieselben sechs Personen wie in P5, eigenes Konto und eigener Monat je Person, Screenshot als Pflicht. Vollständige Auswertung mit Abweichungen in `nutzertests/ergebnisse_p6.md`.

| Ergebnis | P5 | P6 | Ziel | bewertet |
|---|---|---|---|---|
| Aufgaben ohne Hilfe gelöst (P1–P3, M1) | 12 von 12 | **12 von 12** | alle | **erfüllt** |
| QR-05: 10 Verfügbarkeiten in ≤ 5 min | 2 von 3 | **1 von 3** (10 / 5 / 10 min) | alle | **nicht erfüllt** |
| QR-06: Monatsplanung P1–P3 in ≤ 30 min | 1 von 3 | **2 von 3** (19 / 30 / 35 min) | alle | **teilweise**, deutlich verbessert |
| Schwierigkeit je Aufgabe (SEQ, Median) | 5 | **6** | ≥ 5 | **erfüllt** |
| UMUX-LITE „erfüllt Anforderungen“ / „einfach“ | 5,3 / 5,5 | **6,7 / 6,2** | ≥ 5 | **erfüllt** |
| P4 Praxistest (K6): Plan so veröffentlichen? | – | **1 × ja, 2 × mit kleinen Änderungen** | dokumentiert | **erfüllt** |
| Screenshots als Nachweis | 0 | **7 von 9** | alle | weitgehend |

**Bewertung:** Die Verbesserungen K1–K3 sind wirksam: P1 (in P5 schwierigste Aufgabe) und P3 werden jetzt als leicht bewertet, QR-06 ist in zwei statt einem von drei Fällen erfüllt, und das Gesamturteil stieg deutlich. QR-05 wird verfehlt; eine eindeutig belegte Ursache ist DEF-05. Neue Befunde: zwei Defekte (DEF-05, DEF-06) und sechs Verbesserungsvorschläge (K7–K12), davon DEF-05, DEF-06 und K7 vor P7 umzusetzen (PO-Entscheidung E-05, `docs/feedback/feedback.md`). Einschränkungen: Bei NT-P2 zeigen die Screenshots ein anderes Konto als angegeben, bei NT-P3 fehlt der Screenshot nach P2, und bei Deichmann wurde der Plan vor der Abgabe der Mitarbeiterin erzeugt.

## 6 Statische Prüfungen

| Prüfung | Ergebnis | Nachweis |
|---|---|---|
| Statische Analyse (Ruff) | ohne Befund in jedem CI-Lauf; Merge nur bei grünem CI | `CONTRIBUTING.md`, Abschnitt 4 |
| Code-Reviews seit P5 (#56 bis #84) | 17 von 18 PRs in `main` mit Freigabe durch eine andere Person, davon 15 mit Kommentar; 1 Befund mittel (DEF-04) | `review_ergebnisse_p6.md` |
| Inspektion Entwurfsdokumente | P5: 16 Befunde, alle behoben (#60, #71); P6: Verteilungsdiagramm ergänzt (Mahdi) | `review_ergebnisse_p5.md`, Abschnitt 2 |

## 7 Bewertung gegen die Endekriterien (Testkonzept, Abschnitt 7)

| Endekriterium | Stand | erfüllt? |
|---|---|---|
| Alle Testfälle des Katalogs ausgeführt und dokumentiert | 304 automatisiert ausgeführt; TC-M-01 bis TC-M-05 und K6 mit Nutzenden ausgeführt (12 von 12 gelöst) | **ja** |
| Alle Akzeptanzkriterien der umgesetzten Anforderungen bestanden | 43 von 43 sowie 5 von 5 zu K2/K3 | **ja** |
| Zweigabdeckung `planning` ≥ 90 % | 93,8 % | **ja** |
| Kein offener Fehler „kritisch“ oder „hoch“ | DEF-01, DEF-02, DEF-04 behoben; offen DEF-03 (gering), DEF-05 (mittel), DEF-06 (gering) | **ja** |
| Verbleibende Fehler mit Begründung dokumentiert | Abschnitt 4 | **ja** |

**Gesamtbewertung:** Die Testpyramide hat jetzt die geforderte Form: Unit-Tests bilden mit 125 Testfällen die breiteste Stufe. Alle 304 automatisierten Tests sind auf beiden Datenbanken und im Browser grün, die Abdeckung liegt bei 97,7 % der Anweisungen und 93,8 % der Zweige. Ein Defekt (DEF-04) wurde durch ein Review gefunden und vor dem Nutzertest behoben; der Nutzertest fand zwei weitere (DEF-05, DEF-06), die vor P7 behoben werden. Der Nutzertest P6 zeigt die Wirkung von K1–K3 (QR-06 2 von 3, SEQ-Median 6, UMUX-LITE 6,7 / 6,2); QR-05 bleibt verfehlt.

## 8 Nächste Schritte bis P7 (16.12.2026)

| Nr. | Maßnahme | Verantwortlich | Termin |
|---|---|---|---|
| N1 | Ergebnisse Nutzertest P6 eintragen (Abschnitt 5.2), Konsequenzen als Issues | Anil, Asif | erledigt 08.12. (#88–#93) |
| N1a | DEF-05, DEF-06 und K7 beheben, mit Tests (E-05) | Bennet | vor P7 |
| N2 | Render-Datenbank vor Ablauf erneuern bzw. umstellen (Ablauf ca. 30 Tage nach Erstellung) | Bennet | nach dem Nutzertest, vor P6 |
| N3 | DEF-03 (instabiler UI-Test) analysieren und beheben oder begründet schließen | Anil, Bennet | bis 16.12. |
| N4 | Review-Kennzahlen vor P7 erneut erheben | Anil | bis 16.12. |
| N5 | Testbericht P7 als Grundlage für `<lead>_testing.pdf` | Anil | 16.12. |

## Literatur

- ISTQB (2023): *Certified Tester Foundation Level Syllabus*, Version 4.0.
- Cohn, M. (2009): *Succeeding with Agile: Software Development Using Scrum*. Addison-Wesley (Testpyramide).
