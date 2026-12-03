# Testplan Akzeptanztests mit Nutzenden (TC-M)

Verantwortlich: Muhammed Asif Shahul Hameed (Anforderungen/PO) · QS: Anil Duth · Stand: 03.12.2026 · Version 2.0 (Durchgang P6) · Grundlage: `testkonzept.md`, Abschnitt 2; `testfaelle.md`, Abschnitt 5

## 1 Ziel und Anlass

Prof. Petersen hat in P4 empfohlen, Feedback zu erheben, indem Planerinnen, Planer und Mitarbeitende konkrete Aufgaben auf unserer Website lösen. Der erste Durchgang vor P5 (20.–23.11.2026) hat gezeigt, dass alle Kernabläufe ohne Hilfe gelingen, die Orientierung bei der Erstnutzung aber Zeit kostet (QR-06 in 1 von 3 Fällen erfüllt, `ergebnisse_p5.md`). Daraus wurden die Verbesserungen K1 bis K3 abgeleitet (#50, #51, #52), die vor diesem Durchgang umgesetzt werden.

Der Durchgang zu P6 verfolgt drei Ziele: Er misst mit denselben Personen und denselben Aufgaben, ob K1 bis K3 die Bearbeitung messbar erleichtern (Vergleich mit P5), er prüft QR-05 und QR-06 erneut, und er setzt K6 um: Eine Planungsperson plant zusätzlich eine Woche mit dem realistischen Bedarf ihrer eigenen Filiale und beurteilt, ob sie den Plan so einsetzen würde. Aufgabe M2 wird nicht wiederholt, weil sie am 03.12.2026 in einer eigenen Wiederholung mit 3 von 3 bestanden wurde (`ergebnisse_p5.md`, Abschnitt 6).

## 2 Teilnehmende und Zuordnung

Es nehmen dieselben sechs Personen teil wie in P5, damit sich Veränderungen direkt vergleichen lassen. Aus den Fehlern in P5 gilt: Jede Planungsperson hat ein **eigenes Konto** und einen **eigenen Monat**, jede Mitarbeiterperson ein eigenes Konto, und niemand teilt Daten mit einer anderen Testperson.

| Kennung | Rolle | Betrieb | FB-Nr. | Betreut von | Demokonto | Planungsmonat | Woche für P1 bzw. M1 |
|---|---|---|---|---|---|---|---|
| NT-P1 | Planung | Einzelhandel (Deichmann) | FB-22 | Asif | planung1@example.com | Februar 2027 | Mo 01.02.–Sa 06.02.2027 |
| NT-M1 | Mitarbeitende | Einzelhandel (Deichmann) | FB-23 | Asif | mia.hansen@example.com | Februar 2027 | Mo 01.02.–Fr 05.02.2027 |
| NT-P2 | Planung | Einzelhandel (Netto) | FB-24 | Anil | planung2@example.com | März 2027 | Mo 01.03.–Sa 06.03.2027 |
| NT-M2 | Mitarbeitende | Einzelhandel (Netto) | FB-25 | Anil | tom.weber@example.com | März 2027 | Mo 01.03.–Fr 05.03.2027 |
| NT-P3 | Planung | Dienstleistung | FB-26 | Bennet | planung3@example.com | April 2027 | Mo 05.04.–Sa 10.04.2027 |
| NT-M3 | Mitarbeitende | Dienstleistung | FB-27 | Bennet | lina.schulz@example.com | April 2027 | Mo 05.04.–Fr 09.04.2027 |

Die Aufgabenblätter sind je Person bereits ausgefüllt (Konto, Monat, Woche), damit beim Versand keine Verwechslung entsteht. Die Aprilwoche beginnt am 05.04.2027, weil der 29.03.2027 (Ostermontag) und der 26.03.2027 (Karfreitag) Feiertage sind. Passwort aller Demokonten: `ShiftDemo2026!`. Es werden ausschließlich fiktive Personendaten eingegeben; die Ergebnisse werden pseudonymisiert als FB-22 bis FB-27 in `docs/feedback/feedback.md` übernommen.

## 3 Vorbereitung der Demo (Bennet, bis Fr 04.12.2026)

Dezember 2026 und Januar 2027 wurden in P5 bearbeitet und sind deshalb nicht mehr unberührt. `prepare_usertests` wird um drei neue Testmonate und drei Planungskonten im Demobetrieb erweitert und stellt folgenden Zustand her:

1. Die Konten `planung1@example.com` bis `planung3@example.com` gehören zum Demobetrieb und zur Gruppe „Planung“.
2. Februar, März und April 2027 sind geöffnet, Abgabefrist jeweils **08.12.2026**. Die Demo arbeitet mit dem echten Datum; die Frist liegt deshalb nach dem Testwochenende.
3. In jedem Testmonat haben alle Mitarbeitenden außer der jeweiligen Testperson (Mia im Februar, Tom im März, Lina im April) bereits Verfügbarkeiten abgegeben.
4. In keinem Testmonat ist Personalbedarf eingetragen; das ist Aufgabe P1.
5. Je Monat ist eine Spätschicht für niemanden verfügbar, damit Aufgabe P2 eine Lücke findet: Fr 12.02., Fr 12.03. und Fr 16.04.2027.
6. Das Kommando bleibt idempotent: Ein Neustart der Demo (Render schläft nach Inaktivität) verändert keine laufenden Tests. Abgesichert durch Komponententests in `UserTestSetupTests`.

Zusätzlich müssen K1 (Wochenauswahl aktualisiert sofort), K2 („Nächste Schritte“ auf der Startseite) und K3 (Hinweis im Bedarfsformular) vor dem ersten Test in der Demo sichtbar sein; sonst misst der Durchgang denselben Stand wie P5. Ist eine Verbesserung bis zum Testbeginn nicht live, wird das in der Auswertung vermerkt.

**Rauchtest vor dem Versand:** Mit `planung1` den Februar öffnen (kein Bedarf, 1 offene Abgabe), mit `mia.hansen` den Februar öffnen (Verfügbarkeit leer, Frist 08.12.), mit `lina.schulz` den April öffnen. Erst danach werden die Aufgabenblätter verschickt; ab dann wird an der Demo nichts mehr geändert.

## 4 Ablauf und Zeitplan

| Wann | Was | Wer |
|---|---|---|
| Do 03.12. | Termine mit allen sechs Personen vereinbaren | Asif, Anil, Bennet |
| Fr 04.12. abends | Demo vorbereitet, K1–K3 live, Rauchtest bestanden | Bennet |
| Sa 05.12. | Mitarbeitende bearbeiten M1 | NT-M1 bis NT-M3 |
| Sa 05.–Mo 07.12. | Planungspersonen bearbeiten P1–P4 (nach der Mitarbeiterperson desselben Monats) | NT-P1 bis NT-P3 |
| Mo 07.12., 20 Uhr | Alle Bögen mit Screenshots liegen vor; Kontrolle in der Demo | Betreuende |
| Di 08.12. | Auswertung `ergebnisse_p6.md`, FB-Einträge, Konsequenzen, PO-Entscheidungen | Asif, Anil |

Die Tests laufen wie in P5 unmoderiert: Die Person erhält ihr Aufgabenblatt per E-Mail oder Messenger, bearbeitet es allein auf ihrem eigenen Gerät und trägt Ergebnis, Zeit und Einschätzung selbst ein. Es wird keine Hilfe gegeben und keine Beispielantwort vorgegeben; genau das zeigt, wo die Oberfläche nicht selbsterklärend ist (Nielsen/Landauer 1993). Die betreuende Person ist nur bei technischen Problemen erreichbar und notiert jede Rückfrage, weil sie selbst ein Befund ist.

**Regeln aus P5:**

1. **Screenshot ist Pflicht.** Planungspersonen schicken einen Screenshot nach P2 (besetzte Lücke) und nach P3 (veröffentlichter Plan), Mitarbeitende nach M1 (Status „Abgegeben“). Ein Bogen ohne Screenshot wird zurückgegeben, bevor er ausgewertet wird.
2. Die Testperson füllt den Bogen selbst aus; die betreuende Person überträgt nichts aus Gesprächen.
3. Die betreuende Person kontrolliert das Ergebnis direkt nach dem Test in der Demo (Abschnitt 5).

## 5 Aufgaben, Messgrößen und Erfolgskriterien

| Testfall | Aufgabe | Rolle | Vergleich mit P5 |
|---|---|---|---|
| TC-M-01 | M1 Verfügbarkeiten (10 Slots) eintragen und abgeben | Mitarbeitende | gleiche Aufgabe |
| TC-M-03 | P1 Bedarf einer Woche eintragen und auf den Monat übernehmen | Planung | gleiche Aufgabe |
| TC-M-04 | P2 Plan erzeugen und eine Lücke manuell schließen | Planung | gleiche Aufgabe |
| TC-M-05 | P3 Plan veröffentlichen | Planung | gleiche Aufgabe |
| K6 | P4 Praxistest: eine Woche mit dem realistischen Bedarf der eigenen Filiale planen und beurteilen | Planung | neu, nicht Teil von QR-06 |

| Messgröße | Erhebung | Kriterium | Wert P5 |
|---|---|---|---|
| Aufgabenerfolg | Selbstauskunft und Kontrolle in der Demo | alle Aufgaben „ja“ | 12 von 12 |
| QR-05 Eingabeaufwand | Dauer M1 | ≤ 5 min | 2 von 3 (10 / 5 / 5 min) |
| QR-06 Planungsaufwand | Dauer P1 + P2 + P3 | ≤ 30 min | 1 von 3 (40 / 65 / 25 min) |
| Schwierigkeit je Aufgabe | Single Ease Question, 1–7 (Sauro/Dumas 2009) | Median ≥ 5 | Median 5 |
| Gesamturteil | UMUX-LITE, zwei Aussagen, 1–7 (Lewis et al. 2013) | Mittelwert je Aussage ≥ 5 | 5,3 / 5,5 |
| Wirkung K1–K3 | Freitext und SEQ von P1 | P1 nicht mehr schwierigste Aufgabe (P5: SEQ 4–5) | – |
| Praxistauglichkeit (K6) | P4: „Würden Sie diesen Plan so veröffentlichen?“ | dokumentiert, mit Begründung | – |

**Kontrolle in der Demo** durch die betreuende Person direkt nach dem Test: Abgabe der Testperson vorhanden (M1), Bedarf im Testmonat gespeichert (P1), Plan erzeugt und die Lückenschicht besetzt (P2), Plan veröffentlicht (P3). Weil P4 den Plan neu erzeugt und dabei manuelle Korrekturen ersetzt, wird P2 im **veröffentlichten** Plan geprüft; der Stand von P3 bleibt dort erhalten. P4 wird über die zweite Woche des Monats im erzeugten Plan kontrolliert. Abweichungen zwischen Selbstauskunft und Demo werden in der Auswertung vermerkt.

## 6 Auswertung und Dokumentation

Die ausgefüllten Bögen und Screenshots werden in `docs/testing/nutzertests/ergebnisse_p6.md` übertragen (Vorlage `auswertung_vorlage.md`) und den Werten aus P5 gegenübergestellt. Jedes Problem wird als FB-Eintrag mit Konsequenz in die Feedback-Dokumentation übernommen; echte Fehler werden zusätzlich als Bug-Issue angelegt (Testkonzept, Abschnitt 8). Die Konsequenzen entscheidet der Product Owner und dokumentiert sie als E-05 in `feedback.md`. Die Ergebnisse fließen in den Testbericht P6 und die P6-Präsentation (Checkliste 6.7) ein. Die Aufgabenblätter liegen als Markdown-Vorlage in `aufgaben_planung.md` und `aufgaben_mitarbeitende.md`; versendet werden personalisierte Word-Fassungen.

## Literatur

- Lewis, J. R.; Utesch, B. S.; Maher, D. E. (2013): UMUX-LITE: When there's no time for the SUS. In: *Proc. CHI 2013*, S. 2099–2102.
- Nielsen, J.; Landauer, T. K. (1993): A mathematical model of the finding of usability problems. In: *Proc. INTERACT/CHI '93*, S. 206–213.
- Sauro, J.; Dumas, J. S. (2009): Comparison of three one-question, post-task usability questionnaires. In: *Proc. CHI 2009*, S. 1599–1608.
