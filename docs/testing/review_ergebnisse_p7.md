# Review-Ergebnisse P7

Verantwortlich: Anil Duth (Qualitätssicherung) · Stand: 15.12.2026 · Grundlage: `review_richtlinie.md`, Maßnahme M4 aus `review_ergebnisse_p5.md` („Kennzahlen vor P6 und P7 erneut erheben“) · Datenquelle: GitHub (Pull Requests, Reviews, Kommentare) über die GitHub-API, Abruf 15.12.2026, 17:15 Uhr

Dieses Dokument erhebt die Review-Kennzahlen für alle seit P6 erstellten Pull Requests (#85 bis #110) und vergleicht sie mit den beiden früheren Erhebungen. Damit prüfen wir, ob die Maßnahmen M1 bis M5 gewirkt haben.

## 1 Kennzahlen im Vergleich

Betrachtet werden die Pull Requests, die in `main` gemergt wurden: #86, #87, #94, #97, #98, #99, #100, #101, #104, #105 und #106 (11). Nicht gezählt werden #96 (in den Deploy-Branch gemergt), die ungemergt geschlossenen #95, #102, #103 und #109 sowie die zum Abruf noch offenen #107, #108 und #110.

| Kennzahl | #1 bis #55 (P5) | #56 bis #84 (P6) | **#85 bis #110 (P7)** | Bewertung |
|---|---|---|---|---|
| Gemergte Pull Requests | 21 | 18 | **11** | – |
| mit Freigabe durch eine andere Person | 21 von 21 (100 %) | 17 von 18 (94 %) | **11 von 11 (100 %)** | erfüllt |
| Freigabe mit begründetem Kommentar nach Vorlage | 12 von 21 (57 %) | 11 von 17 (65 %) | **9 von 11 (82 %)** | weiter verbessert (M1) |
| Freigabe nur mit kurzem Kommentar | – | 4 von 17 | **1 von 11** (#87) | – |
| Freigabe ganz ohne Kommentar | 9 von 21 (43 %) | 2 von 17 (12 %) | **1 von 11 (9 %)** (#86) | verbessert |
| Zusätzliche Reviews ohne Freigabe (nur Kommentar bzw. „Änderungen nötig“) | – | – | **6** (Bennet: #97, #98, #99, #100, #107, #108) | neu |
| Inline-Kommentare an Codezeilen | 0 | 0 | **0** | **nicht verbessert** (M2) |
| Median Zeit vom Öffnen bis zur Freigabe | 14 min | 12 min | **31 h** | länger, siehe 1.1 |
| Freigaben je Person | Asif 8 · Bennet 5 · Mahdi 5 · Anil 3 | Bennet 12 · Asif 6 · Anil 1 · Mahdi 0 | **Anil 10 · Mahdi 1 · Bennet 0 · Asif 0** | ungleich verteilt (M5 nicht erreicht) |

### 1.1 Erläuterungen

- **Längere Wartezeit:** Die Pull Requests der Abschlussphase wurden zwischen 11. und 12.12. geöffnet und gesammelt am Abend des 12. bzw. 13.12. freigegeben. Die längere Zeit bis zur Freigabe zeigt also Wartezeit, nicht längere Prüfung: Anil hat #97 bis #100 (zusammen rund 3.500 geänderte Zeilen, davon 2.966 im Anforderungsdokument) innerhalb von 14 Minuten freigegeben. Die inhaltlichen Befunde zu diesen PRs kamen aus den zusätzlichen Reviews von Bennet (Abschnitt 2).
- **Verteilung:** Anil hat in der Abschlussphase 10 von 11 Freigaben gegeben und damit seine Rolle als QS-Lead wahrgenommen; M5 („jede Person gibt bis P7 mindestens zwei PRs frei“) ist trotzdem verfehlt, weil Asif und Bennet in dieser Phase nur eigene oder fremde PRs kommentiert, aber nicht freigegeben haben und Mahdi nur einen PR freigegeben hat.
- **Pull Requests mit KI-Werkzeugen:** #97 bis #100 und #110 wurden mit Claude als Hilfswerkzeug erstellt und laufen über das Konto von Asif; sie wurden ausnahmslos von einer anderen Person geprüft.
- **Geschlossene PRs:** #102 und #103 wurden durch den zusammengefassten PR #104 ersetzt. #109 (Rückgängigmachen von #97) wurde ungemergt geschlossen. #95 (DEF-06) stammte von einem Konto außerhalb des Teams und wurde ungemergt geschlossen; behoben wurde DEF-06 in #104.

## 2 Reviews mit Befunden seit P6

| PR | Reviewer/in | Befund | Schwere | Ergebnis |
|---|---|---|---|---|
| #97 (Anforderungsdokument) | Bennet (Implementierung) | DEF-05 und die E-05-Maßnahmen stehen noch als „vor P7 umzusetzen“, obwohl #101 und #104 gemergt sind; PDF und Markdown gemeinsam aktualisieren | mittel | behoben in #110 (offen, Review durch Anil) |
| #98 (`mvp.md`) | Bennet | Absatz „Offen bis P7 (E-05)“ veraltet; PR- und Testverweise fehlen | mittel | behoben in #110 |
| #99 (`feedback.md`) | Bennet | DEF-05, DEF-06 und K7 stehen noch als „geplant“; PRs und Tests fehlen | mittel | behoben in #110 |
| #100 (Projektstatistik) | Bennet | Auswertung auf Stand 08.12.; nach dem Code-Freeze neu erzeugen. Hinweis: Git-Blame misst Zeilen, nicht Arbeitsanteile | gering | Neuerzeugung am 15.12. für den Management-Bericht; Hinweis im Bericht, Abschnitt 5 aufgenommen |
| #107 (Verteilung Supabase) | Bennet | `render.yaml` deklariert weiterhin die frühere Render-Datenbank; der Blueprint bildet nicht nur den Supabase-Teil ab | gering | **bewusst offen**: Abgabestand eingefroren, Änderung in PR #113 ungemergt geschlossen (Nachtrag 16.12.) |
| #108 (Diagramme) | Bennet | Komponentendiagramm nennt „Supabase PostgreSQL in Demo und CI“; die CI nutzt aber einen eigenen `postgres:18`-Service | mittel | **behoben** vor dem Merge (7bc02f3), erneut freigegeben von Anil (Nachtrag 16.12.) |

**Prozessabweichung:** #98 und #99 wurden am 15.12. gemergt, obwohl Bennets Befunde („Änderungen nötig“) noch nicht im selben PR behoben waren; GitHub hat das zugelassen, weil die Reviews als Kommentar und nicht als „Request changes“ abgegeben wurden und Anils Freigabe vorlag. Nach `review_richtlinie.md` Abschnitt 2 hätten die Befunde als Issue verlinkt oder vor dem Merge behoben werden müssen. Sie wurden stattdessen gesammelt im Folge-PR #110 behoben. Für künftige Projekte heißt das: Befunde, die einen Merge verhindern sollen, als „Request changes“ abgeben.

**Bewertung:** Die Qualität der Review-Kommentare ist gegenüber P5 deutlich gestiegen: 82 % der Freigaben nennen nach der Vorlage, was geprüft wurde, und Bennets sechs Reviews haben sechs echte Befunde gefunden, vier davon Inkonsistenzen zwischen Dokumenten und Code-Stand. Schwach bleiben die Tiefe der gesammelten Freigaben, die fehlenden Inline-Kommentare und die ungleiche Verteilung.

## 3 Maßnahmen – Abschlussstand

| Nr. | Maßnahme | Stand P7 | Lehre |
|---|---|---|---|
| M1 | Freigaben nur mit Kommentar nach Vorlage | **umgesetzt**: 9 von 11, ohne Kommentar nur noch #86 | Vorlage im PR-Template verankern |
| M2 | Befunde als Inline-Kommentar an der Codezeile | **nicht umgesetzt** (0 in allen drei Erhebungen) | Inline-Kommentare in der Richtlinie als Pflicht für Code-PRs prüfen lassen |
| M3 | Große Änderungen aufteilen oder Review-Zeit einplanen | teilweise: #102/#103 zu #104 zusammengefasst; #97 (2.966 Zeilen) als Ganzes freigegeben | große Dokumente abschnittsweise reviewen |
| M4 | Kennzahlen vor P6 und P7 erheben | **umgesetzt** (`review_ergebnisse_p6.md`, dieses Dokument) | – |
| M5 | Reviews gleichmäßig verteilen | **nicht erreicht** (Anil 10 von 11 Freigaben) | Reviewer/in je PR im Sprint-Planning festlegen |

## 4 Inspektion der Entwurfsdokumente in P7

Nach dem Wechsel der Demo-Datenbank auf Supabase (#105) hat Mahdi Verteilungsdiagramm und Architekturbeschreibung angepasst (#107) und alle PlantUML-Quellen mit den PNG-Exporten abgeglichen (#108). Bennet hat beide PRs aus Sicht der Implementierung nach Prüfliste A (Richtlinie 4.3) geprüft und zwei Befunde gemeldet (Abschnitt 2). Die 17 Modellklassen in `apps/planning/models.py` stimmen mit Klassen- und ER-Diagramm überein (Prüfpunkte A1, A2); die Behebungen von DEF-05, DEF-06 und K7 betreffen nur Views und Vorlagen und ändern kein Diagramm.

## Literatur

- Bacchelli, A.; Bird, C. (2013): Expectations, outcomes, and challenges of modern code review. In: *Proc. ICSE 2013*, S. 712–721.
- Sadowski, C.; Söderberg, E.; Church, L.; Sipko, M.; Bacchelli, A. (2018): Modern code review: A case study at Google. In: *Proc. ICSE-SEIP 2018*, S. 181–190.
