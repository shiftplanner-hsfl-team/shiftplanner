**Anforderungsdokument**

ShiftPlanner: fairer, nachvollziehbarer Schichtplan für kleine Betriebe

Software-Projekt WS 2026/27 \| Hochschule Flensburg \| Abschlussversion
zu P7 und Projektabgabe (fortgeschrieben aus P2 bis P6) \| Stand
16.12.2026

|                         |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Team**                | Muhammed Asif Shahul Hameed (Anforderungen und Management), Mahdi Fazeli (Architektur und Entwurf), Bennet Schalow (Implementierung), Anil Duth (Qualitätssicherung)                                                                                                                                                                                                                                                                                                                                                             |
| **Hauptverantwortlich** | Muhammed Asif Shahul Hameed                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Anteile der Autoren** | Muhammed Asif Shahul Hameed 55 %, Anil Duth 20 %, Mahdi Fazeli 15 %, Bennet Schalow 10 %                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **Umfang**              | 33 Anforderungen: 26 funktionale (REQ-01 bis REQ-26, davon REQ-12 in RB-01 überführt) und 7 Qualitätsanforderungen (QR-01 bis QR-07); dazu 4 Rahmenbedingungen (RB-01 bis RB-04) und 7 Use Cases (UC-01 bis UC-07)                                                                                                                                                                                                                                                                                                               |
| **Status**              | Abschlussstand nach drei Sprints und fünf Feedbackrunden (FB-01 bis FB-27). Umgesetzt und getestet sind 14 funktionale Anforderungen (REQ-01 bis REQ-11, REQ-14, REQ-15, REQ-22) sowie RB-01 und RB-03; 11 Anforderungen bleiben begründet im Backlog (Abschnitt 6). Die Qualitätsanforderungen wurden in zwei aufgabenbasierten Nutzertests mit realen Planungspersonen und Mitarbeitenden validiert (Abschnitt 11); QR-05 ist nicht erfüllt. Umsetzung, Code und Tests je Anforderung: docs/requirements/mvp.md im Repository. |

# **1 Ziele**

**Z1** Der Chef erstellt einen Monatsplan in deutlich kürzerer Zeit als
heute (heute 2 bis 10 Stunden pro Planung).

**Z2** Mitarbeitende tragen ihre Verfügbarkeit einfach auf dem
Smartphone ein und können ihre Wünsche über Prioritäten ausdrücken.

**Z3** Der Plan ist fair und nachvollziehbar: Prioritäten werden
berücksichtigt, die Verteilung lässt sich erklären.

**Z4** Der Plan hält rechtliche und vertragliche Regeln ein (ArbZG,
Vertragsstunden, Urlaub, Feiertage).

**Z5** Personenbezogene Daten sind geschützt: Verfügbarkeiten sehen nur
der Mitarbeitende selbst und der Chef.

Die Ziele sind Teil der Notation (siehe Abschnitt 3) und liefern das
„Warum“ hinter den einzelnen Anforderungen.

# **2 Vorgehen der Anforderungserhebung**

Wir sind in sechs Schritten vorgegangen, angelehnt an die
Kernaktivitäten Erheben, Dokumentieren, Prüfen und Verwalten nach Pohl
und Rupp (2021). Das Ziel ist, dass jede wichtige Anforderung auf mehr
als einer Quelle beruht.

| **Nr.** | **Schritt**      | **Umsetzung bei uns**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|---------|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Annahmen sammeln | Erfahrung im Team (u. a. aus Filialen großer Handelsketten) und Hypothesen aus P1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 2       | Befragen         | Zwei Leitfäden mit Mehrfachauswahl (Planer, Mitarbeitende) als Interview oder Fragebogen; 7 Rückmeldungen vom 08.10. bis 13.10.2026.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 3       | Auswerten        | Aussagen nach Themen sortiert und je Gruppe ausgezählt (z. B. „3 von 3 Planern“).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 4       | Dokumentieren    | Anforderungen im einheitlichen Template mit Quelle (FB-ID), Begründung und Stakeholder.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5       | Validieren       | Rückmeldung zum Prototyp mit vier Screenshots (FB-08 bis FB-11, 26.10.2026) und zum Sprint-1-Inkrement (FB-12 bis FB-15, 09.11.2026). Danach zwei aufgabenbasierte Nutzertests auf der Online-Demo mit eigenen Testkonten je Betrieb (Feedback P4): Runde 4 mit drei Betrieben (FB-16 bis FB-21, 20.–23.11.2026, Wiederholung von M2 am 03.12.2026) und Runde 5 (FB-22 bis FB-27, 03.–07.12.2026). Gemessen wurden Zeit, Lösungserfolg, Schwierigkeit (SEQ) und Gesamturteil (UMUX-LITE); die Ergebnisse gegen die Zielwerte der Qualitätsanforderungen zeigt Abschnitt 11. Jede Runde schließt eine Feedbackschleife im Sinne von Build–Measure–Learn (Ries 2011). |
| 6       | Verwalten        | Eindeutige IDs, Backlog im GitHub-Board (Produkt-Board und Management-Board, Issues mit Milestones je Sprint), Änderungsprotokoll je ID; jede Umsetzung per Pull Request mit „Closes \#…“ verknüpft.                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

## **Befragte (alle Angaben pseudonymisiert)**

| **ID** | **Rolle**                          | **Branche und Größe**       | **Methode**                       | **Datum**      | **Durchgeführt von** |
|--------|------------------------------------|-----------------------------|-----------------------------------|----------------|----------------------|
| FB-01  | Planer 1                           | Einzelhandel, 16–30 MA      | Fragebogen                        | 08.10.2026     | Anil                 |
| FB-02  | Planer 2                           | Einzelhandel, 5–15 MA       | Interview live                    | 09.10.2026     | Asif                 |
| FB-03  | Mitarbeiter 1                      | Gastronomie, Vollzeit       | Fragebogen                        | 09.10.2026     | Anil                 |
| FB-04  | Mitarbeiter 2                      | Einzelhandel, Vollzeit      | Fragebogen                        | 09.10.2026     | Anil                 |
| FB-05  | Mitarbeiter 3                      | Einzelhandel, Studierend    | Telefoninterview                  | 12.10.2026     | Asif                 |
| FB-06  | Planer 3                           | Einzelhandel, 6–15 MA       | Fragebogen                        | 12.10.2026     | Mahdi                |
| FB-07  | Mitarbeiter 4                      | Werkstudent                 | Fragebogen                        | 13.10.2026     | Bennet               |
| FB-08  | Planer 1 (wie FB-01)               | Einzelhandel, 16–30 MA      | Fragebogen mit Prototyp           | 26.10.2026     | Mahdi                |
| FB-09  | Mitarbeiter 5                      | Einzelhandel, Vollzeit      | Fragebogen mit Prototyp           | 26.10.2026     | Mahdi                |
| FB-10  | Planer 2 (wie FB-02)               | Einzelhandel, 5–15 MA       | Fragebogen mit Prototyp           | 26.10.2026     | Asif                 |
| FB-11  | Mitarbeiter 6                      | Einzelhandel, Vollzeit      | Fragebogen mit Prototyp           | 26.10.2026     | Asif                 |
| FB-12  | Planer 1 (wie FB-01, FB-08)        | Einzelhandel, 16–30 MA      | Fragebogen zum Sprint-1-Inkrement | 09.11.2026     | Anil                 |
| FB-13  | Mitarbeiter 5 (wie FB-09)          | Einzelhandel, Vollzeit      | Fragebogen zum Sprint-1-Inkrement | 09.11.2026     | Anil                 |
| FB-14  | Planer 2 (wie FB-02, FB-10)        | Einzelhandel, 5–15 MA       | Fragebogen zum Sprint-1-Inkrement | 09.11.2026     | Asif                 |
| FB-15  | Mitarbeiter 6 (wie FB-11)          | Einzelhandel, Vollzeit      | Fragebogen zum Sprint-1-Inkrement | 09.11.2026     | Asif                 |
| FB-16  | Planer 2 (wie FB-02, FB-10, FB-14) | Einzelhandel, 5–15 MA       | Aufgabenbasierter Test (P1–P3)    | 20.–23.11.2026 | Asif                 |
| FB-17  | Mitarbeiter 6 (wie FB-11, FB-15)   | Einzelhandel, Vollzeit      | Aufgabenbasierter Test (M1–M2)    | 20.–23.11.2026 | Asif                 |
| FB-18  | Planer 1 (wie FB-01, FB-08, FB-12) | Einzelhandel, 16–30 MA      | Aufgabenbasierter Test (P1–P3)    | 20.–23.11.2026 | Anil                 |
| FB-19  | Mitarbeiter 5 (wie FB-09, FB-13)   | Einzelhandel, Vollzeit      | Aufgabenbasierter Test (M1–M2)    | 20.–23.11.2026 | Anil                 |
| FB-20  | Planer 4 (neu)                     | Dienstleistung              | Aufgabenbasierter Test (P1–P3)    | 20.–23.11.2026 | Bennet               |
| FB-21  | Mitarbeiter 4 (wie FB-07)          | Dienstleistung, Werkstudent | Aufgabenbasierter Test (M1–M2)    | 20.–23.11.2026 | Bennet               |
| FB-22  | Planer 2 (wie FB-16)               | Einzelhandel, 5–15 MA       | Aufgabenbasierter Test (P1–P4)    | 03.12.2026     | Mahdi                |
| FB-23  | Mitarbeiter 6 (wie FB-17)          | Einzelhandel, Vollzeit      | Aufgabenbasierter Test (M1)       | 03.12.2026     | Mahdi                |
| FB-24  | Planer 1 (wie FB-18)               | Einzelhandel, 16–30 MA      | Aufgabenbasierter Test (P1–P4)    | 03.12.2026     | Anil                 |
| FB-25  | Mitarbeiter 5 (wie FB-19)          | Einzelhandel, Vollzeit      | Aufgabenbasierter Test (M1)       | 03.12.2026     | Anil                 |
| FB-26  | Planer 4 (wie FB-20)               | Dienstleistung              | Aufgabenbasierter Test (P1–P4)    | 07.12.2026     | Bennet               |
| FB-27  | Mitarbeiter 4 (wie FB-21)          | Dienstleistung, Werkstudent | Aufgabenbasierter Test (M1)       | 07.12.2026     | Bennet               |

Einschränkungen: Die Planer kommen überwiegend aus dem Einzelhandel;
seit Runde 4 ist ein Dienstleistungsbetrieb beteiligt (FB-20, FB-26).
Die Stichprobe ist klein (zehn Personen aus fünf Betrieben, sieben davon
mehrfach befragt). Zu den Planerfragen der Runde 1 liegen keine
Originalnotizen vor; in Runde 3 entscheidet bei 1 : 1-Widersprüchen der
Product Owner. In Runde 4 waren die Antworten zu M2 nicht auswertbar und
wurden am 03.12. wiederholt; in Runde 5 widersprechen sich bei zwei
Personen Angabe und Screenshot, ausgewertet wird dann der Screenshot.
Die Zielwerte von QR-01, QR-05 und QR-06 sind Teamvorschläge; ihre
Messung zeigt Abschnitt 11.

# **3 Notation und Template**

Wir verwenden vier sich ergänzende Formen: Ziele (das Warum), Use Cases
im Use-Case-Template (Abläufe mit Alternativ- und Fehlerabläufen, siehe
Abschnitt 5), User Stories mit Akzeptanzkriterien in der Form Gegeben,
Wenn, Dann (testbare funktionale Anforderungen) und Qualitätssätze „Das
System muss …“ mit Messwert. Use Cases und User Stories sind
schrittgenau verbunden: Jeder Use-Case-Schritt nennt die
Akzeptanzkriterien, die er umsetzt, und jede Anforderung nennt ihren Use
Case. Rahmenbedingungen (Abschnitt 4) begrenzen zusätzlich den
Lösungsraum. Jede Anforderung hat dieselben Felder: Die Formen stützen
sich auf Pohl und Rupp (2021), Cohn (2004) für User Stories, North
(2006) für die Form Gegeben, Wenn, Dann und Cockburn (2001) für das
Use-Case-Template.

|                        |                                                                                                                                    |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **ID**                 | REQ-nn (funktional) oder QR-nn (Qualität)                                                                                          |
| **Text**               | User Story oder Qualitätssatz                                                                                                      |
| **Akzeptanzkriterien** | Gegeben, Wenn, Dann mit konkreten Werten                                                                                           |
| **Begründung**         | Warum es die Anforderung gibt                                                                                                      |
| **Stakeholder**        | Wer sie braucht                                                                                                                    |
| **Wichtigkeit**        | Must, Should oder Could                                                                                                            |
| **Umsetzung**          | MVP oder Sprint 1 bis 4 nach dem MVP, „später“ ohne Termin                                                                         |
| **Quelle**             | FB-ID der Rückmeldung, P1-Feedback oder „Team“ (Annahme, noch nicht durch Befragte gestützt)                                       |
| **Use Case**           | Use Case und Schritt, in dem die Anforderung umgesetzt wird (z. B. UC-04, Schritt 3)                                               |
| **Stand**              | Tatsächlicher Stand zum Abschluss: umgesetzt und getestet (Kalender-Sprint, Pull Request), Backlog (mit Begründung) oder überführt |

## **Festlegungen**

- **Slot** = Tag in Kombination mit einer Schichtvorlage, zum Beispiel
  Montag, Früh.

- **Priorität** gehört immer zu einem Slot: 1 = bevorzugt, 2 = möglich,
  3 = nur wenn nötig.

- **Wichtigkeit** (Must, Should, Could) ist bewusst getrennt von der
  Priorität 1 bis 3 der Verfügbarkeit, die ein Produktmerkmal ist.

- **Sprint 1 bis 4** im Feld „Umsetzung“ bezeichnet die ursprünglich
  geplante Reihenfolge nach dem MVP, nicht Kalenderwochen. Das Feld
  „Stand“ nennt den tatsächlich umgesetzten Kalender-Sprint wie im
  Management-Bericht (Sprint 1: 02.–15.11., Sprint 2: 16.–29.11., Sprint
  3: 30.11.–13.12.2026).

- **MVP** ist das erste lauffähige Minimum (REQ-01 bis REQ-10 und QR-01
  bis QR-07); alles Weitere wird in späteren Sprints ergänzt.

