---
title: 12. Verteilung an Endnutzer
nav_order: 10.3
---

# 12. Verteilung an Endnutzer
{: .no_toc }

Wie kommen Berichte und Daten zu den Menschen, die sie brauchen? Drei typische Fälle: allgemeine Dashboards für viele, spezielle Berichte für einen kleinen Kreis und ein „Datenportal“ zum Filtern und Exportieren. Am Ende die Frage, wo die Grenze zwischen Sinn und Unsinn liegt.

1. TOC
{:toc}

## Grundsatz: Ein Modell, viele Ausgaben

Alle drei Fälle greifen auf **dieselben zertifizierten semantischen Modelle** zu (siehe [Kapitel 10](10-entwicklung-betrieb.html#wem-gehört-das-semantische-modell)). Was sich unterscheidet, ist nur das **Format der Ausgabe** und **wer es sieht**. Die Sicherheit (Zeilensicherheit je Werk) liegt im Modell und gilt damit überall: im Bericht, in Excel, im paginierten Bericht und bei Copilot.

| Fall | Werkzeug | Wer baut es | Wer sieht es |
|---|---|---|---|
| Allgemeine Dashboards | Power-BI-Bericht in einer **Org-App** | BI-Team | Viele, über Zielgruppen (Audiences) |
| Spezielle Berichte, kleiner Kreis | Eigener Bericht in derselben App, **eigene Zielgruppe** | BI-Team oder Fachbereich | Wenige, namentlich oder per Gruppe |
| „Datenportal“: filtern und exportieren | **Paginierter Bericht** mit Parametern, **Analysieren in Excel** | BI-Team | Fachanwender mit Excel-Bedarf |
| Ad-hoc-Fragen in Sprache | **Copilot** oder **Data Agent** auf dem Modell (siehe [Kapitel 8](08-copilot.html)) | BI-Team bereitet Modell vor | Fachanwender, ab F2 |

## Allgemeine Dashboards: Org-Apps mit Zielgruppen

Für Berichte, die viele Menschen regelmäßig lesen (Umsatz je Werk, Auftragseingang, Lieferperformance), ist die **App** der richtige Weg, nicht das Teilen einzelner Berichte und nicht die Workspace-Rolle.

- **Org-Apps** sind ein eigenes Fabric-Element. Ein Workspace kann **mehrere** Org-Apps haben, jede mit eigener Navigation und eigenen **Zielgruppen** (bis 25 je App). Damit sieht z. B. die Geschäftsführung andere Seiten als die Werksleitung von Werk 1000.
- Leser **installieren nichts**. Die App erscheint auf der Startseite, im OneLake-Katalog und unter Apps.
- Der Zugriff auf die App gibt automatisch Leserecht auf die enthaltenen Berichte und Modelle, auch wenn das Modell in einem anderen Workspace liegt (z. B. `ZEN-Modelle`).
- Die ältere **Workspace-App** (eine je Workspace, mit Versionsstand) funktioniert weiter.
- **Abonnements** (E-Mail mit Momentaufnahme) ergänzen die App für Leser, die nicht selbst hineinschauen.

Lizenz: Leser brauchen **Pro**, solange die Kapazität kleiner als F64 ist (siehe [Kapitel 4](04-kosten.html)).

Quellen: [Microsoft Learn – Get started with org apps](https://learn.microsoft.com/power-bi/explore-reports/org-app-items), [Microsoft Learn – Content distribution and sharing](https://learn.microsoft.com/power-bi/guidance/powerbi-implementation-planning-content-distribution-sharing).

## Spezielle Berichte für einen kleinen Kreis

Ein Bericht für fünf Personen der Qualitätssicherung braucht keinen eigenen Workspace und keine eigene App.

- **In dieselbe App aufnehmen** und nur einer **eigenen Zielgruppe** zeigen. Das hält die Zahl der Apps klein und alles an einem Ort.
- Die Personen über eine **Entra-Gruppe** berechtigen, nicht einzeln. Dann regelt die Fachabteilung die Mitgliedschaft, nicht das BI-Team.
- **Zeilensicherheit** bleibt im Modell. Ein Spezialbericht braucht kein eigenes Modell, nur eigene Seiten.
- **Direktes Teilen** eines Berichts nur für kurzlebige Fälle (Abstimmung, Prototyp). Geteilte Einzelberichte verlieren schnell den Überblick über Berechtigungen.
- Baut der Fachbereich selbst, dann auf dem zertifizierten Modell per **Live-Verbindung**, im eigenen Fachbereichs-Workspace. Das ist verwaltetes Self-Service-BI.

## „Datenportal“: Filtern und als Excel exportieren

Typischer Wunsch: *„Zeige mir alle Materialnummern mit Wareneingang in Werk 1000 aus den letzten 12 Monaten mit Menge und Rechnungswert, als Excel.“* Dafür gibt es drei Wege, je nach Menge und Zweck.

| Weg | Gut für | Grenzen |
|---|---|---|
| **Paginierter Bericht** mit Parametern (Werk, Zeitraum, Materialgruppe) | Vollständige Listen, feste Spalten, Export nach Excel, CSV, PDF; E-Mail-Abo mit Ergebnis | Wird im Report Builder gebaut; Speichergrenzen der Kapazität |
| **Analysieren in Excel** bzw. **verbundene Tabellen** | Anwender bauen ihre Pivot oder Liste selbst in Excel, Daten bleiben **live** mit dem Modell verbunden, RLS gilt | Braucht Pro-Lizenz und Build-Recht; kein Ersatz für Massenextrakte |
| **Export aus einem Visual** | Gelegentlich ein paar Zeilen mitnehmen | **150.000 Zeilen** als .xlsx, **30.000** als .csv; Export kann vom Admin abgeschaltet sein |

**Empfehlung:** Für das „Datenportal“ **einen paginierten Bericht je Fachfrage** (z. B. *Wareneingang nach Material*) mit Parametern und Excel-Export, auf dem zertifizierten Modell. Wer regelmäßig in Excel weiterrechnet, bekommt **Analysieren in Excel** statt Exportdateien. So bleiben Zahlen aktuell und die Zeilensicherheit greift.

Quellen: [Microsoft Learn – Export data from a visualization](https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-export-data), [Microsoft Learn – Paginated reports in Power BI](https://learn.microsoft.com/power-bi/paginated-reports/paginated-reports-report-builder-power-bi), [Microsoft Learn – Analyze in Excel](https://learn.microsoft.com/power-bi/collaborate-share/office-integration/service-analyze-in-excel).

## Wo liegt die Grenze zwischen Sinn und Unsinn?

{: .highlight }
> Faustregel: **Power BI beantwortet Fragen. Es ist keine Exportmaschine.**

**Sinnvoll**

- Berichte, die eine wiederkehrende Frage beantworten und von vielen gelesen werden.
- Parametrisierte Listen für klar umrissene Fachfragen, auch mit Excel-Export.
- Excel mit Live-Verbindung, wenn Anwender selbst rechnen wollen.
- Copilot oder Data Agent für Ad-hoc-Fragen, wenn das Modell sauber beschrieben ist.

**Warnzeichen**

- Ein Bericht, dessen einziger Zweck der Export-Knopf ist, und das jeden Morgen. Dann fehlt eine Fachfrage, oder der Prozess gehört in eine **Schnittstelle** (Pipeline, Copy Job, Datei in OneLake) statt in Handarbeit.
- Exporte mit Hunderttausenden Zeilen, die dann in Excel gefiltert werden. Der Filter gehört in den Bericht.
- „Alle Spalten aus allen Tabellen“ als Portal. Das ist ein Data-Lake-Browser, kein Bericht, und umgeht die Modellpflege.
- Für jede Abteilung ein eigenes Modell mit denselben Kennzahlen. Das führt zu abweichenden Zahlen.
- Exportierte Dateien als neue Datenquelle für andere Berichte. Damit entsteht eine Schatten-IT neben dem Modell.

**Grenze bei Massendaten:** Wer wirklich Rohdaten braucht (Data Scientists, Prüfer), bekommt **Lesezugriff auf den SQL-Endpunkt** oder eine **Freigabe in OneLake**, nicht einen größeren Excel-Export. Das ist kontrollierbar und protokolliert.

## Verteilung im Szenario

| Zielgruppe | Was sie bekommt |
|---|---|
| Geschäftsführung | Org-App „Vertrieb“, Zielgruppe *Geschäftsführung*: Übersicht alle Werke |
| Werksleitung Werk 1000 / Werk 2000 | Dieselbe App, Zielgruppe *Werke*; RLS filtert auf das eigene Werk |
| Einkauf, Wareneingang | Paginierter Bericht *Wareneingang nach Material* mit Parametern und Excel-Export |
| Controlling | Analysieren in Excel auf dem Vertriebsmodell |
| Data Science | SQL-Endpunkt auf Gold, nur lesend |
