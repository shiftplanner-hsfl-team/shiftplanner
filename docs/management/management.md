# Management-Dokumentation ShiftPlanner

Stand: 16.12.2026 (Abschlussversion zu P7 und Projektabgabe) · PDF: `asif_management.pdf`


| | |
|---|---|
| **Hauptverantwortlich** | Muhammed Asif Shahul Hameed (Management, Product Owner) |
| **Autorinnen und Autoren (Anteil)** | Muhammed Asif Shahul Hameed 70 %, Bennet Schalow 10 %, Anil Duth 10 %, Mahdi Fazeli 10 % |
| **Projekt-Boards** | Produkt-Board https://github.com/orgs/shiftplanner-hsfl-team/projects/1 · Management-Board https://github.com/orgs/shiftplanner-hsfl-team/projects/2 (öffentlich, Abschnitt 8) |

Dieses Dokument ist das Reflexionsdokument der Rolle Management. Es beschreibt die eingesetzten Praktiken und wo sie in unseren Arbeitsprodukten sichtbar sind (Abschnitt 1), Planung und tatsächlichen Verlauf der Sprints (2), die Werkzeuge (3), aufgetretene Probleme mit ihren Lösungen (4), die Projektstatistik (5), den Einsatz von KI (6) und die Reflexion des gesamten Projekts (7).

## 1 Vorgehensmodell und Praktiken

Wir arbeiten hybrid: Scrum gibt den Rahmen vor, Praktiken aus Extreme Programming (XP) sichern die Codequalität, und eine Lean-Startup-Feedbackschleife stellt sicher, dass wir das Richtige bauen. Agile Praktiken werden in der Praxis meist kombiniert und an den Kontext angepasst, statt eine Methode vollständig zu übernehmen (Petersen & Wohlin 2009). Für ein kleines studentisches Team ohne vorgegebenen Kunden, das alle zwei Wochen einen lauffähigen Stand zeigen muss, passt diese Kombination: Scrum liefert Takt und Transparenz (Schwaber & Sutherland 2020), XP die technischen Disziplinen (Beck & Andres 2004) und Lean Startup die systematische Prüfung unserer Annahmen an realen Kundinnen und Kunden (Ries 2011).

Die Entscheidungen trifft das Team gemeinsam; bei Widersprüchen im Kundenfeedback entscheidet der Product Owner mit schriftlicher Begründung (E-01 bis E-05 in `docs/feedback/feedback.md`).