- **Rahmenbedingung** (RB-nn) ist eine von außen vorgegebene, nicht
  verhandelbare Einschränkung aus Gesetz oder Organisation. Sie wird
  nicht von Stakeholdern gewünscht und ist deshalb keine Anforderung
  (Feedback P2).

# **4 Rahmenbedingungen**

Rahmenbedingungen sind von außen vorgegebene, nicht verhandelbare
Einschränkungen aus Gesetz und Organisation. Anders als Anforderungen
werden sie nicht von Stakeholdern gewünscht, sondern begrenzen den
Lösungsraum, in dem ShiftPlanner Anforderungen erfüllen darf. Jede
Rahmenbedingung benennt ihre Herkunft, ihre Auswirkung auf das Produkt
und die Anforderungen bzw. Architekturelemente, die sie umsetzen. Der
Abschnitt ist auf das Feedback zu P2 zurückzuführen („Das ArbZG ist eine
Rahmenbedingung, keine Anforderung“).

| **ID** | **Rahmenbedingung**                      | **Art**         | **Umgesetzt durch**                         | **Stand (Abschluss)**                                  |
|--------|------------------------------------------|-----------------|---------------------------------------------|--------------------------------------------------------|
| RB-01  | Arbeitszeitgesetz (ArbZG)                | gesetzlich      | Regelmodul der Planerzeugung (ehem. REQ-12) | umgesetzt und getestet (Sprint 1, Regelmodul rules.py) |
| RB-02  | Datenschutz-Grundverordnung (DSGVO)      | gesetzlich      | QR-03, QR-04                                | umgesetzt und getestet                                 |
| RB-03  | Gesetzliche Feiertage Schleswig-Holstein | gesetzlich      | Planungskalender (Feiertage aus REQ-14)     | umgesetzt und getestet (Sprint 1)                      |
| RB-04  | Mitbestimmung des Betriebsrats (BetrVG)  | organisatorisch | Produktgrundsätze, REQ-11, REQ-17           | Grundsatz festgelegt                                   |

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>RB-01 Arbeitszeitgesetz (ArbZG)</strong></td>
</tr>
<tr class="even">
<td><strong>Inhalt</strong></td>
<td><p>§ 3: werktägliche Arbeitszeit höchstens 8 Stunden; bis zu 10
Stunden, wenn innerhalb von 6 Kalendermonaten oder 24 Wochen im
Durchschnitt 8 Stunden werktäglich nicht überschritten werden.</p>
<p>§ 4: Ruhepause von mindestens 30 Minuten bei mehr als 6 Stunden, von
45 Minuten bei mehr als 9 Stunden Arbeitszeit.</p>
<p>§ 5: ununterbrochene Ruhezeit von mindestens 11 Stunden nach Ende der
täglichen Arbeitszeit.</p>
<p>§ 9: Sonn- und Feiertagsruhe; Ausnahmen regelt § 10.</p></td>
</tr>
<tr class="odd">
<td><strong>Herkunft</strong></td>
<td>FB-01/02/06 (alle: ArbZG zwingend); Feedback Prof. Petersen zu P2.
Die Werte wurden am Gesetzestext geprüft.</td>
</tr>
<tr class="even">
<td><strong>Auswirkung</strong></td>
<td>Die Planerzeugung darf keine Zuweisung erzeugen, die eine dieser
Grenzen verletzt; nicht besetzbare Schichten werden als „unbesetzt“
ausgewiesen. Die Grenzwerte werden als Parameter eines Regelmoduls
geführt, weil eine Reform des ArbZG diskutiert wird (Referentenentwurf
Juni 2026: Wochenhöchstarbeitszeit statt täglicher Höchstgrenze; nicht
in Kraft).</td>
</tr>
<tr class="odd">
<td><strong>Umsetzung</strong></td>
<td>Sprint 1 (umgesetzt, PR #31): Regelmodul rules.py in der
Kandidatenfilterung der Planerzeugung; geprüft werden höchstens 10
Stunden je Tag, höchstens 48 Stunden je Kalenderwoche, mindestens 11
Stunden Ruhezeit und die Pausen nach § 4 (im Plan ausgewiesen). Bei der
manuellen Korrektur werden Verstöße blockiert (Entscheidung E-01,
REQ-11). Ausgleichszeitraum nach § 3 Satz 2 wird nicht
nachgehalten.</td>
</tr>
<tr class="even">
<td><strong>Ersetzt</strong></td>
<td>REQ-12 (Vermerk „überführt in RB-01“, ID bleibt zur
Rückverfolgbarkeit bestehen)</td>
</tr>
</tbody>
</table>

|                                               |                                                                                                                                                                                                                    |
|-----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **RB-02 Datenschutz-Grundverordnung (DSGVO)** |                                                                                                                                                                                                                    |
| **Inhalt**                                    | Grundsatz der Datenminimierung (Art. 5 Abs. 1 lit. c DSGVO); Datenschutz durch Technikgestaltung und datenschutzfreundliche Voreinstellungen (Art. 25 DSGVO). Verfügbarkeiten und Urlaube sind Beschäftigtendaten. |
| **Herkunft**                                  | FB-03/04/05/07 (Verfügbarkeiten nur für den Chef sichtbar, Datenschutzbedenken)                                                                                                                                    |
| **Auswirkung**                                | Verfügbarkeiten sieht ausschließlich die betroffene Person und der Chef; Gründe für Sperrzeiten oder Urlaube werden nicht erhoben.                                                                                 |
| **Umsetzung**                                 | QR-03 und QR-04; im Prototyp umgesetzt und durch automatisierte Tests geprüft.                                                                                                                                     |

|                                                    |                                                                                                                                                                                                                         |
|----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **RB-03 Gesetzliche Feiertage Schleswig-Holstein** |                                                                                                                                                                                                                         |
| **Inhalt**                                         | Neujahr, Karfreitag, Ostermontag, 1. Mai, Christi Himmelfahrt, Pfingstmontag, Tag der Deutschen Einheit, Reformationstag (31. Oktober), 1. und 2. Weihnachtstag; in Verbindung mit § 9 ArbZG grundsätzlich Arbeitsruhe. |
| **Herkunft**                                       | Zielgruppe in Schleswig-Holstein (alle befragten Planerbetriebe); rechtliche Regeln aus P1                                                                                                                              |
| **Auswirkung**                                     | Feiertage werden im Planungskalender gekennzeichnet und standardmäßig ohne Bedarf angelegt; der Chef kann bei zulässigen Ausnahmen Bedarf erfassen.                                                                     |
| **Umsetzung**                                      | Sprint 1 (umgesetzt, PR \#31): Feiertage werden im Planungskalender gekennzeichnet und beim Übertragen einer Woche auf den Monat ohne Bedarf gelassen; der Chef kann bei zulässigen Ausnahmen Bedarf erfassen.          |
| **Ersetzt**                                        | Feiertagsteil von REQ-14 (Urlaub bleibt REQ-14)                                                                                                                                                                         |

|                                                   |                                                                                                                                                                                                                                                                                      |
|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **RB-04 Mitbestimmung des Betriebsrats (BetrVG)** |                                                                                                                                                                                                                                                                                      |
| **Inhalt**                                        | Mitbestimmungsrecht des Betriebsrats bei Beginn und Ende der täglichen Arbeitszeit und ihrer Verteilung auf die Wochentage (§ 87 Abs. 1 Nr. 2 BetrVG) sowie bei technischen Einrichtungen, die zur Überwachung von Verhalten oder Leistung bestimmt sind (§ 87 Abs. 1 Nr. 6 BetrVG). |
| **Herkunft**                                      | FB-01/02/06 (Einführung nur mit Zustimmung von Geschäftsführung, Betriebsrat oder Zentrale)                                                                                                                                                                                          |
| **Auswirkung**                                    | Keine eigene Funktion, sondern drei Produktgrundsätze: ShiftPlanner erhebt und bewertet keine Leistungs- oder Verhaltensdaten; jede Zuweisung ist nachvollziehbar (REQ-17); der Chef behält die Entscheidungshoheit und kann den Plan korrigieren (REQ-11).                          |
| **Umsetzung**                                     | laufend als Grundsatz; die Planerzeugung im Prototyp ist deterministisch und ohne Leistungsbewertung.                                                                                                                                                                                |

# **5 Use Cases (UC-01 bis UC-07)**

Der Use Case UC-01 aus P2 wurde nach dem Feedback zu P2 in fünf Use
Cases im Use-Case-Template aufgeteilt. Sie folgen dem Monatsablauf:
Einrichtung (einmalig), Bedarf (bis Ende Woche 1), Verfügbarkeiten (bis
Ende Woche 2) und Plan (Anfang Woche 3). Jeder Schritt verweist auf die
Akzeptanzkriterien (AK) der User Stories, die er umsetzt; die
Gegeben-Wenn-Dann-Kriterien bleiben unverändert in den Anforderungen,
weil sie direkt als Testfälle dienen. Die Abdeckung aller
Akzeptanzkriterien zeigt Abschnitt 5.8. Mit der Umsetzung von REQ-11 und
REQ-15 in Sprint 1 kamen UC-06 (Schichtplan korrigieren) und UC-07
(Schichtplan veröffentlichen und einsehen) hinzu; UC-05 beschreibt
seitdem nur noch die Ansicht.

**Gemeinsame Vorbedingung aller Use Cases (REQ-01):** Der Akteur ist mit
E-Mail und Passwort angemeldet und sieht nur die Funktionen seiner Rolle
(REQ-01 AK 1, AK 2). Eine fehlgeschlagene Anmeldung verweigert den
Zugriff, ohne zu verraten, ob E-Mail oder Passwort falsch war (REQ-01 AK
3).

| **UC** | **Name**                                 | **Primärakteur**    | **User Stories**       | **Stand (Abschluss)**          |
|--------|------------------------------------------|---------------------|------------------------|--------------------------------|
| UC-01  | Betrieb einrichten                       | Chef                | REQ-02, REQ-03         | umgesetzt (ABW-02 geschlossen) |
| UC-02  | Planungsmonat und Bedarf festlegen       | Chef                | REQ-05, REQ-04, REQ-14 | umgesetzt (ABW-01 geschlossen) |
| UC-03  | Verfügbarkeiten abgeben                  | Mitarbeitende       | REQ-06, REQ-07         | umgesetzt (ABW-01 geschlossen) |
| UC-04  | Schichtplan erzeugen                     | Chef                | REQ-08, REQ-09         | umgesetzt                      |
| UC-05  | Schichtplan ansehen                      | Chef                | REQ-10, REQ-09         | umgesetzt                      |
| UC-06  | Schichtplan korrigieren                  | Chef                | REQ-11, REQ-09         | umgesetzt (Sprint 1, PR \#41)  |
| UC-07  | Schichtplan veröffentlichen und einsehen | Chef, Mitarbeitende | REQ-15, REQ-10         | umgesetzt (Sprint 1, PR \#41)  |

## **5.1 UC-01 Betrieb einrichten**

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>UC-01 Betrieb einrichten</strong></td>
</tr>
<tr class="even">
<td><strong>Ziel</strong></td>
<td>Z1</td>
</tr>
<tr class="odd">
<td><strong>Primärakteur</strong></td>
<td>Chef</td>
</tr>
<tr class="even">
<td><strong>Weitere Akteure</strong></td>
<td>Mitarbeitende (erhalten Zugang)</td>
</tr>
<tr class="odd">
<td><strong>Vorbedingung</strong></td>
<td>Chef ist angemeldet (REQ-01).</td>
</tr>
<tr class="even">
<td><strong>Auslöser</strong></td>
<td>Ein neuer Betrieb beginnt mit ShiftPlanner, oder Personal bzw.
Schichtmodell ändern sich.</td>
</tr>
<tr class="odd">
<td><strong>Hauptablauf</strong></td>
<td><p>1. Der Chef öffnet die Mitarbeiterverwaltung.</p>
<p>2. Der Chef legt Mitarbeitende mit Vertragsart (Vollzeit, Teilzeit,
Studierende, Minijob), Wochenstunden und Qualifikationen an.</p>
<p>3. Das System speichert die Angaben; die Person erscheint in der
Mitarbeiterliste und kann sich anmelden (REQ-02 AK 1).</p>
<p>4. Der Chef legt Schichtvorlagen mit Name, Beginn und Ende an (REQ-03
AK 1).</p>
<p>5. Das System stellt die Vorlagen bei der Bedarfseingabe zur Auswahl
bereit (REQ-03 AK 1).</p></td>
</tr>
<tr class="even">
<td><strong>Alternativ- und Fehlerabläufe</strong></td>
<td><p>2a Ein Pflichtfeld fehlt: Das System speichert nicht und benennt
das fehlende Feld (REQ-02 AK 2).</p>
<p>2b Der Chef ändert die Qualifikation einer bestehenden Person: Sie
gilt ab dem nächsten erzeugten Plan, bestehende Pläne bleiben
unverändert (REQ-02 AK 3).</p>
<p>4a Das Ende liegt vor dem Beginn: Das System zeigt eine Fehlermeldung
(REQ-03 AK 2).</p>
<p>4b Der Chef ändert eine bestehende Vorlage: Die Änderung wirkt nur
auf künftige Pläne (REQ-03 AK 3).</p></td>
</tr>
<tr class="odd">
<td><strong>Nachbedingung</strong></td>
<td>Mitarbeitende mit Vertragsdaten und Qualifikationen sowie
Schichtvorlagen sind gespeichert und für die Planung verfügbar.</td>
</tr>
<tr class="even">
<td><strong>User Stories</strong></td>
<td>REQ-02, REQ-03</td>
</tr>
<tr class="odd">
<td><strong>Qualität / RB</strong></td>
<td>QR-03 (Passwörter nur als Hash) · RB-02</td>
</tr>
<tr class="even">
<td><strong>Erweiterungen</strong></td>
<td>REQ-13 Vertragsstunden und Minijob-Grenze (Backlog)</td>
</tr>
<tr class="odd">
<td><strong>Stand (Abschluss)</strong></td>
<td>Umgesetzt (Sprint 1, PR #30): Schichtvorlagen, Qualifikationen und
Anlage von Mitarbeitenden durch den Chef mit Vertragsart, Wochenstunden
und Startpasswort (Schritte 1–5, 2a, 2b, 4a, 4b). ABW-02 geschlossen,
von FB-12 und FB-14 bestätigt.</td>
</tr>
</tbody>
</table>

## **5.2 UC-02 Planungsmonat und Bedarf festlegen**

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>UC-02 Planungsmonat und Bedarf
festlegen</strong></td>
</tr>
<tr class="even">
<td><strong>Ziel</strong></td>
<td>Z1, Z4</td>
</tr>
<tr class="odd">
<td><strong>Primärakteur</strong></td>
<td>Chef</td>
</tr>
<tr class="even">
<td><strong>Weitere Akteure</strong></td>
<td>Mitarbeitende (sehen den offenen Zeitraum)</td>
</tr>
<tr class="odd">
<td><strong>Vorbedingung</strong></td>
<td>Chef ist angemeldet (REQ-01); Schichtvorlagen sind angelegt
(UC-01).</td>
</tr>
<tr class="even">
<td><strong>Auslöser</strong></td>
<td>Die Planung des Folgemonats beginnt (bis Ende Woche 1).</td>
</tr>
<tr class="odd">
<td><strong>Hauptablauf</strong></td>
<td><p>1. Der Chef legt den Planungsmonat mit einer Abgabefrist für
Verfügbarkeiten an.</p>
<p>2. Das System setzt den Zeitraum auf „offen“ und macht ihn für
Mitarbeitende sichtbar (REQ-05 AK 1).</p>
<p>3. Der Chef legt je Tag und Schichtvorlage die benötigte Personenzahl
und optional eine Mindestzahl je Qualifikation fest (REQ-04 AK 1).</p>
<p>4. Der Chef trägt Urlaubstage der Mitarbeitenden ein (REQ-14 AK
1).</p>
<p>5. Das System speichert Bedarf und Urlaub; beide werden bei der
Planung berücksichtigt (REQ-04 AK 1).</p></td>
</tr>
<tr class="even">
<td><strong>Alternativ- und Fehlerabläufe</strong></td>
<td><p>1a Die Frist liegt nach dem Beginn des Zeitraums: Das System
zeigt eine Fehlermeldung (REQ-05 AK 2).</p>
<p>3a Der Bedarf ist 0: Für diese Schicht wird niemand eingeplant
(REQ-04 AK 2).</p>
<p>3b Die Mindestzahl der Qualifikationen übersteigt die Gesamtzahl: Das
System zeigt eine Fehlermeldung (REQ-04 AK 3).</p>
<p>2b Der Chef legt die Öffnungstage des Monats fest; Sonntage sind
optional, Feiertage sind gekennzeichnet (REQ-22 AK 1, RB-03).</p></td>
</tr>
<tr class="odd">
<td><strong>Nachbedingung</strong></td>
<td>Ein offener Planungsmonat mit Frist, gespeichertem Bedarf und
Urlauben liegt vor.</td>
</tr>
<tr class="even">
<td><strong>User Stories</strong></td>
<td>REQ-05, REQ-04, REQ-14</td>
</tr>
<tr class="odd">
<td><strong>Qualität / RB</strong></td>
<td>QR-06 · RB-03 (ab Sprint 1)</td>
</tr>
<tr class="even">
<td><strong>Erweiterungen</strong></td>
<td>REQ-22 Öffnungstage je Monat (Sprint 1); Feiertage gekennzeichnet
und ohne Bedarf vorbelegt (RB-03)</td>
</tr>
<tr class="odd">
<td><strong>Stand (Abschluss)</strong></td>
<td>Umgesetzt (Sprint 1, PR #29, #32): Planungszeitraum mit Abgabefrist
(Schritte 1–2, 1a), Bedarf mit Besetzungsmix, Urlaub, „Woche auf den
Monat kopieren“ und Öffnungstage (REQ-22). ABW-01 geschlossen.</td>
</tr>
</tbody>
</table>

## **5.3 UC-03 Verfügbarkeiten abgeben**

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>UC-03 Verfügbarkeiten abgeben</strong></td>
</tr>
<tr class="even">
<td><strong>Ziel</strong></td>
<td>Z2, Z5</td>
</tr>
<tr class="odd">
<td><strong>Primärakteur</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="even">
<td><strong>Weitere Akteure</strong></td>
<td>Chef (liest die Angaben)</td>
</tr>
<tr class="odd">
<td><strong>Vorbedingung</strong></td>
<td>Die Person ist angemeldet (REQ-01); der Planungsmonat ist offen und
die Frist nicht abgelaufen (UC-02).</td>
</tr>
<tr class="even">
<td><strong>Auslöser</strong></td>
<td>Die Person möchte ihre Verfügbarkeit für den Folgemonat angeben (bis
Ende Woche 2).</td>
</tr>
<tr class="odd">
<td><strong>Hauptablauf</strong></td>
<td><p>1. Die Person öffnet ihre Verfügbarkeiten und sieht nur eigene
Slots (REQ-07 AK 3).</p>
<p>2. Die Person wählt je Slot eine Priorität: 1 = bevorzugt, 2 =
möglich, 3 = nur wenn nötig (REQ-06 AK 1).</p>
<p>3. Das System speichert die Angaben; sie erscheinen in der eigenen
Übersicht und sind für den Chef sichtbar, für andere Mitarbeitende nicht
(REQ-06 AK 1).</p>
<p>4. Bis zur Frist kann die Person Slots ändern oder löschen; die
Änderung gilt für die Planung (REQ-07 AK 1).</p></td>
</tr>
<tr class="even">
<td><strong>Alternativ- und Fehlerabläufe</strong></td>
<td><p>2a Ein Slot soll ohne Priorität gespeichert werden: Das System
lehnt das ab (REQ-06 AK 2).</p>
<p>3a Eine Person ruft die Verfügbarkeiten einer anderen Person auf,
auch per direkter URL: Zugriff verweigert, HTTP 403 (QR-03 AK 1).</p>
<p>4a Die Frist ist abgelaufen: Änderungen sind nicht mehr möglich
(REQ-07 AK 2, REQ-05 AK 3).</p></td>
</tr>
<tr class="odd">
<td><strong>Nachbedingung</strong></td>
<td>Die Verfügbarkeiten liegen vor; Slots ohne Eintrag gelten als „nicht
verfügbar“ (REQ-06 AK 3).</td>
</tr>
<tr class="even">
<td><strong>User Stories</strong></td>
<td>REQ-06, REQ-07</td>
</tr>
<tr class="odd">
<td><strong>Qualität / RB</strong></td>
<td>QR-02, QR-03, QR-04, QR-05 · RB-02</td>
</tr>
<tr class="even">
<td><strong>Erweiterungen</strong></td>
<td>REQ-23 Wochenmuster übernehmen (Backlog)</td>
</tr>
<tr class="odd">
<td><strong>Stand (Abschluss)</strong></td>
<td>Umgesetzt (Sprint 1, PR #29): Schritte 1–4, 2a, 3a und 4a (Sperre
nach Fristablauf), inkl. mobiler Eingabe ab 360 px und Trennung von
Entwurf und Abgabe. QR-05 wurde in zwei Nutzertests gemessen und ist
nicht erfüllt (Abschnitt 11).</td>
</tr>
</tbody>
</table>

## **5.4 UC-04 Schichtplan erzeugen**

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>UC-04 Schichtplan erzeugen</strong></td>
</tr>
<tr class="even">
<td><strong>Ziel</strong></td>
<td>Z1, Z3</td>
</tr>
<tr class="odd">
<td><strong>Primärakteur</strong></td>
<td>Chef</td>
</tr>
<tr class="even">
<td><strong>Weitere Akteure</strong></td>
<td>System (Planerzeugung)</td>
</tr>
<tr class="odd">
<td><strong>Vorbedingung</strong></td>
<td>Chef ist angemeldet (REQ-01); der Bedarf ist gespeichert (UC-02);
die Abgabefrist ist abgelaufen (REQ-05 AK 3) oder alle aktiven
Mitarbeitenden haben bereits abgegeben (REQ-05 AK 4).</td>
</tr>
<tr class="even">
<td><strong>Auslöser</strong></td>
<td>Der Chef wählt „Schichtplan erzeugen“ (Anfang Woche 3).</td>
</tr>
<tr class="odd">
<td><strong>Hauptablauf</strong></td>
<td><p>1. Das System prüft die Vorbedingungen.</p>
<p>2. Das System ermittelt je Slot die verfügbaren Personen mit der
geforderten Qualifikation; Urlaub und zeitliche Überschneidungen am
selben Tag schließen aus (REQ-08 AK 1, AK 3; REQ-14 AK 1).</p>
<p>3. Das System besetzt die Positionen; Personen mit Priorität 1 haben
Vorrang vor 2 und 3 (REQ-08 AK 2).</p>
<p>4. Das System speichert den Plan und zeigt ihn an (weiter mit
UC-05).</p></td>
</tr>
<tr class="even">
<td><strong>Alternativ- und Fehlerabläufe</strong></td>
<td><p>1a Eine Vorbedingung fehlt: Das System nennt die fehlende Eingabe
und erzeugt keinen Plan.</p>
<p>3a Nicht genug verfügbare, qualifizierte Personen: Die Position wird
mit der Zahl fehlender Personen und der fehlenden Qualifikation als
„unbesetzt“ gespeichert; der Plan wird trotzdem erzeugt (REQ-09 AK 1, AK
2).</p></td>
</tr>
<tr class="odd">
<td><strong>Nachbedingung</strong></td>
<td>Ein nur lesbarer Plan liegt vor; identische Eingaben ergeben einen
identischen Plan (REQ-08 AK 4).</td>
</tr>
<tr class="even">
<td><strong>User Stories</strong></td>
<td>REQ-08, REQ-09</td>
</tr>
<tr class="odd">
<td><strong>Qualität / RB</strong></td>
<td>QR-01 · RB-01, RB-03 (ab Sprint 1, Erweiterungspunkt in Schritt
2)</td>
</tr>
<tr class="even">
<td><strong>Erweiterungen</strong></td>
<td>UC-06 (REQ-11), REQ-13, REQ-16, REQ-17, REQ-21</td>
</tr>
<tr class="odd">
<td><strong>Stand (Abschluss)</strong></td>
<td>Umgesetzt (Schritte 1–4, 1a, 3a; ca. 0,1 s bei 30 Mitarbeitenden).
Vorbedingung wie spezifiziert: Frist abgelaufen oder alle aktiven
Mitarbeitenden haben abgegeben (ABW-01 geschlossen). Kandidaten werden
zusätzlich gegen RB-01 geprüft. Nach einer Eingabeänderung wird der Plan
als veraltet markiert.</td>
</tr>
</tbody>
</table>

## **5.5 UC-05 Schichtplan ansehen**

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>UC-05 Schichtplan ansehen</strong></td>
</tr>
<tr class="even">
<td><strong>Ziel</strong></td>
<td>Z3</td>
</tr>
<tr class="odd">
<td><strong>Primärakteur</strong></td>
<td>Chef</td>
</tr>
<tr class="even">
<td><strong>Weitere Akteure</strong></td>
<td>–</td>
</tr>
<tr class="odd">
<td><strong>Vorbedingung</strong></td>
<td>Chef ist angemeldet (REQ-01); ein Plan wurde erzeugt (UC-04).</td>
</tr>
<tr class="even">
<td><strong>Auslöser</strong></td>
<td>Der Chef öffnet den Schichtplan.</td>
</tr>
<tr class="odd">
<td><strong>Hauptablauf</strong></td>
<td><p>1. Der Chef wählt Monat und Woche.</p>
<p>2. Das System zeigt die Schichten je Tag und Woche mit den
zugewiesenen Personen (REQ-10 AK 1).</p>
<p>3. Das System hebt unbesetzte Positionen farblich hervor und zeigt
ihre Gesamtzahl (REQ-10 AK 2, REQ-09 AK 2).</p>
<p>4. Der Chef öffnet die Liste der unbesetzten Schichten mit fehlender
Qualifikation über die Kachel „Unbesetzt“ oder den Hinweis über der
Wochentabelle (REQ-09 AK 1, K7).</p></td>
</tr>
<tr class="even">
<td><strong>Alternativ- und Fehlerabläufe</strong></td>
<td><p>1a Es wurde noch kein Plan erzeugt: Das System verweist auf
UC-04.</p>
<p>1b Eine mitarbeitende Person ruft den Plan auf: Zugriff verweigert,
weil Mitarbeitende den Plan erst nach der Veröffentlichung sehen (REQ-10
AK 3, REQ-15).</p></td>
</tr>
<tr class="odd">
<td><strong>Nachbedingung</strong></td>
<td>Der Chef hat den Plan eingesehen; Änderungen erfolgen über UC-06,
die Veröffentlichung über UC-07.</td>
</tr>
<tr class="even">
<td><strong>User Stories</strong></td>
<td>REQ-10, REQ-09</td>
</tr>
<tr class="odd">
<td><strong>Qualität / RB</strong></td>
<td>QR-03 · RB-02</td>
</tr>
<tr class="even">
<td><strong>Erweiterungen</strong></td>
<td>UC-06, UC-07, REQ-17</td>
</tr>
<tr class="odd">
<td><strong>Stand (Abschluss)</strong></td>
<td>Umgesetzt (Schritte 1–4, 1a, 1b), zusätzlich Hinweis auf einen
veralteten Plan.</td>
</tr>
</tbody>
</table>

## **5.6 UC-06 Schichtplan korrigieren**

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>UC-06 Schichtplan korrigieren</strong></td>
</tr>
<tr class="even">
<td><strong>Ziel</strong></td>
<td>Z3, Z4</td>
</tr>
<tr class="odd">
<td><strong>Primärakteur</strong></td>
<td>Chef</td>
</tr>
<tr class="even">
<td><strong>Weitere Akteure</strong></td>
<td>–</td>
</tr>
<tr class="odd">
<td><strong>Vorbedingung</strong></td>
<td>Chef ist angemeldet (REQ-01); ein Plan wurde erzeugt (UC-04).</td>
</tr>
<tr class="even">
<td><strong>Auslöser</strong></td>
<td>Der Chef wählt im Schichtplan bei einer Position „Besetzung
bearbeiten“ oder in der Liste der unbesetzten Schichten „Position
besetzen“.</td>
</tr>
<tr class="odd">
<td><strong>Hauptablauf</strong></td>
<td><p>1. Das System zeigt die Position mit Tag, Schicht und Rolle sowie
die aktiven Personen des Betriebs.</p>
<p>2. Der Chef wählt eine Person oder „Unbesetzt“ und speichert.</p>
<p>3. Das System prüft die Änderung gegen RB-01 (REQ-11 AK 2).</p>
<p>4. Das System speichert, aktualisiert den Plan und die Zahl
unbesetzter Positionen (REQ-11 AK 1).</p></td>
</tr>
<tr class="even">
<td><strong>Alternativ- und Fehlerabläufe</strong></td>
<td><p>1a Der Chef wählt „Unbesetzte Positionen automatisch füllen“: Das
System besetzt freie Positionen aus den abgegebenen Verfügbarkeiten,
ohne bestehende Zuweisungen zu ändern; weiterhin offene Positionen
bleiben „unbesetzt“ (REQ-09).</p>
<p>2a Der Chef tauscht zwei Positionen: Das System vertauscht die
Personen und prüft beide gegen RB-01.</p>
<p>3a Die Änderung verstößt gegen RB-01: Das System speichert nicht und
nennt den Verstoß mit Paragraf (REQ-11 AK 2, Entscheidung E-01).</p>
<p>3b Die Person ist nicht verfügbar oder hat nur Priorität 3 angegeben:
Das System speichert und zeigt einen Hinweis (REQ-11 AK 3).</p></td>
</tr>
<tr class="odd">
<td><strong>Nachbedingung</strong></td>
<td>Der Plan enthält die Änderung; wurde er bereits veröffentlicht, ist
er als „Unveröffentlichte Änderungen“ markiert (UC-07).</td>
</tr>
<tr class="even">
<td><strong>User Stories</strong></td>
<td>REQ-11, REQ-09</td>
</tr>
<tr class="odd">
<td><strong>Qualität / RB</strong></td>
<td>RB-01 · RB-04 (der Chef behält die Entscheidungshoheit)</td>
</tr>
<tr class="even">
<td><strong>Erweiterungen</strong></td>
<td>REQ-21 Vorschläge; K9 nur geeignete Personen anzeigen (Backlog,
#92)</td>
</tr>
<tr class="odd">
<td><strong>Stand (Abschluss)</strong></td>
<td>Umgesetzt und getestet (Sprint 1, PR #41; DEF-01 behoben mit PR
#42).</td>
</tr>
</tbody>
</table>

## **5.7 UC-07 Schichtplan veröffentlichen und einsehen**

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>UC-07 Schichtplan veröffentlichen und
einsehen</strong></td>
</tr>
<tr class="even">
<td><strong>Ziel</strong></td>
<td>Z2, Z5</td>
</tr>
<tr class="odd">
<td><strong>Primärakteur</strong></td>
<td>Chef</td>
</tr>
<tr class="even">
<td><strong>Weitere Akteure</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Vorbedingung</strong></td>
<td>Ein Plan wurde erzeugt (UC-04) und gegebenenfalls korrigiert
(UC-06).</td>
</tr>
<tr class="even">
<td><strong>Auslöser</strong></td>
<td>Der Chef wählt „Plan veröffentlichen“.</td>
</tr>
<tr class="odd">
<td><strong>Hauptablauf</strong></td>
<td><p>1. Das System zeigt eine Vorschau mit der Zahl der Positionen und
der unbesetzten Positionen.</p>
<p>2. Der Chef bestätigt.</p>
<p>3. Das System speichert eine unveränderliche Kopie des Plans als
veröffentlichten Stand (REQ-15 AK 1).</p>
<p>4. Mitarbeitende öffnen „Mein Schichtplan“ und sehen ihre eigenen
Schichten als Wochenübersicht, auch mobil (REQ-15 AK 1, QR-02).</p></td>
</tr>
<tr class="even">
<td><strong>Alternativ- und Fehlerabläufe</strong></td>
<td><p>1a Die Veröffentlichung liegt weniger als 14 Tage vor Planbeginn:
Das System zeigt einen Hinweis (REQ-15 AK 1, DEF-02).</p>
<p>1b Es gibt unbesetzte Positionen: Das System warnt, die
Veröffentlichung bleibt möglich (REQ-09).</p>
<p>3a Der Plan wurde nach der Veröffentlichung geändert: Der Chef
veröffentlicht die Änderungen erneut; Mitarbeitende sehen bis dahin den
letzten veröffentlichten Stand.</p>
<p>4a Es wurde noch nichts veröffentlicht: Mitarbeitende sehen einen
Hinweis statt eines Plans.</p></td>
</tr>
<tr class="odd">
<td><strong>Nachbedingung</strong></td>
<td>Mitarbeitende sehen nur ihren veröffentlichten Stand und keine
Verfügbarkeiten anderer (QR-03, RB-02).</td>
</tr>
<tr class="even">
<td><strong>User Stories</strong></td>
<td>REQ-15, REQ-10</td>
</tr>
<tr class="odd">
<td><strong>Qualität / RB</strong></td>
<td>QR-02 · QR-03 · RB-02</td>
</tr>
<tr class="even">
<td><strong>Erweiterungen</strong></td>
<td>REQ-18 Genehmigung, REQ-25 Benachrichtigung, REQ-26
Kalenderexport</td>
</tr>
<tr class="odd">
<td><strong>Stand (Abschluss)</strong></td>
<td>Umgesetzt und getestet (Sprint 1, PR #41; DEF-02 behoben mit PR
#66).</td>
</tr>
</tbody>
</table>

## **5.8 Abdeckung der Akzeptanzkriterien (umgesetzte Anforderungen)**

Jedes Akzeptanzkriterium der umgesetzten Anforderungen (REQ-01 bis
REQ-11, REQ-14, REQ-15 und REQ-22) ist mindestens einem Use-Case-Schritt
zugeordnet (S. = Schritt, Vorbed. = Vorbedingung, Nachbed. =
Nachbedingung).

| **User Story** | **AK 1**               | **AK 2**             | **AK 3**                | **AK 4**       |
|----------------|------------------------|----------------------|-------------------------|----------------|
| REQ-01         | alle UC (Vorbed.)      | alle UC (Vorbed.)    | alle UC (Vorbed.)       | –              |
| REQ-02         | UC-01 S. 3             | UC-01 2a             | UC-01 2b                | –              |
| REQ-03         | UC-01 S. 4–5           | UC-01 4a             | UC-01 4b                | –              |
| REQ-04         | UC-02 S. 3, 5          | UC-02 3a             | UC-02 3b                | –              |
| REQ-05         | UC-02 S. 2             | UC-02 1a             | UC-03 4a, UC-04 Vorbed. | UC-04 Vorbed.  |
| REQ-06         | UC-03 S. 2–3           | UC-03 2a             | UC-03 Nachbed.          | –              |
| REQ-07         | UC-03 S. 4             | UC-03 4a             | UC-03 S. 1              | –              |
| REQ-08         | UC-04 S. 2             | UC-04 S. 3           | UC-04 S. 2              | UC-04 Nachbed. |
| REQ-09         | UC-04 3a, UC-05 S. 4   | UC-04 3a, UC-05 S. 3 | –                       | –              |
| REQ-10         | UC-05 S. 2             | UC-05 S. 3           | UC-05 1b, Nachbed.      | –              |
| REQ-14         | UC-02 S. 4, UC-04 S. 2 | –                    | –                       | –              |
| REQ-11         | UC-06 S. 4             | UC-06 S. 3, 3a       | UC-06 3b                | –              |
| REQ-15         | UC-07 S. 3–4, 1a       | –                    | –                       | –              |
| REQ-22         | UC-02 2b               | –                    | –                       | –              |

# **6 Übersicht aller Anforderungen**

| **ID** | **Titel**                                                          | **Wichtigkeit** | **Umsetzung**    | **Stand (16.12.)**                 | **Stakeholder**                 |
|--------|--------------------------------------------------------------------|-----------------|------------------|------------------------------------|---------------------------------|
| REQ-01 | Anmeldung mit Rollen                                               | Must            | MVP              | umgesetzt (MVP, PR \#1)            | Chef, Mitarbeitende             |
| REQ-02 | Mitarbeitende anlegen                                              | Must            | MVP              | umgesetzt (MVP; Sprint 1, PR \#30) | Chef                            |
| REQ-03 | Schichtvorlagen anlegen                                            | Must            | MVP              | umgesetzt (MVP, PR \#1)            | Chef                            |
| REQ-04 | Bedarf pro Schicht eingeben                                        | Must            | MVP              | umgesetzt (MVP, PR \#1)            | Chef                            |
| REQ-05 | Planungszeitraum anlegen                                           | Must            | MVP              | umgesetzt (MVP; Sprint 1, PR \#29) | Chef, Mitarbeitende             |
| REQ-06 | Verfügbarkeit mit Priorität eintragen                              | Must            | MVP              | umgesetzt (MVP, PR \#1)            | Mitarbeitende, Chef             |
| REQ-07 | Eigene Verfügbarkeiten ändern                                      | Should          | MVP              | umgesetzt (MVP; Sprint 1, PR \#29) | Mitarbeitende                   |
| REQ-08 | Plan automatisch erzeugen                                          | Must            | MVP              | umgesetzt (MVP, PR \#1)            | Chef                            |
| REQ-09 | Unbesetzte Schichten markieren                                     | Must            | MVP              | umgesetzt (MVP, PR \#1)            | Chef                            |
| REQ-10 | Plan ansehen                                                       | Must            | MVP              | umgesetzt (MVP, PR \#1)            | Chef                            |
| QR-01  | Planungsdauer                                                      | Should          | MVP              | erfüllt                            | Chef                            |
| QR-02  | Mobile Nutzung                                                     | Must            | MVP              | erfüllt                            | Mitarbeitende                   |
| QR-03  | Zugriffsschutz und Datenschutz                                     | Must            | MVP              | erfüllt                            | Mitarbeitende, Chef             |
| QR-04  | Keine Pflichtgründe für Sperrzeiten                                | Must            | MVP              | erfüllt                            | Mitarbeitende                   |
| QR-05  | Eingabeaufwand der Mitarbeitenden                                  | Should          | MVP              | nicht erfüllt                      | Mitarbeitende                   |
| QR-06  | Planungsaufwand des Chefs                                          | Should          | MVP              | teilweise erfüllt                  | Chef                            |
| QR-07  | Automatisierte Prüfbarkeit (UI-Tests)                              | Must            | MVP              | erfüllt                            | Team, Qualitätssicherung        |
| REQ-11 | Plan manuell korrigieren                                           | Must            | Sprint 1         | umgesetzt (Sprint 1, PR \#41)      | Chef                            |
| REQ-12 | Ruhezeit und Höchstarbeitszeit prüfen (ArbZG) – überführt in RB-01 | –               | RB-01            | überführt (RB-01, PR \#31)         | Chef, Mitarbeitende             |
| REQ-13 | Vertragsstunden und Minijob-Grenze beachten                        | Should          | Sprint 2         | Backlog (geplant, nicht begonnen)  | Chef, Mitarbeitende             |
| REQ-14 | Urlaub berücksichtigen (Feiertage → RB-03)                         | Should          | MVP (vorgezogen) | umgesetzt (MVP)                    | Chef, Mitarbeitende             |
| REQ-15 | Plan veröffentlichen, Mitarbeitende sehen ihn                      | Must            | Sprint 2         | umgesetzt (Sprint 1, PR \#41)      | Mitarbeitende, Chef             |
| REQ-16 | Fairness-Historie                                                  | Should          | Sprint 3         | Backlog                            | Chef, Mitarbeitende             |
| REQ-17 | KI-Erklärung „Warum diese Zuweisung?“                              | Should          | Sprint 3         | Backlog                            | Chef, Mitarbeitende             |
| REQ-18 | Genehmigung durch Vorgesetzte oder Zentrale                        | Could           | Sprint 4         | Backlog                            | Chef, Geschäftsführung/Zentrale |
| REQ-19 | Schichttausch                                                      | Could           | später           | Backlog                            | Mitarbeitende, Chef             |
| REQ-20 | Krankmeldung und kurzfristige Änderung                             | Could           | später           | Backlog                            | Mitarbeitende, Chef             |
| REQ-21 | Vorschläge für unbesetzte Schichten                                | Could           | später           | Backlog                            | Chef                            |
| REQ-22 | Öffnungstage je Planungsmonat festlegen                            | Should          | Sprint 1         | umgesetzt (Sprint 1, PR \#32)      | Chef                            |
| REQ-23 | Wochenmuster für Verfügbarkeiten übernehmen                        | Should          | Sprint 2         | Backlog (geplant, nicht begonnen)  | Mitarbeitende                   |
| REQ-24 | Erinnerung vor Ablauf der Abgabefrist                              | Should          | Sprint 3         | Backlog (geplant, nicht begonnen)  | Mitarbeitende                   |
| REQ-25 | Benachrichtigung bei Planänderungen                                | Could           | später           | Backlog                            | Mitarbeitende                   |
| REQ-26 | Kalenderexport                                                     | Could           | später           | Backlog                            | Mitarbeitende                   |

Umgesetzt heißt: im Code auf main vorhanden und durch automatisierte
Tests belegt (Zuordnung je Anforderung in docs/requirements/mvp.md und
im Testfallkatalog). REQ-13, REQ-23 und REQ-24 waren für Sprint 2 bzw. 3
eingeplant und wurden nicht begonnen. Der Schwerpunkt lag nach dem
Feedback zu P4 und P5 auf Qualität, Tests und zwei Nutzertestrunden; die
Abwesenheit zweier Teammitglieder bei P5 hat die Kapazität zusätzlich
gebunden (Management-Bericht, Abschnitt 4). Der Product Owner hat
Defekte und Bedienprobleme aus den Nutzertests vorgezogen (E-04, E-05),
weil sie den bereits genutzten Kernablauf betreffen.

# **7 Funktionale Anforderungen des MVP (REQ-01 bis REQ-10)**

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-01 Anmeldung mit Rollen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Nutzer möchte ich mich mit E-Mail und Passwort anmelden, damit
nur berechtigte Personen Daten sehen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein Mitarbeitender mit Rolle
„Mitarbeitender“, <strong>wenn</strong> er sich korrekt anmeldet,
<strong>dann</strong> sieht er nur die Funktionen für Mitarbeitende
(eigene Verfügbarkeiten und, sofern veröffentlicht, den eigenen
Schichtplan), aber keine Planungsfunktionen.</p></li>
<li><p><strong>Gegeben</strong> ein Nutzer mit Rolle „Chef“,
<strong>wenn</strong> er sich anmeldet, <strong>dann</strong> sieht er
Mitarbeiterverwaltung, Bedarf und Plan.</p></li>
<li><p><strong>Gegeben</strong> ein falsches Passwort,
<strong>wenn</strong> die Anmeldung erfolgt, <strong>dann</strong> wird
der Zugriff verweigert, ohne zu verraten, ob E-Mail oder Passwort falsch
war.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Voraussetzung für den Datenschutz.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef, Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>Team, FB-03/04/05</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>gemeinsame Vorbedingung aller Use Cases</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-02 Mitarbeitende anlegen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich Mitarbeitende mit Vertragsart (Vollzeit,
Teilzeit, Studierende, Minijob), Wochenstunden und Qualifikationen (z.
B. Kasse/Verkauf, Schlüsselträger, Fachkraft) anlegen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein angemeldeter Chef,
<strong>wenn</strong> er einen Mitarbeitenden mit allen Pflichtfeldern
speichert, <strong>dann</strong> erscheint dieser in der
Mitarbeiterliste und kann sich anmelden.</p></li>
<li><p><strong>Gegeben</strong> fehlende Pflichtfelder,
<strong>wenn</strong> der Chef speichert, <strong>dann</strong> wird
nicht gespeichert und das fehlende Feld benannt.</p></li>
<li><p><strong>Gegeben</strong> ein bestehender Mitarbeitender,
<strong>wenn</strong> der Chef eine Qualifikation ändert,
<strong>dann</strong> gilt sie ab dem nächsten erzeugten Plan,
bestehende Pläne bleiben unverändert.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Die Planung braucht Vertragsart und Qualifikation. Im MVP werden
Wochenstunden nur gespeichert, nicht geprüft (siehe REQ-13).</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06 (alle vier Vertragsarten, Rollen wie
Schlüsselträger)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-01, Schritte 1–3, 2a, 2b</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1; Anlage mit Vertragsart und
Wochenstunden in Sprint 1, PR #30, ABW-02; getrennte Testunternehmen PR
#46).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-03 Schichtvorlagen anlegen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich Schichtvorlagen (Name, Start, Ende, z. B. „Früh
08:00–14:00“) einmalig anlegen und wiederverwenden.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> Name, Start und Ende am selben Tag,
<strong>wenn</strong> der Chef speichert, <strong>dann</strong> ist die
Vorlage bei der Bedarfseingabe auswählbar.</p></li>
<li><p><strong>Gegeben</strong> ein Ende vor dem Start,
<strong>wenn</strong> der Chef speichert, <strong>dann</strong>
erscheint eine Fehlermeldung.</p></li>
<li><p><strong>Gegeben</strong> eine geänderte Vorlage,
<strong>wenn</strong> sie gespeichert wird, <strong>dann</strong> wirkt
sie nur auf künftige Pläne.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Schichtmodelle bleiben meist gleich oder ändern sich leicht.
Nachtschichten über Mitternacht sind im MVP nicht enthalten.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-01, Schritte 4–5, 4a, 4b</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-04 Bedarf pro Schicht eingeben</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich je Tag und Schichtvorlage die benötigte
Personenzahl und optional eine Mindestzahl je Qualifikation festlegen
(z. B. 3 Personen, davon 1 Schlüsselträger).</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein offener Planungszeitraum,
<strong>wenn</strong> der Chef für „Früh, Montag“ 3 Personen, davon 1
Schlüsselträger, speichert, <strong>dann</strong> ist der Bedarf
gespeichert und wird bei der Planung berücksichtigt.</p></li>
<li><p><strong>Gegeben</strong> der Bedarf 0, <strong>wenn</strong> er
gespeichert wird, <strong>dann</strong> wird für diese Schicht niemand
eingeplant.</p></li>
<li><p><strong>Gegeben</strong> eine Mindestzahl an Qualifikationen über
der Gesamtzahl, <strong>wenn</strong> der Chef speichert,
<strong>dann</strong> erscheint eine Fehlermeldung.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Der Bedarf ist die Eingabe der Planung, in allen drei Betrieben ist
der Schlüsselträger Pflicht.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-02, Schritte 3, 5, 3a, 3b</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-05 Planungszeitraum anlegen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich einen Planungszeitraum (Kalendermonat) mit
Abgabefrist für Verfügbarkeiten anlegen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> kein offener Zeitraum,
<strong>wenn</strong> der Chef Monat und Frist speichert,
<strong>dann</strong> ist der Zeitraum „offen“ und für Mitarbeitende
sichtbar.</p></li>
<li><p><strong>Gegeben</strong> eine Frist nach dem Beginn des
Zeitraums, <strong>wenn</strong> der Chef speichert,
<strong>dann</strong> erscheint eine Fehlermeldung.</p></li>
<li><p><strong>Gegeben</strong> die Frist ist abgelaufen,
<strong>wenn</strong> ein Mitarbeitender eintragen will,
<strong>dann</strong> ist die Eingabe gesperrt, und der Chef kann den
Plan erzeugen.</p></li>
<li><p><strong>Gegeben</strong> alle aktiven Mitarbeitenden haben vor
Ablauf der Frist abgegeben, <strong>wenn</strong> der Chef den Plan
erzeugen will, <strong>dann</strong> ist die Erzeugung bereits vor der
Frist möglich.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Die Frist strukturiert den Ablauf (Bedarf, Verfügbarkeiten,
Plan).</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef, Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-03/04/05/07 (alle: Frist 2–4 Wochen vorher), Team; AK 4: FB-08
(Frist), FB-10 (erst wenn alle abgegeben haben)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-02, Schritte 1–2, 1a; UC-03 4a; UC-04 Vorbedingung</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1; Abgabefrist in Sprint 1, PR #29,
ABW-01).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-06 Verfügbarkeit mit Priorität
eintragen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Mitarbeitender möchte ich für einen Slot meine Verfügbarkeit mit
Priorität 1 bis 3 eintragen, damit meine Wünsche bei der Planung
berücksichtigt werden.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein offener Zeitraum,
<strong>wenn</strong> ich einen Slot mit Priorität 2 speichere,
<strong>dann</strong> erscheint er in meiner Übersicht und ist für den
Chef sichtbar, für andere Mitarbeitende nicht.</p></li>
<li><p><strong>Gegeben</strong> ein Slot ohne Priorität,
<strong>wenn</strong> ich speichere, <strong>dann</strong> wird das
abgelehnt (die Priorität gehört immer zum Slot).</p></li>
<li><p><strong>Gegeben</strong> ein Slot ohne Eintrag,
<strong>wenn</strong> der Plan erzeugt wird, <strong>dann</strong> gelte
ich dafür als nicht verfügbar.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Kernfunktion der Planung.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende, Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06 (Priorität „sehr sinnvoll“), FB-03/04/05/07 (wichtig
oder okay, keiner „zu kompliziert“)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-03, Schritte 2–3, 2a, Nachbedingung</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-07 Eigene Verfügbarkeiten
ändern</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Mitarbeitender möchte ich meine Verfügbarkeiten bis zur Frist
ansehen, ändern und löschen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein offener Zeitraum vor der Frist,
<strong>wenn</strong> ich einen Slot ändere oder lösche,
<strong>dann</strong> gilt die Änderung für die Planung.</p></li>
<li><p><strong>Gegeben</strong> die Frist ist abgelaufen,
<strong>wenn</strong> ich ändern will, <strong>dann</strong> ist das
nicht mehr möglich.</p></li>
<li><p><strong>Gegeben</strong> ich öffne die Übersicht,
<strong>dann</strong> sehe ich nur meine eigenen Slots.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Wünsche ändern sich bis zur Frist.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>Team</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-03, Schritte 1, 4, 4a</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1; Sperre nach Fristablauf in
Sprint 1, PR #29).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-08 Plan automatisch erzeugen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich per Knopfdruck einen Plan erzeugen, der Bedarf,
Verfügbarkeiten und Prioritäten berücksichtigt.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein geschlossener Zeitraum mit Bedarf
und Verfügbarkeiten, <strong>wenn</strong> ich den Plan erzeuge,
<strong>dann</strong> wird jeder Slot nur mit Personen besetzt, die
dafür verfügbar sind und die geforderte Qualifikation haben.</p></li>
<li><p><strong>Gegeben</strong> mehr verfügbare Personen als Bedarf,
<strong>wenn</strong> der Plan erzeugt wird, <strong>dann</strong> haben
Personen mit Priorität 1 Vorrang vor 2 und 3.</p></li>
<li><p><strong>Gegeben</strong> ein Mitarbeitender,
<strong>wenn</strong> der Plan erzeugt wird, <strong>dann</strong> ist
er nie in zwei sich überschneidenden Schichten am selben Tag
eingeplant.</p></li>
<li><p><strong>Gegeben</strong> identische Eingaben,
<strong>wenn</strong> der Plan zweimal erzeugt wird,
<strong>dann</strong> sind beide Pläne gleich
(deterministisch).</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Kernnutzen von ShiftPlanner, heute dauert das „Puzzeln“ bis zu 10
Stunden.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>Team, FB-01/02/06</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-04, Schritte 2–3, Nachbedingung</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1; Prüfung gegen RB-01 in Sprint 1,
PR #31).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-09 Unbesetzte Schichten
markieren</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich Schichten, die nicht besetzt werden können, im
Plan sehen, damit ich sie selbst klären kann.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein Slot ohne ausreichend qualifizierte
verfügbare Personen, <strong>wenn</strong> der Plan erzeugt wird,
<strong>dann</strong> erscheint er mit der Zahl fehlender Personen und
der fehlenden Qualifikation als „unbesetzt“.</p></li>
<li><p><strong>Gegeben</strong> mindestens ein unbesetzter Slot,
<strong>wenn</strong> der Plan erzeugt wird, <strong>dann</strong> wird
der Plan trotzdem erzeugt und die Gesamtzahl unbesetzter Slots
angezeigt.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Heute werden Mitarbeitende „abtelefoniert“. Das System soll die
Lücke sichtbar machen.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-04 3a; UC-05, Schritte 3–4</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1); Bedienverbesserung K7 und
Korrektur DEF-06 aus dem Nutzertest P6 (PR #104).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-10 Plan ansehen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich den fertigen Plan übersichtlich ansehen, um ihn
zu prüfen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein erzeugter Plan,
<strong>wenn</strong> der Chef ihn öffnet, <strong>dann</strong> sieht
er die Schichten je Tag und Woche mit den zugewiesenen
Personen.</p></li>
<li><p><strong>Gegeben</strong> ein unbesetzter Slot,
<strong>wenn</strong> der Plan angezeigt wird, <strong>dann</strong> ist
er farblich hervorgehoben.</p></li>
<li><p><strong>Gegeben</strong> die Planansicht, <strong>wenn</strong>
eine mitarbeitende Person sie aufruft, <strong>dann</strong> wird der
Zugriff verweigert; Mitarbeitende sehen nur den veröffentlichten Stand
(REQ-15). Änderungen am Plan erfolgen über REQ-11 (UC-06).</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>MVP-Zuschnitt nach P1-Feedback; seit Sprint 1 erfolgen Änderungen
über REQ-11.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06 (alle: „Ansicht reicht“), P1-Feedback</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-05, Schritte 1–3, 1b; Änderungen über UC-06</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, PR #1); AK 3 zur Abschlussversion an
REQ-11 angepasst.</td>
</tr>
</tbody>
</table>

# **8 Qualitätsanforderungen des MVP (QR-01 bis QR-07)**

Jede Qualitätsanforderung hat einen Messwert und eine Prüfmethode und
kann als Testfall übernommen werden; die Merkmale orientieren sich am
Produktqualitätsmodell der ISO/IEC 25010 (ISO/IEC 2023). Die Werte bei
QR-01, QR-05 und QR-06 sind Zielwerte des Teams; sie wurden gemessen,
die Ergebnisse zeigt Abschnitt 11.

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>QR-01 Planungsdauer</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Das System muss einen Plan für 30 Mitarbeitende, 3 Schichtvorlagen
und 30 Tage in höchstens 10 Sekunden erzeugen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> Testdaten mit 30 Mitarbeitenden, 3
Vorlagen und 30 Tagen, <strong>wenn</strong> der Plan erzeugt wird,
<strong>dann</strong> dauert das im Mittel von 5 Läufen höchstens 10
Sekunden.</p></li>
<li><p><strong>Gegeben</strong> die Messung erfolgt auf dem Testsystem,
<strong>dann</strong> wird das Ergebnis im Testprotokoll
festgehalten.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Der Chef soll nicht auf den Plan warten, heute dauert die Planung
Stunden.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>Team (Zielwert, durch Lasttest belegt)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-04</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Erfüllt: TC-K-38, TC-A-QR01-1 in der CI (Abschnitt 11.1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>QR-02 Mobile Nutzung</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Das System muss die Verfügbarkeitseingabe auf dem Smartphone
vollständig ohne Zoom und ohne horizontales Scrollen ermöglichen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> eine Bildschirmbreite von 360 px,
<strong>wenn</strong> ich die Eingabeseite öffne, <strong>dann</strong>
gibt es kein horizontales Scrollen, und alle Bedienelemente sind
erreichbar.</p></li>
<li><p><strong>Gegeben</strong> ein Smartphone, <strong>wenn</strong>
ich zehn Slots mit Priorität eintrage, <strong>dann</strong> gelingt das
ohne Wechsel auf einen Laptop.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Alle vier Mitarbeitenden würden das Smartphone nutzen, einer
ausschließlich.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-03/04/05/07</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-03</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Erfüllt: TC-UI-02, TC-UI-06, TC-UI-07; Aufgabe M1 im Nutzertest
mobil gelöst (Abschnitt 11.1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>QR-03 Zugriffsschutz und
Datenschutz</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Das System muss Verfügbarkeiten ausschließlich für den eintragenden
Mitarbeitenden und den zuständigen Chef zugänglich machen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> zwei Mitarbeitende A und B,
<strong>wenn</strong> A die Verfügbarkeiten von B abrufen will (auch per
direkter URL), <strong>dann</strong> wird der Zugriff verweigert (HTTP
403).</p></li>
<li><p><strong>Gegeben</strong> ein Chef, <strong>wenn</strong> er
Verfügbarkeiten seiner eigenen Mitarbeitenden abruft,
<strong>dann</strong> sind sie sichtbar, die eines anderen Betriebs
nicht.</p></li>
<li><p><strong>Gegeben</strong> die Datenbank, <strong>dann</strong>
sind Passwörter nur als Hash gespeichert, nie im Klartext.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Verfügbarkeiten sind personenbezogene Daten (DSGVO), Mitarbeitende
äußern Datenschutzbedenken.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende, Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-03/04/07, FB-04/05 (Datenschutz-Sorge)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-03 3a, UC-05 1b; RB-02</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Erfüllt: Zugriffstests TC-K-03 ff., fremder Betrieb TC-K-88, TC-K-89
(Abschnitt 11.1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>QR-04 Keine Pflichtgründe für
Sperrzeiten</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Das System darf von Mitarbeitenden keine Begründung für
Verfügbarkeiten oder Sperrzeiten verlangen oder speichern.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> das Verfügbarkeitsformular,
<strong>dann</strong> enthält es nur Slot und Priorität, kein
Freitextfeld für Gründe.</p></li>
<li><p><strong>Gegeben</strong> die Datenbank, <strong>dann</strong>
gibt es kein Feld für Begründungen.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Mitarbeitende möchten private Gründe nicht angeben, und das System
braucht sie nicht (Datensparsamkeit).</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-07, FB-04 (Hinweis auf private Termine)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-03; RB-02</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Erfüllt: TC-A-QR04-1, TC-A-QR04-2; Inspektion des Datenmodells
(Abschnitt 11.1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>QR-05 Eingabeaufwand der
Mitarbeitenden</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Das System muss es ermöglichen, einen Monat mit 10 Slots in
höchstens 5 Minuten einzutragen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> drei Testpersonen ohne Vorerfahrung,
<strong>wenn</strong> sie 10 vorgegebene Slots mit Priorität eintragen,
<strong>dann</strong> liegt die mediane Zeit bei höchstens 5 Minuten
(Stoppuhr im Nutzertest).</p></li>
<li><p><strong>Gegeben</strong> ein Mitarbeitender mit sehr vielen
Sperrzeiten, <strong>wenn</strong> er einen Zeitraum einträgt,
<strong>dann</strong> bleibt der Ablauf je Slot gleich (kein
zusätzlicher Aufwand).</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Das Eintragen darf nicht aufwendiger sein als heute (Zettel oder
Messenger). Eine Rückmeldung nennt den Aufwand „hoch“.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-03, FB-07 (Zielwert, in den Nutzertests gemessen)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-03</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Nicht erfüllt: P5 2 von 3, P6 1 von 3 (Abschnitt 11.1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>QR-06 Planungsaufwand des Chefs</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Das System muss es ermöglichen, einen Monatsplan inklusive
Bedarfseingabe in höchstens 30 Minuten zu erstellen (heute 2–10
Stunden).</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein Chef mit Testdaten (15
Mitarbeitende, 3 Vorlagen, 1 Monat), <strong>wenn</strong> er Bedarf
eingibt und den Plan erzeugt, <strong>dann</strong> benötigt er im
Nutzertest höchstens 30 Minuten.</p></li>
<li><p><strong>Gegeben</strong> Mitarbeitende und Vorlagen sind bereits
angelegt, <strong>dann</strong> zählt die einmalige Einrichtung nicht
zur Zeit.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Das Hauptversprechen ist die Zeitersparnis.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06 (2–5 bzw. 6–10 Std. pro Planung; Zielwert, in den
Nutzertests gemessen)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-02, UC-04</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Teilweise erfüllt: P5 1 von 3, P6 2 von 3 (Abschnitt 11.1).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>QR-07 Automatisierte Prüfbarkeit
(UI-Tests)</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | MVP</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Das System muss so gebaut sein, dass die Kernabläufe automatisiert
über die Oberfläche testbar sind.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> eine feste Testdatenbank,
<strong>wenn</strong> die UI-Tests laufen, <strong>dann</strong> werden
mindestens drei Abläufe geprüft: Anmeldung, Verfügbarkeit mit Priorität
eintragen, Plan erzeugen und ansehen.</p></li>
<li><p><strong>Gegeben</strong> ein Push ins GitHub-Repository,
<strong>dann</strong> laufen die Tests automatisch (GitHub Actions), und
das Ergebnis ist im Repository sichtbar.</p></li>
<li><p><strong>Gegeben</strong> zwei Testläufe mit denselben Daten,
<strong>dann</strong> ist das Ergebnis gleich (wiederholbar).</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Im P1-Feedback wurden die UI-Tests als vernachlässigt bemängelt
(Stichwort „Harness“).</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Team, Qualitätssicherung</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>P1-Feedback</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-01 bis UC-05 (Kernabläufe als UI-Tests)</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Erfüllt: TC-UI-01 bis TC-UI-15 bei jedem Push in GitHub Actions
(Abschnitt 11.1).</td>
</tr>
</tbody>
</table>

# **9 Spätere Anforderungen (REQ-11 bis REQ-26, Kurzfassung)**

Die Anforderungen sind in Kurzfassung beschrieben. Die umgesetzten
Anforderungen REQ-11, REQ-14, REQ-15 und REQ-22 sind über ihre Use Cases
und die Akzeptanztests vollständig spezifiziert. Jede Anforderung hat
Text, ein testbares Kriterium, Begründung, Stakeholder, Quelle und ihren
Stand.

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-11 Plan manuell korrigieren</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | Sprint 1</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich Personen im erzeugten Plan hinzufügen, entfernen
oder tauschen, damit ich Besonderheiten selbst berücksichtigen
kann.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein erzeugter Plan,
<strong>wenn</strong> ich eine Person einer Schicht ändere und
speichere, <strong>dann</strong> erscheint die Änderung im Plan, und die
Markierung „unbesetzt“ wird aktualisiert.</p></li>
<li><p><strong>Gegeben</strong> eine Änderung, die gegen RB-01 verstößt
(z. B. mehr als 10 Stunden am Tag oder weniger als 11 Stunden Ruhezeit),
<strong>wenn</strong> der Chef speichert, <strong>dann</strong> wird
nicht gespeichert und der Verstoß mit Paragraf genannt.</p></li>
<li><p><strong>Gegeben</strong> eine zulässige Änderung, bei der die
Person nicht verfügbar ist oder nur Priorität 3 angegeben hat,
<strong>wenn</strong> der Chef speichert, <strong>dann</strong> wird
gespeichert und ein Hinweis angezeigt.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Alle drei Planer nennen die manuelle Korrektur als zwingend;
automatische Pläne treffen nicht jede Besonderheit.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06 (alle: „zwingend manuell korrigierbar“); AK 2 und 3:
FB-12, FB-14 (Entscheidung E-01)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-06 Schichtplan korrigieren</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (Sprint 1, PR #41; DEF-01 behoben mit PR
#42).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-12 Ruhezeit und Höchstarbeitszeit prüfen
(ArbZG) – überführt in RB-01</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>– | überführt in RB-01 (Feedback P2, 26.10.2026)</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich, dass der Plan die Ruhezeit und die
Höchstarbeitszeit einhält, damit ich keine Rechtsverstöße plane.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> eine Person mit Schichtende um 22:00,
<strong>wenn</strong> der Plan erzeugt wird, <strong>dann</strong> wird
sie nicht für eine Schicht ab 06:00 am Folgetag eingeplant
(Mindestruhezeit 11 Stunden). Ändert der Chef den Plan manuell so, dass
die Regel verletzt wird, erscheint eine Warnung.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Die Regelprüfung ist heute manuell und fehleranfällig; alle drei
Planer nennen das Arbeitszeitgesetz als zwingend für einen brauchbaren
Plan.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef, Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06 (alle: ArbZG zwingend). Die genauen Werte sind eine
Teamannahme und werden vor der Umsetzung am Gesetzestext geprüft.</td>
</tr>
<tr class="even">
<td><strong>Status</strong></td>
<td>Das Arbeitszeitgesetz ist eine Rahmenbedingung und keine
Anforderung. Der Inhalt wird als RB-01 geführt (Abschnitt 4), die ID
bleibt zur Rückverfolgbarkeit bestehen. Die Werte wurden inzwischen am
Gesetzestext geprüft.</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-13 Vertragsstunden und Minijob-Grenze
beachten</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | Sprint 2</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich, dass die Stunden je Vertragsart eingehalten
werden.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> eine Person mit hinterlegter Spanne von
Wochenstunden, <strong>wenn</strong> der Plan erzeugt wird,
<strong>dann</strong> liegen ihre geplanten Stunden innerhalb der
Spanne, sonst erscheint ein Hinweis. Die Minijob-Grenze ist
konfigurierbar, weil sie sich ändern kann.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Vertragsstunden und Minijob-Grenze gehören zu den Regeln, die Planer
heute von Hand prüfen.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef, Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-01 und UC-04</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog: geplant für Sprint 2, nicht begonnen (Abschnitt 6).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-14 Urlaub berücksichtigen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | MVP (vorgezogen, im Prototyp umgesetzt)</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich Urlaubstage eintragen, damit niemand an freien
Tagen eingeplant wird.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein eingetragener Urlaubstag einer
Person, <strong>wenn</strong> der Plan erzeugt wird,
<strong>dann</strong> wird sie an diesem Tag nicht eingeplant.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Urlaub ist eine feste Planungsvoraussetzung, die heute von Hand
beachtet wird. Die Feiertage wurden nach dem Feedback zu P2 als
Rahmenbedingung RB-03 ausgegliedert.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef, Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-02, Schritt 4; UC-04, Schritt 2</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (MVP, vorgezogen).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-15 Plan veröffentlichen, Mitarbeitende sehen
ihn</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Must | Sprint 2</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich den Plan veröffentlichen, damit Mitarbeitende
ihre Schichten auf dem Smartphone sehen.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein erzeugter Plan,
<strong>wenn</strong> der Chef ihn veröffentlicht, <strong>dann</strong>
sehen Mitarbeitende ihre eigenen Schichten (mobil nach QR-02). Liegt die
Veröffentlichung weniger als 14 Tage vor Planbeginn, erhält der Chef
einen Hinweis.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Mitarbeitende wünschen den Plan 1–2 Wochen vorher und kritisieren
späte Veröffentlichung.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende, Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-03/04/05/07 (Plan 1–2 Wochen vorher), FB-03/07 („zu späte
Veröffentlichung“)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>UC-07 Schichtplan veröffentlichen und einsehen</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (Sprint 1, PR #41; DEF-02 behoben mit PR
#66).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-16 Fairness-Historie</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | Sprint 3</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich, dass unbeliebte Schichten (z. B. Wochenende,
Spätschicht) über vergangene Pläne ausgeglichen werden.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> zwei gleich verfügbare Personen, von
denen eine in den letzten drei Plänen mehr Wochenendschichten hatte,
<strong>wenn</strong> der Plan erzeugt wird, <strong>dann</strong> wird
die andere für die Wochenendschicht bevorzugt.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Faire Rotation ist ein Kernversprechen von ShiftPlanner und wird von
allen Planern genannt.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef, Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06 (faire Rotation), FB-03/05 (Statistik zur Fairness
gewünscht)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-04</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog.</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-17 KI-Erklärung „Warum diese
Zuweisung?“</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | Sprint 3</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich in der Oberfläche eine verständliche Erklärung
sehen, warum eine Person einer Schicht zugewiesen wurde. Die Planung
bleibt deterministisch, die KI formuliert nur die Erklärung.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein erzeugter Plan,
<strong>wenn</strong> ich bei einer Zuweisung „Warum?“ wähle,
<strong>dann</strong> erscheint eine Erklärung auf Deutsch, die nur
Faktoren nennt, die der Planer tatsächlich verwendet hat (z. B.
Priorität, Qualifikation).</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Das P1-Feedback verlangt KI als Hilfswerkzeug in der Oberfläche;
Transparenz der Zuweisung stärkt Akzeptanz bei Mitarbeitenden.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef, Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>P1-Feedback (KI in der Oberfläche, Idee 1), FB-04 (KI-Erklärung),
FB-01/02/06 („eher wichtig“), FB-03/04/05/07 (Transparenz)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-04 und UC-05</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog.</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-18 Genehmigung durch Vorgesetzte oder
Zentrale</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Could | Sprint 4</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich den Plan vor der Veröffentlichung genehmigen
lassen können.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> aktivierte Genehmigung,
<strong>wenn</strong> der Chef den Plan einreicht, <strong>dann</strong>
ist die Veröffentlichung erst nach der Freigabe durch den Genehmiger
möglich.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>In den befragten Betrieben müssen Geschäftsführung, Betriebsrat oder
Zentrale zustimmen.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef, Geschäftsführung/Zentrale</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06, Team</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-07</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog.</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-19 Schichttausch</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Could | später</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Mitarbeitender möchte ich eine Schicht mit einer Kollegin oder
einem Kollegen tauschen, damit ich kurzfristig reagieren kann.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein veröffentlichter Plan,
<strong>wenn</strong> A einen Tausch mit B vorschlägt und B zustimmt,
<strong>dann</strong> wird der Tausch erst nach Bestätigung durch den
Chef wirksam, und die Regeln aus RB-01 werden geprüft.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Der fehlende Schichttausch wird von Planern und Mitarbeitenden als
Lücke genannt.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende, Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06 (fehlt), FB-03/07 („fehlender direkter
Schichttausch“)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>– (eigener Use Case, sobald umgesetzt)</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog.</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-20 Krankmeldung und kurzfristige
Änderung</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Could | später</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Mitarbeitender möchte ich mich für eine Schicht abwesend melden,
damit der Chef schnell Ersatz suchen kann.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein veröffentlichter Plan,
<strong>wenn</strong> ich mich für eine Schicht abwesend melde,
<strong>dann</strong> wird sie als „unbesetzt“ markiert, und der Chef
sieht die Meldung. Es wird kein Grund und keine Diagnose gespeichert
(QR-04).</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Krankmeldungen und kurzfristige Änderungen gehören zum Planeralltag,
fehlen aber im MVP.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende, Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-01/02/06 (Krankmeldungen, kurzfristige Änderungen)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>– (eigener Use Case, sobald umgesetzt)</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog.</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-21 Vorschläge für unbesetzte
Schichten</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Could | später</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich für unbesetzte Schichten Vorschläge bekommen,
damit ich nicht alle abtelefonieren muss.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> eine unbesetzte Schicht,
<strong>wenn</strong> ich Vorschläge anfordere, <strong>dann</strong>
zeigt das System mindestens eine begründete Alternative oder meldet,
dass es keine gibt, und übernimmt nie etwas automatisch.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Heute werden Mitarbeitende abtelefoniert; ein KI-Vorschlag war Idee
2 aus dem P1-Feedback.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>P1-Feedback (KI, Idee 2), FB-01/02/06</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-04 und UC-06</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog.</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-22 Öffnungstage je Planungsmonat
festlegen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | Sprint 1 (umgesetzt, PR #32)</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Chef möchte ich je Planungsmonat festlegen, an welchen
Wochentagen und einzelnen Tagen geöffnet ist (z. B. ein verkaufsoffener
Sonntag), damit nur für diese Tage Bedarf und Verfügbarkeiten erfasst
werden.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein Planungsmonat mit Sonntag
standardmäßig geschlossen, <strong>wenn</strong> der Chef einen
einzelnen Sonntag öffnet, <strong>dann</strong> erscheinen für diesen
Tag Slots in Bedarf, Verfügbarkeit und Plan.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Beide befragten Planer haben gelegentlich sonntags geöffnet; der
feste Ausschluss des Sonntags im Prototyp passt nicht. Die Zulässigkeit
regelt RB-01 (§§ 9, 10 ArbZG).</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Chef</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-08, FB-10 (A6: „gelegentlich“)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-02</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Umgesetzt und getestet (Sprint 1, PR #32).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-23 Wochenmuster für Verfügbarkeiten
übernehmen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | Sprint 2</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Mitarbeitender möchte ich meine Verfügbarkeit einer Woche auf
die übrigen Wochen des Monats übertragen und danach einzeln anpassen,
damit die Eingabe für einen Monat schnell geht.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> eine ausgefüllte Woche,
<strong>wenn</strong> ich „auf weitere Wochen übertragen“ wähle,
<strong>dann</strong> erhalten alle gleichen Wochentage des Monats
dieselben Prioritäten; bereits abgegebene Angaben werden erst nach
Bestätigung überschrieben.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Beide befragten Mitarbeitenden schätzen für einen ganzen Monat über
10 Minuten; das gefährdet QR-05.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-09, FB-11 (B2: „über 10 Minuten“)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-03</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog: geplant für Sprint 2, nicht begonnen (Abschnitt 6).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-24 Erinnerung vor Ablauf der
Abgabefrist</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Should | Sprint 3</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Mitarbeitender möchte ich vor Ablauf der Abgabefrist per E-Mail
oder Push-Nachricht erinnert werden, damit ich meine Verfügbarkeiten
nicht vergesse.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein offener Zeitraum ohne Abgabe,
<strong>wenn</strong> die Frist in 3 Tagen abläuft,
<strong>dann</strong> erhält die Person eine Erinnerung über den
gewählten Kanal; nach erfolgter Abgabe wird keine Erinnerung
verschickt.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Beide Mitarbeitenden halten die Sperre nach Fristablauf für fair,
eine Person nur mit vorheriger Erinnerung; gewünscht werden E-Mail und
Push.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-13, FB-15 (Feedbackrunde 3, 09.11.2026)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-03</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog: geplant für Sprint 3, nicht begonnen (Abschnitt 6).</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-25 Benachrichtigung bei
Planänderungen</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Could | später</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Mitarbeitender möchte ich informiert werden, wenn der Chef meine
Schichten im veröffentlichten Plan ändert, sofort oder gesammelt nach
meiner Einstellung.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein veröffentlichter Plan (REQ-15),
<strong>wenn</strong> der Chef eine Schicht der Person ändert (REQ-11),
<strong>dann</strong> erhält sie eine Benachrichtigung, bei der
Einstellung „gesammelt“ einmal täglich.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Beide Mitarbeitenden wollen über Änderungen informiert werden, eine
sofort, eine gesammelt. Setzt REQ-15 voraus.</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-13, FB-15 (Feedbackrunde 3, 09.11.2026)</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-07</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog.</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 81%" />
</colgroup>
<tbody>
<tr class="odd">
<td colspan="2"><strong>REQ-26 Kalenderexport</strong></td>
</tr>
<tr class="even">
<td><strong>Wichtigkeit | Umsetzung</strong></td>
<td>Could | später</td>
</tr>
<tr class="odd">
<td><strong>Text</strong></td>
<td>Als Mitarbeiter möchte ich meine veröffentlichten Schichten in
meinen Smartphone-Kalender übernehmen, damit ich sie nicht abtippen
muss.</td>
</tr>
<tr class="even">
<td><strong>Akzeptanz-kriterien</strong></td>
<td><ul>
<li><p><strong>Gegeben</strong> ein veröffentlichter Plan (REQ-15),
<strong>wenn</strong> ich „In Kalender exportieren“ wähle,
<strong>dann</strong> erhalte ich eine Kalenderdatei (iCalendar, .ics)
mit genau meinen Schichten (Datum, Beginn, Ende, Schichtname).</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><strong>Begründung</strong></td>
<td>Zweimal unabhängig genannt (Nutzertest P5 und P6); erleichtert die
Nutzung des Plans im Alltag (Z2).</td>
</tr>
<tr class="even">
<td><strong>Stakeholder</strong></td>
<td>Mitarbeitende</td>
</tr>
<tr class="odd">
<td><strong>Quelle</strong></td>
<td>FB-21 (K5), FB-25 (K11); Entscheidung E-04, bestätigt in E-05</td>
</tr>
<tr class="even">
<td><strong>Use Case</strong></td>
<td>Erweiterung von UC-07</td>
</tr>
<tr class="odd">
<td><strong>Stand (16.12.)</strong></td>
<td>Backlog (#53).</td>
</tr>
</tbody>
</table>

# **10 Rückverfolgbarkeit: Feedback und Konsequenzen**

Die folgende Tabelle zeigt, welche Rückmeldung zu welcher Änderung
geführt hat (Feedback, abgeleitete Anforderung).

| **Quelle**                                 | **Rückmeldung**                                                                                  | **Konsequenz**                                                                                                                                  |
|--------------------------------------------|--------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| Planer (FB-01/02/06)                       | Arbeitszeitgesetz zwingend für einen brauchbaren Plan                                            | REQ-12 als Must in Sprint 1; nach dem Feedback zu P2 überführt in RB-01                                                                         |
| Planer (FB-01/02/06)                       | Plan muss manuell korrigierbar sein                                                              | REQ-11 als Must in Sprint 1                                                                                                                     |
| Mitarbeitende (FB-03/04/05/07)             | Smartphone-Nutzung (alle vier)                                                                   | QR-02 mobile Eingabe, Must                                                                                                                      |
| Mitarbeitende (FB-03/04/05/07)             | Datenschutz, private Gründe nicht angeben                                                        | QR-03 Zugriffsschutz, QR-04 ohne Pflichtgründe                                                                                                  |
| Mitarbeitende (FB-03/04/05/07)             | Plan 1 bis 2 Wochen vorher                                                                       | REQ-15 mit Hinweis bei später Freigabe                                                                                                          |
| Alle (FB-01 bis FB-07)                     | Tausch und Krankmeldung fehlen                                                                   | REQ-19 und REQ-20 (später)                                                                                                                      |
| Planer (FB-01/02/06)                       | Zustimmung von Geschäftsführung oder Zentrale nötig                                              | REQ-18 Genehmigung (Could, Sprint 4)                                                                                                            |
| P1-Feedback (07.10.)                       | KI in der Oberfläche                                                                             | REQ-17 KI-Erklärung (Sprint 3), REQ-21 Vorschläge (später)                                                                                      |
| P1-Feedback (07.10.)                       | MVP als Minimum lauffähiger Software neu schneiden                                               | MVP = REQ-01 bis REQ-10 und QR-01 bis QR-07                                                                                                     |
| P1-Feedback (07.10.)                       | UI-Tests vernachlässigt (Stichwort „Harness“)                                                    | QR-07 automatisierte UI-Tests, Must                                                                                                             |
| Prof. Petersen (P2, 14.10.)                | Das ArbZG ist eine Rahmenbedingung, keine Anforderung                                            | Abschnitt 4 mit RB-01 bis RB-04; REQ-12 → RB-01, Feiertage aus REQ-14 → RB-03                                                                   |
| Prof. Petersen (P2, 14.10.)                | Gegeben-Wenn-Dann in ein Use-Case-Template überführen und mit den User Stories verbinden         | Abschnitt 5: UC-01 bis UC-05 (seit Sprint 1 UC-01 bis UC-07) mit Verweisen auf die Akzeptanzkriterien; Feld „Use Case“ in jeder Anforderung                                     |
| Prof. Petersen (P2, 14.10.)                | Getrennte Boards für Features und für Management                                                 | Produkt-Board und Management-Board in GitHub Projects (siehe Management-Dokumentation)                                                          |
| Abgleich mit dem Prototyp (26.10.)         | Prototyp weicht bei Abgabefrist und Mitarbeiteranlage ab                                         | Abweichungen ABW-01 bis ABW-03 (Abschnitt 12); Anforderungen bleiben Soll                                                                       |
| Planer (FB-08, FB-10)                      | Sonntags gelegentlich geöffnet                                                                   | REQ-22 neu (Sprint 1)                                                                                                                           |
| Planer (FB-08, FB-10)                      | Planerzeugung nach Frist bzw. erst wenn alle abgegeben haben (1 : 1)                             | ABW-01 entschieden: Frist bleibt Soll, REQ-05 AK 4 (frühere Erzeugung bei vollständiger Abgabe)                                                 |
| Planer (FB-08, FB-10)                      | Nächste Funktionen: ArbZG-Prüfung (5 Punkte), Veröffentlichung und manuelle Korrektur (je 3)     | Sprint 1 bestätigt (RB-01, REQ-11); REQ-15 erste Anforderung in Sprint 2                                                                        |
| Mitarbeitende (FB-09, FB-11)               | Monatseingabe dauert über 10 Minuten                                                             | REQ-23 neu (nach Priorisierung Sprint 2); QR-05 im Nutzertest messen                                                                            |
| Mitarbeitende (FB-09, FB-11)               | Keine Gründe, nur Chef sieht Angaben: „sehr wichtig“                                             | QR-03, QR-04, RB-02 bestätigt                                                                                                                   |
| Planer (FB-08, FB-10)                      | Planansicht, unbesetzte Schichten und Bedarf verständlich bzw. „sehr hilfreich“                  | REQ-04, REQ-09, REQ-10 am Prototyp validiert                                                                                                    |
| Planer (FB-12, FB-14)                      | Abgabefrist, Mitarbeiteranlage, ArbZG-Prüfung, Feiertage und Sonntage: jeweils 2 von 2 bestätigt | ABW-01, ABW-02, RB-01, RB-03 und REQ-22 am Sprint-1-Inkrement validiert                                                                         |
| Planer (FB-12, FB-14)                      | Frist 7 bzw. 14 Tage vor Monatsbeginn                                                            | keine Änderung: Frist bleibt frei wählbar (REQ-05)                                                                                              |
| Planer (FB-12 vs. FB-14)                   | Manuelle Korrektur mit Regelverstoß: blockieren bzw. nur warnen (1 : 1)                          | Entscheidung E-01: Verstöße gegen RB-01 werden blockiert, weiche Hinweise nur gewarnt; REQ-11 AK 2 und 3 neu                                    |
| Mitarbeiter (FB-13)                        | Bei Ruhezeit selbst entscheiden                                                                  | Entscheidung E-02: nicht umgesetzt, § 5 ArbZG ist zwingend (RB-01)                                                                              |
| Mitarbeitende (FB-13, FB-15)               | Sperre nach Frist fair, mit Erinnerung per E-Mail bzw. Push                                      | REQ-24 neu (Should, Sprint 3)                                                                                                                   |
| Mitarbeitende (FB-13, FB-15)               | Über Änderungen des Chefs informiert werden, sofort bzw. gesammelt                               | REQ-25 neu (Could, später)                                                                                                                      |
| Prof. Petersen (P4, 11.11.)                | Feedback durch Aufgaben auf unserer Website einholen                                             | Runde 4 und 5 als aufgabenbasierte Nutzertests auf der Online-Demo mit eigenen Testkonten (Abschnitt 11)                                        |
| Planer (FB-16, FB-18, FB-20)               | Orientierung beim ersten Durchgang schwierig, Bedarf (P1) am schwersten; QR-06 1 von 3           | K1–K3 (#50–#52): Wochenauswahl, „Nächste Schritte“ auf der Startseite, Hinweis im Bedarfsformular; umgesetzt mit PR \#76, \#81/#82, \#84 (E-04) |
| Planer (FB-16)                             | Veröffentlichen braucht mehrere Schritte (1 von 6)                                               | E-04: keine Änderung; die Vorschau mit Bestätigung verhindert eine versehentliche Veröffentlichung (REQ-15)                                     |
| Mitarbeiter (FB-21)                        | Schichten in den Kalender übernehmen                                                             | REQ-26 Kalenderexport neu (Could, \#53, E-04)                                                                                                   |
| Mitarbeitende (FB-17, FB-19, FB-21)        | Aufgabe M2 aus der Erinnerung beantwortet, nicht auswertbar                                      | Wiederholung am 03.12. in der App: TC-M-02 bestanden (3 von 3), keine Änderung nötig                                                            |
| Planer und Mitarbeitende (FB-22 bis FB-27) | QR-06 2 von 3, SEQ-Median 6, UMUX-LITE Ø 6,7 bzw. 6,2; QR-05 1 von 3                             | Wirkung von K1–K3 belegt; QR-05 bleibt nicht erfüllt (Abschnitt 11)                                                                             |
| Planer und Mitarbeiter (FB-26, FB-27)      | Monatsauswahl in Safari nur als Textfeld                                                         | DEF-05 behoben mit PR \#101 (#88, E-05)                                                                                                         |
| Planer (FB-22, FB-24, FB-26)               | Kachel zeigt „1 Positionen“                                                                      | DEF-06 behoben mit PR \#104 (#89, E-05)                                                                                                         |
| Planer (FB-24)                             | Unbesetzte Schicht erst nach Wochenwechsel oder Scrollen sichtbar                                | K7: Kachel „Unbesetzt“ führt direkt zur Liste, umgesetzt mit PR \#104 (#90, E-05)                                                               |
| Planer (FB-26)                             | Mix für jeden Tag einzeln umständlich; Zulässigkeit bei der Korrektur ausprobieren               | K8 (#91) und K9 (#92) in den Backlog (E-05)                                                                                                     |
| Planer (FB-24)                             | Individuelle Schichtzeiten je Tag                                                                | K10 (#93) in den Backlog; Vorlagen mit beliebigen Zeiten sind bereits möglich (REQ-03)                                                          |
| Mitarbeiter (FB-25)                        | Kalenderexport (zweite Nennung)                                                                  | REQ-26 bestätigt (E-05)                                                                                                                         |

# **11 Validierung der Anforderungen**

Die Anforderungen wurden in drei Stufen validiert: (1) Rückmeldung auf
Screenshots des Prototyps und des Sprint-1-Inkrements (FB-08 bis FB-15),
(2) automatisierte Prüfung jedes Akzeptanzkriteriums als Akzeptanztest
in der CI und (3) zwei aufgabenbasierte Nutzertests auf der Online-Demo
mit realen Planungspersonen und Mitarbeitenden aus drei Betrieben (Runde
4: FB-16 bis FB-21, Runde 5: FB-22 bis FB-27). Gemessen wurden
Bearbeitungszeit, Lösungserfolg, Schwierigkeit mit der Single Ease
Question (SEQ, 1–7; Sauro und Dumas 2009) und das Gesamturteil mit
UMUX-LITE (1–7; Lewis, Utesch und Maher 2013). Die Einzelwerte stehen in
docs/testing/nutzertests/ergebnisse_p5.md und ergebnisse_p6.md.

## **11.1 Qualitätsanforderungen: Zielwert und Messung**

| **QR**                    | **Zielwert**                           | **Nachweis**                                            | **Ergebnis**                                                   | **Stand**                          |
|---------------------------|----------------------------------------|---------------------------------------------------------|----------------------------------------------------------------|------------------------------------|
| QR-01 Planungsdauer       | ≤ 10 s bei 30 MA, 3 Vorlagen, 30 Tagen | TC-K-38, TC-A-QR01-1 (CI)                               | 270 Positionen in unter 10 s                                   | erfüllt                            |
| QR-02 Mobile Nutzung      | bedienbar ab 360 px                    | TC-UI-02, TC-UI-06, TC-UI-07; Aufgabe M1 auf dem iPhone | Tests grün; M1 mobil gelöst                                    | erfüllt                            |
| QR-03 Zugriffsschutz      | fremde Daten → HTTP 403 bzw. 404       | TC-K-03 ff., TC-K-88, TC-K-89 (fremder Betrieb)         | alle Tests grün                                                | erfüllt                            |
| QR-04 Keine Pflichtgründe | Sperrzeit ohne Grund speicherbar       | TC-A-QR04-1, TC-A-QR04-2; Inspektion Datenmodell        | Tests grün                                                     | erfüllt                            |
| QR-05 Eingabeaufwand      | 10 Slots in ≤ 5 min                    | Nutzertest, Aufgabe M1                                  | P5: 10 / 5 / 5 min (2 von 3); P6: 10 / 5 / 10 min (1 von 3)    | **nicht erfüllt**                  |
| QR-06 Planungsaufwand     | Monatsplanung in ≤ 30 min              | Nutzertest, Aufgaben P1–P3                              | P5: 40 / 65 / 25 min (1 von 3); P6: 19 / 30 / 35 min (2 von 3) | **teilweise**, deutlich verbessert |
| QR-07 UI-Tests in CI      | Browser-Tests bei jedem Push           | TC-UI-01 bis TC-UI-15, GitHub Actions                   | laufen bei jedem Push                                          | erfüllt                            |

## **11.2 Funktionale Validierung in den Nutzertests**

In beiden Runden wurden alle zwölf Aufgaben (P1–P3, M1) ohne Hilfe
gelöst; das Auffinden des eigenen Plans (M2, REQ-15) wurde am 03.12.2026
in der App bestätigt (TC-M-02, 3 von 3). Die Schwierigkeit sank von
SEQ-Median 5 auf 6, das Gesamturteil stieg (UMUX-LITE „erfüllt meine
Anforderungen“ Ø 5,3 → 6,7; „einfach zu benutzen“ Ø 5,5 → 6,2). Im
Praxistest mit eigenem Bedarf (K6) würde eine Planungsperson den
Wochenplan unverändert veröffentlichen, zwei mit kleinen Änderungen.

## **11.3 Bewertung der Ziele**

- **Z1 erreicht:** Monatsplanung in 19–35 Minuten statt bisher 2–10
  Stunden (Einschränkung: vorbereitete Testdaten, kleiner Betrieb).

- **Z2 teilweise:** Die Eingabe ist mobil möglich und wird als leicht
  bewertet (SEQ 6–7), die Zielzeit von QR-05 wird jedoch verfehlt; die
  belegte Ursache DEF-05 wurde vor P7 behoben (PR \#101), REQ-23
  (Wochenmuster) würde den Aufwand weiter senken.

- **Z3 teilweise:** Prioritäten werden deterministisch berücksichtigt
  (REQ-08); Fairness-Historie (REQ-16) und KI-Erklärung (REQ-17) bleiben
  im Backlog.

- **Z4 weitgehend:** Arbeitszeitgesetz (RB-01), Feiertage (RB-03) und
  Urlaub (REQ-14) sind umgesetzt, Vertragsstunden (REQ-13) nicht.

- **Z5 erreicht:** QR-03 und RB-02 sind durch automatisierte Tests
  belegt.

## **11.4 Grenzen der Validierung**

Die Stichprobe ist klein (sechs Testpersonen je Runde), die Zeiten
wurden von den Testpersonen selbst notiert und enthielten teils Pausen;
Abweichungen zwischen Angabe und Screenshot sind in ergebnisse_p6.md
offen dokumentiert. QR-05 und QR-06 schließen Anmeldung und Monatswahl
ein, und die kostenlose Online-Demo startet nach Ruhezeit verzögert. Wir
werten die Ziele trotzdem ohne Korrektur. Eine erneute Messung von QR-05
nach der Behebung von DEF-05 steht aus.

# **12 Abweichungen zwischen Anforderungen und Umsetzung**

Der erste Prototyp (Stand 25.10.2026) wurde gegen REQ-01 bis REQ-10 und
QR-01 bis QR-07 abgeglichen. Die Anforderungen bleiben das Soll;
Abweichungen werden als Tickets im Produkt-Board geführt. ABW-01 und
ABW-02 wurden in Sprint 1 geschlossen, ABW-03 in Sprint 2; zum Abschluss
(16.12.2026) ist keine Abweichung offen.

| **ID** | **Betroffen**                    | **Soll**                                                                      | **Ist im Prototyp**                                                               | **Entscheidung**                                                                                                                                                                        |
|--------|----------------------------------|-------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ABW-01 | REQ-05, REQ-07 AK 2, REQ-08 AK 1 | Abgabefrist; nach Ablauf ist die Eingabe gesperrt und der Plan erzeugbar      | keine Frist; Planerzeugung erst, wenn alle aktiven Mitarbeitenden abgegeben haben | Entschieden nach FB-08/FB-10: Frist bleibt Soll; zusätzlich frühere Erzeugung, wenn alle abgegeben haben (REQ-05 AK 4). Geschlossen in Sprint 1 (PR \#29), bestätigt durch FB-12/FB-14. |
| ABW-02 | REQ-02                           | Chef legt Mitarbeitende mit Vertragsart, Wochenstunden und Qualifikationen an | Anlage nur über die Administration; Vertragsart und Wochenstunden fehlen          | Geschlossen in Sprint 1 (PR \#30), bestätigt durch FB-12/FB-14; Voraussetzung für REQ-13 erfüllt.                                                                                       |
| ABW-03 | QR-03 AK 2                       | Verfügbarkeiten eines anderen Betriebs nicht sichtbar                         | ein Betrieb je Installation; derzeit nicht prüfbar                                | Geschlossen mit PR \#46 (18.11.2026): drei getrennte Testunternehmen mit eigenen Planungskonten; Daten anderer Betriebe werden abgewiesen (TC-K-88, TC-K-89).                           |

# **13 Annahmen, Risiken und Änderungsverwaltung**

- Die Werte des Arbeitszeitgesetzes wurden am Gesetzestext geprüft
  (RB-01). Eine Reform (Referentenentwurf Juni 2026) wird diskutiert;
  die Grenzwerte sind deshalb als Konstanten im Regelmodul rules.py
  umgesetzt.

- Die Stichprobe ist klein: zehn Personen aus fünf Betrieben,
  überwiegend Einzelhandel und seit Runde 4 ein Dienstleistungsbetrieb;
  die Ergebnisse sind nicht verallgemeinerbar. Widersprüche (1 : 1)
  entscheidet der Product Owner mit Begründung.

- Das MVP (REQ-01 bis REQ-10, QR-01 bis QR-07) wurde vollständig
  umgesetzt, es musste nichts verschoben werden. Stattdessen wurden nach
  P4 die späteren Anforderungen REQ-13, REQ-23 und REQ-24 zugunsten von
  Qualität und Nutzertests zurückgestellt (Abschnitt 6).

- Die Online-Demo läuft auf kostenlosem Hosting (Render, Supabase).
  Betriebskosten und Weiterbetrieb über das Projekt hinaus sind nicht
  geklärt.

- Neue Erkenntnisse aus Interviews und Tests werden der betroffenen ID
  zugeordnet, im Backlog verwaltet und mit Quelle dokumentiert. So
  bleibt nachvollziehbar, was sich warum geändert hat.

## **Änderungsprotokoll**

| **Datum**  | **Änderung**                                                                                                                                                                                                     | **Anlass**            |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| 13.10.2026 | Erste Fassung zu P2                                                                                                                                                                                              | P2                    |
| 26.10.2026 | Abschnitt 4 „Rahmenbedingungen“ (RB-01 bis RB-04) neu                                                                                                                                                            | Feedback P2           |
| 26.10.2026 | UC-01 (P2) aufgeteilt in UC-01 bis UC-05 im Use-Case-Template (Abschnitt 5); Feld „Use Case“ in allen Anforderungen                                                                                              | Feedback P2           |
| 26.10.2026 | REQ-12 überführt in RB-01; REQ-14 geteilt: Feiertage → RB-03, Urlaub bleibt REQ-14 (MVP, vorgezogen)                                                                                                             | Feedback P2, Prototyp |
| 26.10.2026 | Abschnitt 12 „Abweichungen zwischen Anforderungen und Prototyp“ (ABW-01 bis ABW-03) neu                                                                                                                          | Abgleich mit Prototyp |
| 26.10.2026 | Feedback-Runde zum Prototyp (FB-08 bis FB-11) ergänzt; REQ-05 AK 4; REQ-22 und REQ-23 neu; ABW-01 entschieden                                                                                                    | Feedback P3           |
| 09.11.2026 | Sprint-1-Stand eingearbeitet: ABW-01 und ABW-02 geschlossen, RB-01 und RB-03 umgesetzt, REQ-22 umgesetzt; Stand der Use Cases aktualisiert; REQ-23 nach Sprint 2 verschoben                                      | Sprint 1              |
| 09.11.2026 | Feedbackrunde 3 (FB-12 bis FB-15) ergänzt; REQ-11 AK 2 und 3 (Entscheidung E-01), E-02; REQ-24 und REQ-25 neu                                                                                                    | Feedback P4           |
| 23.11.2026 | Feedbackrunde 4 (FB-16 bis FB-21) und Entscheidung E-04 ergänzt; REQ-26 neu; ABW-03 geschlossen                                                                                                                  | Nutzertest P5         |
| 08.12.2026 | Feedbackrunde 5 (FB-22 bis FB-27) und Entscheidung E-05 ergänzt                                                                                                                                                  | Nutzertest P6         |
| 16.12.2026 | Abschlussversion: Feld „Stand“; REQ-10 AK 3 an REQ-11 angepasst; UC-06 und UC-07 neu, UC-02 um REQ-22 erweitert; Abschnitt 11 „Validierung“ und Abschnitt 14 „Literatur“ neu; Klarstellung der Sprintbezeichnung | P7, Abgabe            |

# **14 Literatur**

Cockburn, A. (2001). Writing Effective Use Cases. Addison-Wesley.

Cohn, M. (2004). User Stories Applied: For Agile Software Development.
Addison-Wesley.

ISO/IEC (2023). ISO/IEC 25010:2023 Systems and software engineering –
Systems and software Quality Requirements and Evaluation (SQuaRE) –
Product quality model. Genf: ISO.

Lewis, J. R., Utesch, B. S. & Maher, D. E. (2013). UMUX-LITE: When
there’s no time for the SUS. In Proceedings of the SIGCHI Conference on
Human Factors in Computing Systems (CHI ’13). ACM.

North, D. (2006). Introducing BDD. Better Software, März 2006.

Pohl, K. & Rupp, C. (2021). Basiswissen Requirements Engineering (5.
Aufl.). dpunkt.verlag.

Ries, E. (2011). The Lean Startup. Crown Business.

Sauro, J. & Dumas, J. S. (2009). Comparison of three one-question,
post-task usability questionnaires. In Proceedings of the SIGCHI
Conference on Human Factors in Computing Systems (CHI ’09). ACM.

Arbeitszeitgesetz (ArbZG), Betriebsverfassungsgesetz (BetrVG) und
Datenschutz-Grundverordnung (DSGVO), jeweils in der geltenden Fassung.
