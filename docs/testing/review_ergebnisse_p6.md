# Review-Ergebnisse P6

Verantwortlich: Anil Duth (Qualitätssicherung) · Stand: 03.12.2026 · Grundlage: `review_richtlinie.md`, Maßnahme M4 aus `review_ergebnisse_p5.md` („Kennzahlen 1.1 vor P6 und P7 erneut erheben“) · Datenquelle: GitHub (Pull Requests, Reviews, Kommentare), Abruf 03.12.2026, 18:30 Uhr

Dieses Dokument erhebt die Review-Kennzahlen für alle seit P5 gemergten Pull Requests erneut und vergleicht sie mit dem Stand vor Einführung der Richtlinie (#1 bis #55). Damit prüfen wir, ob die Maßnahmen M1 bis M3 aus P5 wirken.

## 1 Kennzahlen im Vergleich

Betrachtet werden die Pull Requests #56 bis #84, die in `main` gemergt wurden (18). PR #75 wurde in den damaligen Deploy-Branch und nicht in `main` gemergt und zählt deshalb nicht.

| Kennzahl | #1 bis #55 (P5) | **#56 bis #84 (P6)** | Bewertung |
|---|---|---|---|
| Gemergte Pull Requests | 21 | **18** | – |
| mit Freigabe durch eine andere Person | 21 von 21 (100 %) | **17 von 18 (94 %)** | Ausnahme #81, siehe 1.1 |
| Freigabe mit begründetem Kommentar (was geprüft, Ergebnis) | 12 von 21 (57 %) | **11 von 17 (65 %)** | verbessert |
| Freigabe nur mit kurzem Kommentar ohne Prüfangaben | – | 4 von 17 (#60, #79, #83, #84) | – |
| Freigabe ganz ohne Kommentar | 9 von 21 (43 %) | **2 von 17 (12 %)** (#57, #80) | deutlich verbessert (M1) |
| Inline-Kommentare an Codezeilen | 0 | **0** | **nicht verbessert** (M2) |
| Median Zeit vom Öffnen bis zur Freigabe | 14 min | 12 min | unverändert kurz |
| Freigaben je Person | Asif 8 · Bennet 5 · Mahdi 5 · Anil 3 | **Bennet 12 · Asif 6 · Anil 1 · Mahdi 0** | ungleich verteilt |

### 1.1 Erläuterungen

- **#81 ohne Freigabe:** #81 und #82 enthielten denselben Commit (`46bb25c`). #82 wurde nach Review freigegeben und gemergt; GitHub hat #81 dadurch automatisch als gemergt markiert. Inhaltlich ist die Änderung also geprüft; formal hätte #81 als Duplikat geschlossen werden sollen.
- **Pull Requests mit Claude:** #78, #79, #80 und #83 wurden mit Claude als Hilfswerkzeug erstellt und laufen über das Konto von Asif. Sie wurden ausnahmslos von einer anderen Person (Bennet bzw. Anil) freigegeben; das Konto des Erstellers kann den eigenen PR in GitHub nicht freigeben.
- **Große Änderung:** #78 (1.262 neue Zeilen, 105 Unit-Tests) wurde nach 169 Minuten mit Kommentar freigegeben, nicht mehr innerhalb weniger Minuten wie #41 in P5 (M3).

## 2 Reviews mit Befunden seit P5

| PR | Reviewer/in | Befund | Schwere | Ergebnis |
|---|---|---|---|---|
| #76 (Wochennavigation, K1) | Asif (PO) | Auswahl im Wochen-Dropdown erfordert weiterhin „Anzeigen“; K1 damit nur teilweise erfüllt | mittel | im Folge-PR #81/#82 behoben (sofortige Aktualisierung, Warnung vor Datenverlust) |
| #77 (Render-Deploy) | Asif (PO) | (1) PR-Beschreibung leer, (2) Ablaufdatum der kostenlosen Render-Datenbank nicht dokumentiert, (3) keine Tests für den Demo-Modus, (4) Commits je Datei entsprechen nicht dem Commit-Format | gering bis mittel | freigegeben mit Auflagen; (2) als Risiko im Testbericht P6 (N2), (1), (3), (4) offen |
| #82 (K1–K3) | Asif (PO) | Schritt „Unbesetzte Schichten prüfen“ blockiert bei zulässigen unbesetzten Schichten (REQ-09) den Weg zum Veröffentlichen | mittel | **DEF-04**, in #84 behoben und mit zwei Akzeptanztests abgesichert, vor dem Nutzertest P6 ausgeliefert |
| #82 | Asif (PO) | #81 ist ein Duplikat von #82; PR-Beschreibung leer | gering | Hinweis; #81 wurde automatisch mitgemergt |

**Bewertung:** Zum ersten Mal hat ein Review einen funktionalen Fehler gefunden, bevor er Nutzende erreicht hat (DEF-04). Der Fehler wäre im Nutzertest P6 genau in Aufgabe P3 aufgetreten und hätte die Messung von QR-06 verfälscht. Gefunden wurde er durch den Prüfpunkt „Verhalten entspricht der Anforderung“ der Richtlinie, nicht durch die vorhandenen Tests.

## 3 Maßnahmen

| Nr. | Maßnahme (aus P5) | Stand P6 | weiter |
|---|---|---|---|
| M1 | Freigaben nur mit Kommentar nach Vorlage | weitgehend umgesetzt: 2 von 17 ohne Kommentar, 4 nur kurz | Vorlage aus Richtlinie 3.3 bei jeder Freigabe verwenden |
| M2 | Code lokal ausführen, Befunde als Inline-Kommentar an der Zeile | **nicht umgesetzt** (0 Inline-Kommentare) | ab sofort: Befunde in Code-PRs an der Zeile kommentieren („Files changed“ → „+“ an der Zeile) |
| M3 | Große Änderungen aufteilen oder Review-Zeit einplanen | umgesetzt für #78 | beibehalten |
| M4 | Kennzahlen vor P6 und P7 erheben | P6: dieses Dokument | erneut vor P7 (16.12.) |
| M5 (neu) | Reviews gleichmäßiger verteilen: jede Person gibt bis P7 mindestens zwei PRs frei | Bennet trägt derzeit zwei Drittel der Freigaben | bis P7 |
| M6 (neu) | Doppelte PRs sofort schließen, PR-Vorlage immer ausfüllen | #81, #77, #82 | ab sofort |

## Literatur

- Cohen, J. (2006): *Best Kept Secrets of Peer Code Review*. Smart Bear.