| Praxis | Umsetzung bei uns | Begründung | Nachweis im Repository |
|---|---|---|---|
| Sprints (Scrum) | Zweiwöchige Sprints als GitHub-Milestones, seit dem Feedback zu P1 unabhängig von den Präsentationsterminen | Fester Takt mit lieferbarem Inkrement (Schwaber & Sutherland 2020) | Milestones Sprint 1–3 (Sprint 3 erst am 11.12.2026 angelegt); Abschnitt 2 |
| Product Backlog mit zwei Boards | Produkt-Board (Anforderungen, Defekte) und Management-Board (Aufgaben, Dokumente), getrennt nach dem Feedback zu P2 | Fortschritt jederzeit sichtbar; Produkt- und Projektarbeit nicht vermischt | GitHub Projects (öffentlich: Produkt-Board https://github.com/orgs/shiftplanner-hsfl-team/projects/1, Management-Board https://github.com/orgs/shiftplanner-hsfl-team/projects/2); Issues mit Vorlagen `.github/ISSUE_TEMPLATE/` |
| User Stories mit Akzeptanzkriterien | Gegeben–Wenn–Dann je Anforderung, verbunden mit Use Cases | Testbare Anforderungen (Cohn 2004) | Anforderungsdokument, Abschnitte 5–9 |
| Feedbackschleife (Lean Startup) | Fünf Runden mit realen Planungspersonen und Mitarbeitenden, zuletzt aufgabenbasierte Nutzertests auf der Online-Demo | Annahmen früh an realen Nutzenden prüfen (Ries 2011) | `docs/feedback/feedback.md` (FB-01 bis FB-27, E-01 bis E-05) |
| Coding-Standards (XP) | Zwölf Regeln CS-01 bis CS-12, automatisch geprüft | Einheitlicher, für alle lesbarer Code (Beck & Andres 2004); Regeln ohne Werkzeug verfallen (Smit et al. 2011) | `CONTRIBUTING.md`, `pyproject.toml`, Issue #22, PR #28 |
| Pull Requests mit Review | `main` ist geschützt; jede Änderung braucht einen Pull Request und eine Freigabe durch eine andere Person | Reviews finden Fehler früh und verteilen Wissen (Sadowski et al. 2018) | `CONTRIBUTING.md` Abschnitt 3; `docs/testing/review_richtlinie.md`; `review_ergebnisse_p5.md`, `review_ergebnisse_p6.md` |
| Kontinuierliche Integration (XP) | GitHub Actions prüft jeden Push: Coding-Standards, Unit-, Komponenten- und Akzeptanztests mit Abdeckung, PostgreSQL-Job, Browser-Tests | Integrationsfehler sofort sichtbar (Fowler 2006) | `.github/workflows/tests.yml` |
| Automatisierte Tests auf mehreren Ebenen | Testpyramide mit Unit-Tests als breitester Ebene (Feedback P5) | Wiederholbare Prüfung jedes Akzeptanzkriteriums | `docs/testing/testkonzept.md`, `testfaelle.md`, `teststand_p6.md` |
| Kontinuierliche Auslieferung | Jeder Stand auf `main` wird als Online-Demo bereitgestellt | Testpersonen arbeiten immer mit dem aktuellen Stand (Humble & Farley 2010) | `render.yaml`, PR #77, #82 |
| Rückverfolgbarkeit | IDs (REQ, FB, DEF, K) in Branch-Namen, Commits, PRs und Tests | Verbindung von Anforderung, Code und Test (Gotel & Finkelstein 1994) | `docs/requirements/mvp.md`, Branch-Namen wie `feature/REQ-11-plan-korrigieren` |
| Retrospektive | Reflexion am Ende jedes Sprints mit Konsequenz für den nächsten | Kontinuierliche Verbesserung (Derby & Larsen 2006) | Abschnitt 4 (Spalte „Lehre“) und Abschnitt 7 |

**Bewusst nicht eingesetzt:** Pair Programming und Test-Driven Development. Das Team arbeitet überwiegend zeitversetzt und an verschiedenen Orten; gemeinsame Programmiersitzungen waren neben dem übrigen Studium kaum planbar. Statt TDD gilt die Regel CS-11: Jede neue Funktion und jedes Akzeptanzkriterium erhält mindestens einen automatisierten Test, bevor der Pull Request gemergt wird.

## 2 Planung und Sprints

Sprints sind als Milestones im Repository abgebildet (Sprint 1 bis 3), der Arbeitsstand als Status auf den beiden Boards. Weicht ein Sprint vom Plan ab, wird der Rest im nächsten Sprint neu eingeplant oder vom Product Owner begründet zurückgestellt (Cohn 2005). Für Schätzungen haben wir in beiden Boards Felder angelegt („Story Points“ im Produkt-Board, „Aufwand (h)“ im Management-Board), sie aber nicht gepflegt; dazu Abschnitt 4.

| Sprint | Zeitraum | Ziel laut Milestone | Erreicht | Nicht erreicht → Konsequenz |
|---|---|---|---|---|
| vor Sprint 1 (P3) | 25.10.–01.11.2026 | kein Milestone: lauffähiger Prototyp und Neuaufbau von GitHub | Django-Prototyp mit REQ-01 bis REQ-10 (PR #1, 27.10.), neue Organisation `shiftplanner-hsfl-team` | Diagramme erst in Sprint 1 ins Repository übernommen (#18, #37) |
| 1 | 02.11.–15.11.2026 | MVP-Erweiterungen aus Feedbackrunde 3, Coding-Standards | ABW-01, ABW-02, RB-01/RB-03, REQ-22, REQ-11, REQ-15, Coding-Standards in CI (19 von 21 Issues) | Statistik (#25) → Sprint 2; P4-Ticket (#24) erst am 23.11. geschlossen; keine Commits in KW 45 (Abschnitt 4) |
| 2 | 16.11.–29.11.2026 | Qualität und Tests (P5), REQ-23, REQ-13 | Testkonzept, Testfallkatalog, 57 neue Tests, Abdeckungsmessung in CI, PostgreSQL in CI, Review- und Inspektionsrichtlinie, Inspektion #58, Nutzertest mit drei Betrieben (Feedback P4), DEF-01 und DEF-02 behoben, Betriebstrennung (ABW-03, #46) | **REQ-23 und REQ-13 nicht begonnen:** Qualität, Nutzertest und die vorübergehende Vertretung zweier Rollen (23.11.–02.12.) banden die Kapazität → Sprint 3 |
| 3 | 30.11.–13.12.2026 | Verbesserungen aus dem Nutzertest (#50–#52), REQ-23, REQ-13, Nutzertest P6 | K1–K3 (#76, #82, #84); DEF-04 durch Review gefunden und behoben (#84); Unit-Tests auf 125 ausgebaut, davon 105 neu (Feedback P5, #78); Wiederholung M2 (#79); Testdaten und Testplan P6 (#80, #83); Nutzertest P6 mit drei Betrieben (FB-22 bis FB-27, #94); Verteilungsdiagramm (#86); Datenbank der Demo auf Supabase umgestellt (#96, #105); DEF-05 behoben (#101), DEF-06 und K7 umgesetzt (#104); Start- und Installationsanleitung im README (#106) | **REQ-23 und REQ-13 erneut nicht begonnen:** Der Product Owner hat Defekte und Bedienprobleme aus dem Nutzertest vorgezogen (E-05), weil sie den bereits genutzten Kernablauf betreffen. Beide Anforderungen bleiben im Backlog (Anforderungsdokument, Abschnitt 6). |
| Abschluss | 14.12.–16.12.2026 | Code-Freeze (13.12.), Abschlussdokumente, P7, Abgabe | Letzte Codeänderungen am 12.12. fertiggestellt und nach Review am 14.12. gemergt (#101, #104, #105, #106); Abschlussdokumente aller Rollen, PR-Nummern nachgetragen (#110), Testdokumentation (#111), Diagramme aktualisiert und Design-Dokument (#107, #108; Befund zu #108 behoben, zu #107 bewusst offen); 16.12.: Release v1.0-abgabe, Ruleset „Abgabe-Freeze“, PR #113 ungemergt geschlossen, interne Probebewertung gegen die Rubrik; Korrekturen in einem PR (Release v1.0.1-abgabe) | Merges erst einen Tag nach dem geplanten Code-Freeze, weil Reviews am Wochenende fehlten |

**Bewertung:** Die Sprintziele für Qualität und Kundenfeedback wurden in allen Sprints erreicht, die Funktionsziele jenseits des MVP nur teilweise. Zweimal wurden REQ-13 und REQ-23 eingeplant und nicht begonnen. Wir haben unsere Kapazität neben dem übrigen Studium überschätzt und hätten die beiden Anforderungen nach Sprint 2 sofort begründet zurückstellen sollen, statt sie unverändert weiterzuschieben.

**Risiken.** Risiken und Blocker haben wir in jeder Präsentation berichtet (allgemeine Checkliste). Die folgende Übersicht fasst sie für das gesamte Projekt zusammen; Probleme, die tatsächlich eingetreten sind, beschreibt Abschnitt 4 mit Lösung und Lehre.

| Risiko | erkannt | Eintritt | Maßnahme | Stand zur Abgabe |
|---|---|---|---|---|
| R1 Infrastruktur an einem einzelnen Konto | 13.10. (bei Eintritt) | eingetreten (Oktober): GitHub-Konto gesperrt | Neue Organisation (eingerichtet von Bennet); Administration des Repositorys durch mehr als eine Person | behoben |
| R2 Ausfall einer Rolle | 23.11. (bei Eintritt) | eingetreten (23.11.–02.12.): QS und Architektur nicht besetzt | Vertretung (Asif QS, Bennet Entwurf), Professor informiert | behoben; Lehre: Vertretung von Beginn an festlegen |
| R3 Kapazität neben dem Studium | Sprint 1 (19 von 21 Issues) | eingetreten: REQ-13 und REQ-23 zweimal verschoben | Priorisierung durch den Product Owner (E-05), MVP und Qualität zuerst | akzeptiert; begründet im Backlog |
| R4 Kostenlose Dienste der Online-Demo laufen ab | Review zu #77 (03.12.) | drohend: Render-Datenbank nach etwa 30 Tagen gelöscht | Datenbank zu Supabase (#96, #105); Demo bis zur Bewertung regelmäßig aufrufen, weil Supabase inaktive Projekte pausiert | überwacht bis zur Bewertung |
| R5 Kleine, nicht repräsentative Stichprobe | P2 (FB-01 bis FB-07) | gegeben: zehn Personen aus fünf Betrieben | dieselben Personen über mehrere Runden, Messung mit SEQ und UMUX-LITE, Grenzen offen dokumentiert | akzeptiert; im Anforderungsdokument, Abschnitt 11.4 |
| R6 Fehlerhafte Inhalte aus KI-Werkzeugen | Sprint 1 | laufendes Risiko bei jedem KI-Beitrag | Review durch eine andere Person, CI, Abgleich mit Code und Tests (Abschnitt 6) | laufend kontrolliert |
| R7 Gesetzliche Regeln falsch umgesetzt (ArbZG) | P2 (FB-01/02/06, Feedback P2) | nicht eingetreten | Werte am Gesetzestext geprüft, Grenzwerttests (TC-U-08 bis TC-U-10), Grenzwerte an einer Stelle in `rules.py` | beherrscht |

## 3 Werkzeuge und Infrastruktur

| Bereich | Werkzeug | Einsatz |
|---|---|---|
| Versionsverwaltung | Git, GitHub (Organisation `shiftplanner-hsfl-team`, Repository `shiftplanner`) | Geschützter Branch `main`, ein Branch je Issue, Pull Requests mit Vorlage und Pflicht-Review |
| Projekt-Tracking | GitHub Projects (Produkt-Board und Management-Board), Issues mit Vorlagen, Milestones je Sprint | Backlog, Sprintplanung, Fortschritt |
| Kontinuierliche Integration | GitHub Actions (`tests.yml`) | ruff, Unit-, Komponenten- und Akzeptanztests mit Abdeckung (coverage), Job mit PostgreSQL, Browser-Tests mit Playwright |
| Implementierung | Python 3, Django 6.1, Entwicklungsumgebung nach Wahl (z. B. VS Code) | Sprache und Framework, die das Team bereits kannte (Vorgabe der Kursbeschreibung) |
| Datenbank | SQLite lokal, PostgreSQL in CI und in der Online-Demo | Produktionsnahe Tests seit DEF-01 |
| Betrieb der Online-Demo | Render (Anwendungsserver mit Gunicorn und WhiteNoise, Region Frankfurt), Supabase (PostgreSQL, seit 08.12.2026) | Lauffähige Software für Nutzertests und Abgabe |
| Entwurf | PlantUML (`docs/design/*.puml`) | Diagramme als Text im Repository, versioniert und im Pull Request prüfbar |
| Anforderungen und Feedback | Word (Anforderungsdokument, Aufgabenblätter), Markdown im Repository | Dokumentation und Nutzertests |
| Kommunikation | WhatsApp-Gruppe, Treffen in der Veranstaltung | Abstimmung im Team |
| Statistik | `tools/projektstatistik.py` | Reproduzierbare Auswertung der Git-Historie (Abschnitt 5.2) |
| KI-Werkzeuge | Claude (Anthropic), ChatGPT/Codex (OpenAI) | Entwürfe und Prüfhilfe unter Regeln (Abschnitt 6) |

## 4 Probleme und Lösungen

| Problem | Wann | Auswirkung | Lösung | Lehre |
|---|---|---|---|---|
| GitHub-Konto als „spammy“ gesperrt | Oktober 2026 | Board und Repository nicht nutzbar | Neue Organisation, eingerichtet von Bennet | Infrastruktur nicht an ein einzelnes Konto binden |
| Diagramme nicht mit dem Code aktualisiert | P3 → P4 | Entwurf und Code widersprüchlich | Aktualisierung in PR #37 | Diagramme im selben Sprint wie den Code anpassen |
| Commits auf wenige Tage und Personen konzentriert | Sprint 1 | Fortschritt schwer nachvollziehbar | Kleinere Tickets je Person ab Sprint 2 | Regelmäßige Commits einplanen |
| Keine Commits in KW 45 (02.–08.11.) | Sprint 1 | Fortschritt nicht kontinuierlich sichtbar | ab KW 46 kleine, tägliche Pull Requests | Arbeit in kleine, sichtbare Schritte schneiden |
| Reviews ohne Kommentar | PRs #28–#32 | Review nicht nachvollziehbar | Review-Richtlinie (`review_richtlinie.md`, PR #57) | Jedes Review hält fest, was geprüft wurde |
| Widersprüchliches Feedback (FB-12 vs. FB-14) | 09.11.2026 | REQ-11 unklar | PO-Entscheidung E-01 mit Begründung | Konflikte offen dokumentieren |
| Fehler nur auf der Produktionsdatenbank (DEF-01) | 11.11.2026 | Manuelle Korrektur in der Online-Demo mit HTTP 500; 85 grüne Tests auf SQLite | Korrektur in PR #42, zusätzlicher CI-Job mit PostgreSQL | Tests in produktionsnaher Umgebung ausführen |
| Zwei Rollen (QS, Architektur) vorübergehend nicht besetzt | 23.11.–02.12.2026 (um P5) | Reviews und Inspektion fehlten Personen | Vertretung: Asif übernimmt QS, Bennet die Nacharbeit am Entwurf (Inspektion #58); Dokumente als „vertretungsweise“ gekennzeichnet; Professor informiert. Ab 03.12. wieder in ihren Rollen (u. a. Betreuung Nutzertest P6) | Vertretung je Rolle von Beginn an festlegen |
| Nutzertest P5: Aufgabe M2 aus der Erinnerung beantwortet | 20.–23.11.2026 | Ergebnis M2 nicht auswertbar | Offen dokumentiert, Wiederholung am 03.12. mit Beleg in der App; in P6 eigene Konten je Person | Wissensfragen mit Beleg erheben, keine Beispielantworten vorgeben |
| Freigaben weiterhin teils ohne Begründung | #55, #60, #62 (23.11.) | Review nicht nachvollziehbar, obwohl Richtlinie beschlossen | Kennzahlen zu P6 erneut erhoben: Freigaben ohne Kommentar von 43 % auf 12 % gesenkt (`review_ergebnisse_p6.md`) | Richtlinie aktiv einfordern und messen, nicht nur beschließen |
| Merge trotz offener Review-Befunde | #98, #99 (15.12.) | Befunde Bennets („Änderungen nötig“) beim Merge noch nicht behoben; GitHub ließ den Merge zu, weil sie als Kommentar abgegeben waren | Behebung gesammelt im Folge-PR #110; bei #108 Befunde als „Änderungen anfordern“ abgegeben, Merge erst nach Behebung und erneuter Freigabe | Befunde, die einen Merge verhindern sollen, immer als „Request changes“ abgeben |
| Freigaben ungleich verteilt | P6 (#56–#84) | Bennet 12, Asif 6, Anil 1, Mahdi 0 Freigaben | Reviews gezielt nach Rolle zuweisen (CONTRIBUTING, Abschnitt 3) | Reviewer beim Öffnen des PR festlegen |
| Kostenlose Render-Datenbank läuft nach etwa 30 Tagen ab | festgestellt im Review zu #77 (03.12.) | Online-Demo wäre vor der Bewertung ausgefallen | Umstellung auf Supabase, Render bleibt Anwendungsserver (#96, #105) | Betriebsgrenzen kostenloser Dienste vor dem Einsatz prüfen |
| Monatsauswahl in Safari nur als Textfeld (DEF-05) | Nutzertest P6, 07.12. | Höhere Eingabezeit, Ursache für verfehltes QR-05 | browserunabhängige Monatsauswahl statt Browser-Monatsfeld (#101, 12.12.) | Browser der Zielgruppe testen; CI prüft nur Chromium |
| Geplante Anforderungen mehrfach verschoben | Sprint 2 und 3 (REQ-13, REQ-23) | Funktionsumfang kleiner als geplant | Begründete Rückstellung durch den PO (E-05) | Kapazität realistisch schätzen, früher entscheiden |
| KI-Commits über Asifs Konto verzerren die Statistik | Sprint 1–3 | Beiträge je Person nicht direkt aus Git ablesbar | KI-Commits getrennt ausgewiesen (Abschnitte 5.2 und 6); ab 11.12. committet jede Person selbst | Werkzeugnutzung von Anfang an transparent regeln |
| Entwurfsdateien überwiegend von der Implementierung gepflegt | Sprint 2–3 | Architekturrolle in der Historie kaum sichtbar (Abschnitt 5.2) | Diagramme und Entwurfsdokumentation zur Abgabe durch die Architekturrolle selbst aktualisiert (#107, #108) | Rollenarbeit von der rollenverantwortlichen Person committen lassen |
| Board nicht durchgängig gepflegt | Sprint 2–3, festgestellt am 11.12.2026 | Schätzfelder (Story Points, Aufwand in Stunden) leer; REQ-13 als „Fertig“ und REQ-23 als „In Arbeit“ markiert, obwohl beide nicht begonnen waren; Aufgaben aus P3 noch „Offen“; kein Milestone für Sprint 3 | Status am 11.12. korrigiert, Milestone Sprint 3 angelegt, Sprint 1 und 2 geschlossen, Boards öffentlich gestellt; Schätzungen nicht nachträglich ergänzt, um die Historie nicht zu verfälschen | Board-Pflege als feste Aufgabe im Sprint-Abschluss; Aufwand beim Anlegen eines Issues schätzen (Cohn 2005) |
| Präsentation P6 entfällt (Erkrankung des Professors) | 09.12.2026 | Ergebnisse des Nutzertests P6 nicht präsentiert | Ergebnisse in die Qualitätsdiskussion von P7 übernommen | Ergebnisse unabhängig vom Termin dokumentieren |
## 5 Statistik

### 5.1 Aufwand je Person und Tätigkeit (Stunden)

Die Stunden sind nachträglich geschätzt: Jede Person hat ihren Aufwand seit Projektstart (23.09.2026) aus Kalender, Chatverlauf und Repository rekonstruiert. Eine laufende Zeiterfassung gab es nicht; das Feld „Aufwand (h)“ im Management-Board wurde nicht gepflegt (Abschnitt 4).

| Person | Anforderungen & Feedback | Architektur & Entwurf | Implementierung | Qualitätssicherung | Management | Summe | Anteil |
|---|---|---|---|---|---|---|---|
| Muhammed Asif Shahul Hameed | 35 | 4 | 6 | 12 | 40 | 97 | 32,7 % |
| Mahdi Fazeli | 4 | 24 | 6 | 5 | 8 | 47 | 15,8 % |
| Bennet Schalow | 5 | 6 | 38 | 8 | 8 | 65 | 21,9 % |
| Anil Duth | 15 | 4 | 3 | 48 | 18 | 88 | 29,6 % |
| **Summe** | **59** | **38** | **53** | **73** | **74** | **297** | 100 % |

Insgesamt hat das Team rund 300 Stunden aufgewendet. Jede Rolle trägt erwartungsgemäß den größten Anteil ihrer eigenen Tätigkeit: Anforderungen und Management (Asif), Architektur (Mahdi), Implementierung (Bennet) und Qualitätssicherung (Anil). Qualitätssicherung und Management sind die größten Tätigkeitsbereiche, Architektur der kleinste. Der Vergleich mit Abschnitt 5.2 zeigt, dass Aufwand und Commits nicht übereinstimmen: Anil hat 30 % der Stunden, aber 6 % der Commits. Interviews, Nutzertests, Reviews und Präsentationen erzeugen keine oder nur wenige Commits; Commits allein sind daher kein geeignetes Maß für den Beitrag einer Person.

### 5.2 Produktivität aus der Git-Historie

Alle Zahlen stammen aus `tools/projektstatistik.py` (Ausgabe in `docs/management/statistik.md`, Diagramm `codezuwachs.png`) und sind damit reproduzierbar. Ausgewertet wird `main` ohne Merge-Commits, Stand 15.12.2026 nach dem letzten Merge (#108), Commit 33079fb. Die Historie beginnt am 25.10.2026 mit dem Neuaufbau des Repositorys (Abschnitt 4); Arbeit davor (Ideenfindung, Interviews P2) ist nicht enthalten.

**Commits und Merges je Person**

| Person | Commits | Anteil | Tage mit Commits | Zeilen hinzugefügt | Merges (integrierte Pull Requests) |
|---|---|---|---|---|---|
| Asif | 19 | 18 % | 4 | 4.385 | 20 |
| Bennet | 39 | 38 % | 11 | 6.167 | 28 |
| Anil | 6 | 6 % | 4 | 744 | 7 |
| Mahdi | 9 | 9 % | 5 | 491 | 6 |
| Claude (KI, über Asifs Konto) | 30 | 29 % | 6 | 6.382 | 1 |
| **Summe** | **103** | | | | **62** |

**Frequenz:** Die Commits verteilen sich auf neun Kalenderwochen mit deutlichen Spitzen vor den Präsentationen: KW 46 (P4 am 11.11.) mit 28 Commits, KW 48 (P5 am 25.11.) mit 14, KW 50 mit 13 und KW 51 (Abschluss, P7 am 16.12.) mit 8. In KW 45 gab es keinen einzigen Commit. Der Fortschritt war also kontinuierlich im Sinne lauffähiger Zwischenstände zu jeder Präsentation, aber nicht gleichmäßig über die Wochen verteilt.

**Arbeit außerhalb der Git-Historie.** Die Historie beginnt erst am 25.10.2026; Interviews, Nutzertests und Entscheidungen erzeugen keine Commits. Die folgende Zeitleiste ergänzt deshalb die Commit-Statistik um datierte Ergebnisse, die in der Feedback-Dokumentation und den Präsentationen belegt sind. Sie zeigt zwei echte Lücken: zwischen P2 und P3 (15.–24.10.) und in KW 45.

| Zeitraum | Arbeit außerhalb der Git-Historie | Nachweis |
|---|---|---|
| 23.09.–30.09. (KW 39–40) | Teambildung, Produktidee, Hypothesen, Rollen; erstes Repository und Board (28.09.) | P1 am 30.09. bestanden |
| 07.10.–14.10. (KW 41–42) | Feedbackrunde 1 mit sieben Personen; Anforderungsliste mit 21 funktionalen und 7 Qualitätsanforderungen | FB-01 bis FB-07; P2 am 14.10. |
| 15.10.–24.10. (KW 42–43) | kaum Ergebnisse; GitHub-Konto gesperrt, Neuaufbau verschoben | Abschnitt 4 |
| 25.10.–28.10. (KW 43–44) | Neuaufbau GitHub, lauffähiger Prototyp, Feedbackrunde 2, Rahmenbedingungen und Use Cases nach dem Feedback zu P2 | FB-08 bis FB-11; P3 am 28.10. |
| 02.11.–08.11. (KW 45) | Arbeitstermin in der Veranstaltung (04.11.); keine Commits | Abschnitt 4 |
| 09.11.–11.11. (KW 46) | Feedbackrunde 3 zum Sprint-1-Inkrement; PO-Entscheidungen E-01 bis E-03 | FB-12 bis FB-15; P4 am 11.11. |
| 20.11.–25.11. (KW 47–48) | aufgabenbasierter Nutzertest mit drei Betrieben; PO-Entscheidung E-04 | FB-16 bis FB-21; P5 am 25.11. |
| 03.12.–08.12. (KW 49–50) | Wiederholung M2, Nutzertest P6 mit sechs Personen; PO-Entscheidung E-05 | FB-22 bis FB-27; P6 entfiel (09.12.) |
| 16.12. (KW 51) | Abschlusspräsentation, Release und Code-Freeze, interne Probebewertung | P7 |

**Codezuwachs:** Der Umfang wuchs von 2.413 Zeilen (KW 43, erster Prototyp) auf 16.797 Zeilen (KW 51). Ab KW 47 wuchsen vor allem Tests und Dokumentation, während der Anwendungscode nur noch von 4.183 auf 4.656 Zeilen zunahm; seit KW 49 sind die Tests größer als der Anwendungscode (KW 51: 5.652 zu 4.656 Zeilen). Der Sprung der Dokumentation in KW 50 (2.590 → 5.864 Zeilen) stammt überwiegend vom Anforderungsdokument als Markdown-Fassung.

![Abbildung 1: Codezuwachs je Kalenderwoche nach Kategorie (aus `tools/projektstatistik.py`)](codezuwachs.png) Das entspricht dem Schwerpunkt der Sprints 2 und 3 auf Qualität (Abschnitt 2) und dem Feedback zu P5, die Unit-Tests auszubauen.

**Hauptbeitragende je Datei:** Nach `git blame` ist Bennet bei 69 Dateien Hauptbeitragender, Claude bei 29, Asif bei 13, Anil bei 7 und Mahdi bei einer (`docs/design/verteilung.puml`). Die Zahl für Claude ist überhöht, weil der Commit zur Einführung der Coding-Standards (`b6e02a9`) fast jede Zeile des Prototyps neu formatiert hat; blendet man ihn aus (`git blame --ignore-rev b6e02a9`), stammen z. B. 72 % von `views.py` und 79 % von `models.py` von Bennet (`bennet_implementation.pdf`, Abschnitt 7). Mahdis Diagramme sind nach Zeilen überwiegend anderen zugeordnet, weil die ersten Fassungen in P3 mit Claude über Asifs Konto entstanden und Bennet die Nacharbeit nach Inspektion #58 übernommen hat. Hohe Konzentration des Eigentums an wenigen Personen gilt als Risiko für Wissensverteilung und Qualität (Bird et al. 2011).

**Bewertung:** Die Statistik zeigt drei Schwächen, die wir offen benennen. Erstens trägt die Implementierung (Bennet) den Großteil des Codes und auch der Entwurfsdateien, weil er die Nacharbeit nach Inspektion #58 während der Vertretung übernommen hat. Zweitens erscheinen 29 % der Commits unter „Claude“; diese Arbeit wurde von Asif beauftragt und von anderen Teammitgliedern geprüft (Abschnitt 6), ist in der Historie aber keiner Person direkt zugeordnet. Seit dem 11.12. hat Asif die mit Claude vorbereiteten Dateien selbst über die GitHub-Oberfläche committet; diese Commits zählen deshalb unter „Asif“, sind aber in der jeweiligen PR-Beschreibung als mit Claude erstellt gekennzeichnet. Drittens bilden Commits die Arbeit von Anforderungen, Feedback und Management nur unvollständig ab: Interviews, Nutzertests und Präsentationen erzeugen keine Commits, daher ergänzt Abschnitt 5.1 die Aufwände. Die Merges zeigen dagegen eine breitere Beteiligung: Alle vier Teammitglieder haben Pull Requests integriert.

### 5.3 Reviews

Die Review-Kennzahlen erhebt die Qualitätssicherung vor jeder Präsentation aus GitHub (`docs/testing/review_ergebnisse_p5.md`, `_p6.md`, `_p7.md`; letzte Erhebung am 15.12.2026, vor dem Merge von #107, #108 und #110–#112):

| Kennzahl | bis P5 (#1–#55) | P6 (#56–#84) | P7 (#85–#110) |
|---|---|---|---|
| Gemergte Pull Requests in `main` | 21 | 18 | 11 |
| Freigabe durch eine andere Person | 100 % | 94 % | 100 % |
| Freigabe mit begründetem Kommentar nach Vorlage | 57 % | 65 % | 82 % |
| Freigabe ohne jeden Kommentar | 43 % | 12 % | 9 % |
| Inline-Kommentare an Codezeilen | 0 | 0 | 0 |
| Freigaben je Person | Asif 8 · Bennet 5 · Mahdi 5 · Anil 3 | Bennet 12 · Asif 6 · Anil 1 · Mahdi 0 | Anil 10 · Mahdi 1 · Bennet 0 · Asif 0 |

Die Richtlinie wirkt: Begründete Freigaben stiegen von 57 % auf 82 %, Freigaben ohne Kommentar sanken von 43 % auf 9 %. Reviews fanden nachweisbar Fehler: DEF-04 vor dem Nutzertest P6 und in der Abschlussphase sechs Befunde von Bennet, vor allem Dokumente, die nach dem Merge von #101 und #104 nicht mehr zum Code-Stand passten. Ungelöst blieben die Inline-Kommentare (Maßnahme M2 nie umgesetzt), die Verteilung der Freigaben (in P7 gab Anil 10 von 11) und die Tiefe gesammelter Freigaben: Vier Dokument-PRs mit zusammen rund 3.500 geänderten Zeilen wurden innerhalb von 14 Minuten freigegeben. Außerdem wurden #98 und #99 gemergt, bevor Bennets Befunde behoben waren, weil er sie als Kommentar und nicht als „Änderungen anfordern“ abgegeben hatte; behoben wurden sie im Folge-PR #110 (Abschnitt 4).

## 6 Einsatz von KI-Werkzeugen

**Werkzeuge und Zweck:** Wir haben mehrere KI-Assistenten als Werkzeuge eingesetzt; jede Person hat das Werkzeug selbst gewählt. **Claude** (Anthropic) war über eine GitHub-App mit dem Repository verbunden und wurde von Asif beauftragt. Damit entstanden Entwürfe für Code (u. a. ABW-01, ABW-02, das Regelmodul RB-01/RB-03 und REQ-22 in Sprint 1), die Coding-Standards (#22), Tests (u. a. 105 Unit-Tests in #78), Diagramme (#26) und Dokumente (Testberichte, Feedback-Dokumentation, Management-Dokument P5). Diese 30 Commits tragen den Autor „Claude“ und laufen über Asifs Konto. **ChatGPT/Codex** (OpenAI) nutzte Bennet als Hilfe bei der Implementierung und als Prüfwerkzeug, erkennbar an Branches wie `codex/unbesetzte-schritte-korrigieren` (#84) und `codex/supabase-render-blueprint` (#96) sowie bei der Inspektion #58; diese Commits laufen über Bennets Konto und tragen seinen Namen. Anil nutzte **Gemini** (Google) zur Strukturierung der QS-Dokumentation, für Entwürfe von Review- und Issue-Kommentaren und zur Fehlersuche bei lokalen pytest- und Playwright-Befehlen. Mahdi nutzte **Qwen** (Alibaba), um die PlantUML-Diagramme mit dem Code-Stand abzugleichen, Git-Befehle zu formulieren und die Entwurfsdokumentation zu strukturieren. Beide haben die Ergebnisse gegen den Repository-Stand, die Pull-Request-Diffs und lokale Testläufe geprüft; Bennet prüfte KI-Ergebnisse gegen Anforderungen und bestehenden Code sowie durch Tests und praktische Anwendung.

**Regeln:** (1) Jede KI-Änderung lief über einen Pull Request und wurde von einem anderen Teammitglied geprüft und freigegeben, bevor sie gemergt wurde; das Konto, über das ein Pull Request erstellt wurde, kann ihn nicht selbst freigeben. Die Qualität dieser Prüfungen haben wir gemessen und verbessert: Freigaben ohne Kommentar sanken von 43 % (bis P5) auf 9 % (P7), begründete Freigaben stiegen auf 82 % (Abschnitt 5.3). (2) Die KI arbeitete nach schriftlichen Vorgaben im Repository: Coding-Standards und Commit-Format in `CONTRIBUTING.md`, Prüfregeln in `docs/testing/review_richtlinie.md` sowie Anforderungen und Akzeptanzkriterien aus dem Anforderungsdokument. (3) Alle automatischen Prüfungen (Coding-Standards, Tests auf zwei Datenbanken, Browser-Tests) mussten grün sein. (4) Fachliche Entscheidungen (E-01 bis E-05), Kundenkontakte, Interviews und Nutzertests blieben vollständig beim Team. (5) KI-Commits werden in der Statistik getrennt ausgewiesen (Abschnitt 5.2).

**Erfahrungen:** KI-Werkzeuge haben vor allem bei Tests, Dokumentstruktur und wiederholbaren Arbeiten Zeit gespart; Studien berichten für einfache Programmieraufgaben ebenfalls deutlich kürzere Bearbeitungszeiten (Peng et al. 2023). Die Ergebnisse mussten aber geprüft werden: Inhalte, Zahlen und Bezüge zwischen Dokumenten wurden von uns gegen Code, Tests und Rückmeldungen abgeglichen. Problematisch war die Zuordnung in der Historie: Weil Claude selbst committet hat, sind Beiträge in Git nicht der beauftragenden Person zugeordnet, während Codex-Ergebnisse unter dem Namen der nutzenden Person erscheinen. Seit dem 11.12.2026 committet deshalb jede Person ihre Arbeit selbst, auch wenn sie mit KI-Unterstützung entstanden ist.

## 7 Reflexion (Post-Mortem)

Die Reflexion folgt dem Aufbau einer Projekt-Retrospektive: was gut lief, was schlecht lief, was wir anders machen würden (Derby & Larsen 2006). Sie stützt sich auf die Lehren aus Abschnitt 4, die Statistik aus Abschnitt 5 und die Rückmeldungen aller Teammitglieder.

**Was gut lief**

- Kundenfeedback war echt und kontinuierlich: fünf Runden mit zehn Personen aus fünf Betrieben, zuletzt aufgabenbasierte Nutzertests auf der Online-Demo. Jede Runde führte zu dokumentierten Konsequenzen (E-01 bis E-05), messbar etwa bei QR-06 (1 von 3 → 2 von 3).
- Die Qualitätssicherung wurde zum Schwerpunkt: Testpyramide mit 128 Unit-Tests, 313 automatisierte Tests auf zwei Datenbanken und im Browser, 97,7 % Anweisungsabdeckung, Review-Richtlinie mit messbarer Wirkung.
- Die automatische Durchsetzung der Coding-Standards hat Stil-Diskussionen aus den Reviews entfernt.
- Rückverfolgbarkeit von der Rückmeldung über die Anforderung bis zum Test ist durchgängig dokumentiert.

**Was schlecht lief**

- Die Arbeit war ungleich verteilt, und Rollen waren in der Historie unterschiedlich sichtbar (Abschnitt 5.2).
- Die Boards wurden nicht konsequent gepflegt; Schätzungen fehlten, Status waren teilweise falsch (Abschnitt 4).
- Fortschritt kam in Schüben vor den Präsentationen, mit einer Woche ohne Commit (KW 45).
- Geplante Anforderungen (REQ-13, REQ-23) wurden zweimal verschoben, statt früh begründet zurückgestellt zu werden.
- KI-Commits über ein einzelnes Konto haben die Zuordnung der Arbeit erschwert.

**Was wir anders machen würden**

- Aufwand beim Anlegen eines Issues schätzen und den Board-Status am Ende jedes Sprints in einer kurzen Retrospektive prüfen.
- Jede Rolle mit einer festen Vertretung besetzen und Rollenarbeit von der verantwortlichen Person selbst committen lassen.
- Kapazität realistischer planen: weniger Anforderungen je Sprint, dafür früh entscheiden, was entfällt.
- KI-Nutzung von Beginn an so regeln, dass jede Person ihre Ergebnisse selbst committet.
- Die Browser der Zielgruppe (Safari) in die automatischen Tests aufnehmen.

**Persönliche Reflexion der Teammitglieder** 

- Muhammed Asif Shahul Hameed (Anforderungen, Management): Gut lief das echte Kundenfeedback über fünf Runden mit lückenloser Rückverfolgbarkeit bis in Code und Tests. Schlecht lief, dass zu viel Koordination und Dokumentation bei ihm lag und KI-Arbeit über ein einzelnes Konto die Beiträge in Git verzerrt hat; das Board hat er nicht konsequent gepflegt. Künftig würde er Aufgaben früher und verbindlicher verteilen, feste Review-Partner je Rolle festlegen und das Board am Ende jedes Sprints prüfen.
- Mahdi Fazeli (Architektur und Entwurf): Gut lief die textbasierte Modellierung mit PlantUML im Repository und die klare Modultrennung (z. B. `rules.py` ohne Datenbankzugriff), die Änderungen und Reviews nachvollziehbar machte. Schlecht lief, dass späte Zulieferungen (finale Anforderungsliste, Autorenanteile, abweichende Datenbank-Bezeichnungen in Diagrammen) den Abschluss der Dokumentation verzögerten. Künftig würde er Abhängigkeiten zwischen Anforderungen, Diagrammen und Deckblatt mit festen Zwischenfristen festziehen.
- Bennet Schalow (Implementierung): Gut lief die klare Rollenverteilung, durch die jeder seinen Verantwortungsbereich kannte. Schlecht lief, dass die feste Rollenverteilung die Aufgaben teilweise ungleich verteilte und manche Aufgaben erst am Tag vor einer Präsentation erledigt wurden. Künftig würde er Aufgaben flexibler verteilen, die Sprints mit klaren Zwischenzielen strukturieren und wichtige Aufgaben früher priorisieren.
- Anil Duth (Qualitätssicherung): Gut lief die Kombination aus strukturierten Reviews nach der Richtlinie, automatischen CI-Prüfungen und praxisnahen Nutzertests, die technische Fehler und Bedienprobleme früh aufdeckte. Schlecht liefen sporadische Fehlschläge der Browser-Tests auf ausgelasteten CI-Runnern (DEF-03, #39) und Pull Requests kurz vor den Fristen, die Review-Engpässe erzeugten. Künftig würde er die lokale Testumgebung früher einrichten, großzügigere Timeouts vorsehen und einen internen Freeze zwei bis drei Tage vor jeder Präsentation vereinbaren.

## 8 Projekt-Board und Abgabe

Beide Boards sind öffentlich einsehbar; eine gesonderte Einladung ist daher nicht nötig:

- Produkt-Board (Anforderungen, Defekte, Sprints): https://github.com/orgs/shiftplanner-hsfl-team/projects/1
- Management-Board (Aufgaben, Dokumente, Präsentationen): https://github.com/orgs/shiftplanner-hsfl-team/projects/2
- Repository: https://github.com/shiftplanner-hsfl-team/shiftplanner
- Milestones (Sprints): https://github.com/shiftplanner-hsfl-team/shiftplanner/milestones?state=all
- Online-Demo: https://shiftplanner-demo-93eu.onrender.com

## Literatur

Beck, K. & Andres, C. (2004). *Extreme Programming Explained: Embrace Change* (2. Aufl.). Addison-Wesley.

Bird, C., Nagappan, N., Murphy, B., Gall, H. & Devanbu, P. (2011). Don't touch my code! Examining the effects of ownership on software quality. In *Proceedings of the 19th ACM SIGSOFT Symposium and the 13th European Conference on Foundations of Software Engineering (ESEC/FSE '11)* (S. 4–14). ACM.

Cohn, M. (2004). *User Stories Applied: For Agile Software Development*. Addison-Wesley.

Cohn, M. (2005). *Agile Estimating and Planning*. Prentice Hall.

Derby, E. & Larsen, D. (2006). *Agile Retrospectives: Making Good Teams Great*. Pragmatic Bookshelf.

Fowler, M. (2006). *Continuous Integration*. https://martinfowler.com/articles/continuousIntegration.html

Gotel, O. C. Z. & Finkelstein, A. C. W. (1994). An analysis of the requirements traceability problem. In *Proceedings of the IEEE International Conference on Requirements Engineering* (S. 94–101). IEEE.

Humble, J. & Farley, D. (2010). *Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation*. Addison-Wesley.

Peng, S., Kalliamvakou, E., Cihon, P. & Demirer, M. (2023). *The Impact of AI on Developer Productivity: Evidence from GitHub Copilot*. arXiv:2302.06590.

Petersen, K. & Wohlin, C. (2009). A comparison of issues and advantages in agile and incremental development between state of the art and an industrial case. *Journal of Systems and Software, 82*(9), 1479–1490.

Ries, E. (2011). *The Lean Startup*. Crown Business.

Sadowski, C., Söderberg, E., Church, L., Sipko, M. & Bacchelli, A. (2018). Modern code review: A case study at Google. In *Proceedings of the 40th International Conference on Software Engineering: Software Engineering in Practice (ICSE-SEIP '18)* (S. 181–190). ACM.

Schwaber, K. & Sutherland, J. (2020). *The Scrum Guide*. https://scrumguides.org

Smit, M., Gergel, B., Hoover, H. J. & Stroulia, E. (2011). Code convention adherence in evolving software. In *Proceedings of the 27th IEEE International Conference on Software Maintenance (ICSM)* (S. 504–507). IEEE.
