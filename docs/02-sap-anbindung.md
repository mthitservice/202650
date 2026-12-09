---
title: 2. SAP-Integrationswege
nav_order: 3
---

# 2. SAP-Integrationswege in Microsoft Fabric
{: .no_toc }

{: .important }
> **Stand: 9. Dezember 2026.** Die SAP-Integration in Microsoft Fabric entwickelt sich schnell. Produktstatus, unterstützte SAP-Versionen, Regionen, Lizenzbedingungen und Connector-Einschränkungen vor einer Implementierung anhand der verlinkten Herstellerdokumentation erneut prüfen. Prüfdatum je Quelle: siehe [Quellenverzeichnis](quellen.html).

1. TOC
{:toc}

![Integrationswege für SAP-Daten in Microsoft Fabric](assets/sap-anbindungswege.svg)

## Worum es geht – und worum nicht

SAP bleibt **Quellsystem**. Im Szenario wird nur **SAP BW als Reporting-Schicht** abgelöst; die Brücke bleibt SAP-seitig (Datasphere heute, Business Data Cloud morgen), alles danach passiert in Fabric. Dieses Kapitel beschreibt, wie SAP-Daten **extrahiert, repliziert oder föderiert** in OneLake ankommen, damit sie dort im Lakehouse oder Warehouse aufbereitet und mit Power BI, SQL, Spark oder Copilot genutzt werden.

{: .warning }
> **Lizenzhinweis.** Microsoft fordert ausdrücklich, vor jeder Datenextraktion aus SAP die **SAP-Lizenzberechtigungen** der eigenen Organisation zu prüfen, weil manche Extraktionsmethoden zusätzliche Lizenzen oder Nutzungsrechte verlangen ([Microsoft Learn – Extract SAP data](https://learn.microsoft.com/azure/sap/workloads/extract-sap-data)). Für Datasphere-basierte Wege fallen zusätzlich die Preise für **SAP Datasphere Premium Outbound Integration** an ([Learn – Mirroring for SAP](https://learn.microsoft.com/fabric/mirroring/sap)). Diese Unterlage ersetzt keine Lizenzberatung durch SAP.

## Begriffe: Snapshot, Watermark, CDC, Mirroring, Föderation

Die Wege unterscheiden sich vor allem darin, **wie Änderungen erkannt werden**. „Inkrementell“ heißt nicht automatisch „CDC“.

| Verfahren | Was passiert | Löschungen in der Quelle | Beispiel |
|---|---|---|---|
| **Snapshot (Volllast)** | Bei jedem Lauf wird der komplette Bestand gelesen | Werden nur durch Ersetzen des Bestands sichtbar | SAP Table Connector in der Pipeline, BW Open Hub im Copy Job |
| **Watermark-Inkrement** | Gelesen wird nur, was seit dem letzten Lauf einen höheren Wert in einer Zeitstempel- oder Zählerspalte hat | Werden **nicht** erkannt | ABAP-Add-on, SAP Table und SAP HANA im Copy Job (inkrementell) |
| **Change Data Capture (CDC)** | Das Quellsystem führt eine Änderungsliste (z. B. ODP-Delta-Queue) mit Insert, Update, Delete | Werden als Löschung übertragen | ADF SAP CDC (ODP), Datasphere Replication Flow, BW-Delta über DTP/Request-IDs |
| **Mirroring** | Eine Fabric-Engine führt angelieferte Änderungen fortlaufend in einer **schreibgeschützten** Kopie in OneLake zusammen | Werden übernommen, sofern die Quelle sie liefert | Mirroring for SAP (über Datasphere und ADLS Gen2) |
| **Föderation / Zero-Copy** | Daten werden ohne physische Kopie freigegeben oder live abgefragt | Folgen der Quelle | SAP BDC Connect (Delta Sharing), Datasphere-Remote-Tabellen |

Microsoft beschreibt das Watermark-Verfahren selbst als Behelf: Es braucht eine geeignete Spalte, und gelöschte Datensätze werden nicht als Änderung erkannt ([Learn – SAP CDC in Azure Data Factory](https://learn.microsoft.com/azure/data-factory/sap-change-data-capture-introduction-architecture)).

„Zero ETL“ wird in dieser Unterlage nur als **Produktbegriff** verwendet. Auch beim Mirroring gibt es Replikation, Staging (ADLS Gen2), Konfiguration und Kosten.

## SAP-Datenebenen: erst die Semantik, dann der Zugriff

Microsoft unterscheidet vier Ebenen, aus denen Daten gelesen werden können ([Learn – Extract SAP data](https://learn.microsoft.com/azure/sap/workloads/extract-sap-data)):

| Ebene | Inhalt | Wiederverwendete Geschäftslogik | Typischer Zugriff |
|---|---|---|---|
| **Tabellen und Views** | Rohe, stark normalisierte Transaktionsdaten | keine; erfordert gute Kenntnis des SAP-Datenmodells | SAP Table, SAP HANA (Pipeline), ABAP-Add-on |
| **CDS-Views / BW-Extraktoren** | Geschäftsorientierte Sicht mit Joins, Filtern, Beschreibungen | mittel | SAP Table (CDS-SQL-View), ABAP-Add-on, Datasphere `CDS_EXTRACTION`, ADF SAP CDC |
| **BW-InfoObjects / InfoProvider** | Bereinigtes, multidimensionales BW-Modell | hoch | BW Open Hub, Datasphere |
| **BW-Queries** | Kennzahlen, Filter, Hierarchien, SAP-Berechtigungen | am höchsten | SAP BW Connector (Dataflow Gen2), SAP HANA (Calculation Views) |

Faustregel von Microsoft: Je höher die Ebene, desto mehr vorhandene Logik lässt sich wiederverwenden. Dafür übernimmt man auch deren eingebaute Filter, und zusätzliche Felder müssen in der Quelle ergänzt werden (z. B. durch Erweiterung einer CDS-View).

**Entscheidungsregel**

- Rohdaten mit eigener Transformation: **Tabellen oder SQL-Sichten**.
- S/4-Geschäftslogik wiederverwenden: **freigegebene CDS-Views oder Extraktoren**.
- Vorhandenes BW-Modell wiederverwenden: **BW-Objekte (Open Hub) oder BW-Queries**.
- Belastbares Delta inklusive Löschungen: **Datasphere Replication Flow, BW-Delta (Open Hub/DTP), ODP-basiertes CDC** oder eine zertifizierte Partnerlösung.
- Große Datenmengen: Partitionierung, Deltafähigkeit, Löschbehandlung und Last auf dem Quellsystem bewerten.

Der direkte Tabellenzugriff ist damit **nicht pauschal der beste oder schnellste Weg**: Er liest Tabellen technisch korrekt, aber die Geschäftsbedeutung muss man selbst nachbauen.

## Vergleichsmatrix der Integrationswege

### Was der Weg leistet

| # | Weg | Komponente | Quelle → Ziel | Ladeart | Löschungen | Status |
|---|---|---|---|---|---|---|
| 1 | **SAP Table** | Fabric Pipeline, Copy Job | ECC, S/4HANA (DDIC-Tabellen, Views, CDS) → Lakehouse/Warehouse | Snapshot; im Copy Job auch Watermark-Inkrement | nicht erkannt | GA |
| 2 | **SAP HANA** | Dataflow Gen2, Pipeline, Copy Job | HANA, HANA Cloud, Datasphere, BW on HANA (Tabellen, SQL-Views, Calculation Views) → OneLake | Snapshot; im Copy Job auch Watermark-Inkrement | nicht erkannt | GA |
| 3 | **SAP BW** | Dataflow Gen2 | BW 7.3/7.5, BW/4HANA 2.0, analytische Ebene von S/4HANA → OneLake | Import der Query-Ergebnisse | Neuladen | GA |
| 4 | **SAP BW Open Hub** | Pipeline, Copy Job (nur Volllast) | BW-InfoProvider über Open-Hub-Destination → OneLake | Voll; Delta über BW-Request-IDs (DTP) | gemäß BW-Delta-Logik | GA |
| 5 | **OData** | Dataflow Gen2, Pipeline, Copy Job (nur Volllast) | SAP-Gateway-Services, CDS als OData, SuccessFactors → OneLake | Voll, ggf. gefiltert | nicht erkannt | GA |
| 6 | **ABAP-Add-on** | Copy Job | S/4HANA, ECC 6.0 EhP 8, BW 7.50, BW/4HANA → **OneLake-Staging** → Ziel | Voll oder Watermark-Inkrement | nicht erkannt | öffentlich verfügbar seit Build 2026 |
| 7 | **Datasphere Outbound + Copy Job** | Datasphere Replication Flow + Fabric Copy Job | alle Datasphere-Quellen → ADLS Gen2 / S3 / GCS → Lakehouse, Warehouse, SQL-DB | Initial + Delta (CDC) | werden übertragen | dokumentiert |
| 8 | **Mirroring for SAP** | Datasphere Replication Flow + Fabric Mirroring | alle Datasphere-Quellen → ADLS Gen2 → **Mirrored SAP Database** (schreibgeschützt) | Initial + Delta, fortlaufend gemergt | werden übernommen | GA |
| 9 | **SAP CDC** | **Azure Data Factory** (Mapping Data Flow) | ODP-fähige Systeme (ECC, S/4HANA, BW, BW/4HANA, SLT) → ADLS Gen2 / OneLake | Voll + ODP-Delta | werden übertragen | GA in ADF, **kein Fabric-nativer Connector** |
| 10 | **SAP BDC Connect for Fabric** | SAP Business Data Cloud + OneLake | SAP-Datenprodukte ↔ OneLake | Zero-Copy (Delta Sharing), bidirektional | folgen der Quelle | angekündigt, GA für H2 2026 geplant, eingeschränkte Vorschau |

### Was der Weg voraussetzt

| # | Weg | Authentifizierung | Gateway | SAP-Versionen | Lizenz / Kosten | Bekannte Einschränkungen |
|---|---|---|---|---|---|---|
| 1 | SAP Table | Basic | On-premises Gateway | NetWeaver ≥ 7.01 (aktueller SP-Stack) | SAP-Nutzungsrechte; Fabric-CU | kein echtes CDC; Partitionierung für große Tabellen nötig |
| 2 | SAP HANA | Basic, Windows | On-premises Gateway | HANA, HANA Cloud | SAP-Nutzungsrechte (Datenbankzugriff); Fabric-CU | Tabellenebene ohne SAP-Anwendungssemantik, Kenntnis des Datenmodells nötig |
| 3 | SAP BW | Basic, Windows | On-premises Gateway | BW 7.3, 7.5, BW/4HANA 2.0 | Fabric-CU | liefert Query-Ergebnisse, keine Rohdatenextraktion |
| 4 | BW Open Hub | Basic | On-premises Gateway | BW ≥ 7.01; **BW/4HANA nicht unterstützt** | SAP-Nutzungsrechte; Fabric-CU | je Open-Hub-Destination nur ein DTP; letzte Anfrage wird standardmäßig ausgelassen |
| 5 | OData | Pipeline/Copy Job: Anonymous, Basic; Dataflow Gen2 zusätzlich Organizational Account | optional | je nach Service | Fabric-CU | Paging und Performance; OAuth-Flows der SAP-Seite (z. B. Datasphere) passen nicht automatisch |
| 6 | ABAP-Add-on | Basic über SAP-Table-Verbindung | On-premises Gateway (≥ Mai 2026) + SAP .NET Connector | siehe oben; **NetWeaver ≤ 7.40 nicht unterstützt** | SAP-Transporte; Fabric-CU | kein Message Server; 12 h SAP → Staging, 24 h je Tabelle; Auto-Partitionierung nicht bei mehreren App-Servern |
| 7 | Datasphere + Copy Job | Datasphere-Verbindungen; Storage-Zugriff | nein (Cloud-Speicher) | alle Datasphere-Quellen | **Premium Outbound Integration**; Copy-Job-CU; Speicher | Group Delta = None, Parquet; Load Type Initial and Delta |
| 8 | Mirroring for SAP | Datasphere-Verbindungen; Shortcut auf ADLS Gen2 | nein | alle Datasphere-Quellen | **Premium Outbound Integration**; Replikations-Compute frei, Speicher bis Grenze frei | Parquet, Group Delta = None; Objekte nur über den Replication Flow steuerbar |
| 9 | SAP CDC (ADF) | SAP-Benutzer über Self-hosted IR | Self-hosted Integration Runtime | ODP-fähige Releases | **SAP-Hinweis 3255746** prüfen; ADF-Kosten | Security-Patch kann ODP-RFC-Aufrufe von Drittclients blockieren |
| 10 | BDC Connect | über SAP BDC | nein | SAP-Datenprodukte | SAP Business Data Cloud | nur verfügbare Datenprodukte; GA-Status prüfen |

Quellen der Matrix: [Learn – Extract SAP data](https://learn.microsoft.com/azure/sap/workloads/extract-sap-data), [Learn – Copy job for SAP via ABAP Add-On](https://learn.microsoft.com/fabric/data-factory/copy-job-tutorial-sap-abap), [Learn – Copy job SAP Datasphere Outbound](https://learn.microsoft.com/fabric/data-factory/copy-job-tutorial-sap-datasphere), [Learn – Mirroring for SAP](https://learn.microsoft.com/fabric/mirroring/sap), [Learn – Mirroring SAP Limitations](https://learn.microsoft.com/fabric/mirroring/sap-limitations), [Learn – SAP CDC in ADF](https://learn.microsoft.com/azure/data-factory/sap-change-data-capture-introduction-architecture), [Learn – SAP connectors in ADF](https://learn.microsoft.com/azure/data-factory/industry-sap-connectors), Fabric-Connector-Übersichten für [SAP Table](https://learn.microsoft.com/fabric/data-factory/connector-sap-table-application-server-overview), [SAP HANA](https://learn.microsoft.com/fabric/data-factory/connector-sap-hana-overview), [SAP BW](https://learn.microsoft.com/fabric/data-factory/connector-sap-bw-application-server), [SAP BW Open Hub](https://learn.microsoft.com/fabric/data-factory/connector-sap-bw-open-hub-application-server-overview), [OData](https://learn.microsoft.com/fabric/data-factory/connector-odata-overview).

## Die Wege im Einzelnen

### Klassische Fabric-Connectoren (1–5)

- **SAP Table** verbindet sich mit ABAP-basierten Systemen und liefert **Snapshot-Extraktion** von Tabellen, Views und CDS-Views. Für große Mengen gibt es Partitionierung nach Spalten wie dem Buchungsdatum.
- **SAP HANA** kann zwei Ebenen lesen: in Dataflow Gen2 typischerweise die analytische Ebene (Calculation Views), in Pipelines die Tabellen und SQL-Views.
- **SAP BW** liest die analytische Ebene (BW-Queries) mit Kennzahlen, Hierarchien, Filtern und Berechtigungen. Das ist **keine Rohdatenextraktion**.
- **SAP BW Open Hub** liest Daten, die BW über Open-Hub-Destinationen bereitstellt. Delta steuert BW über DTP und Request-IDs. Laut Microsoft wird **BW/4HANA von diesem Connector nicht unterstützt**.
- **OData** nutzt standardisierte REST-Services, z. B. freigegebene Geschäftsobjekte oder als OData veröffentlichte CDS-Views (siehe Abschnitt [OData](#odata-möglich-aber-nicht-universell)).

### ABAP-Add-on mit Copy Job (6)

Seit November 2026 dokumentiert Microsoft den **Copy Job for SAP via ABAP Add-On**. Er erweitert die Connectoren SAP HANA, SAP Table und SAP BW Open Hub. Ein **Microsoft Data Integration ABAP Add-On** wird per SAP-Transport im SAP-System installiert und liest über ABAP SQL auf dem Anwendungsserver.

- **Ablauf:** Das On-premises Data Gateway verbindet sich mit dem SAP-Anwendungsserver und stößt die Extraktion an. Die Daten schreibt SAP **direkt in ein OneLake-Staging**, danach landen sie im Ziel.
- **SAP-Systeme:** S/4HANA (alle Versionen), ECC 6.0 EhP 8 auf NetWeaver 7.50, BW/4HANA (alle Versionen), BW 7.50. NetWeaver 7.40 oder älter (z. B. ECC 6.0 EhP 7) wird nicht unterstützt.
- **Objekte:** transparente, Pool- und Clustertabellen, Views und CDS-Views (über den SQL-View-Namen).
- **Ladearten:** Vollkopie oder **watermark-basierte** inkrementelle Kopie (Zeitstempel- oder DATS-Spalte), Schreibmethode *Merge* mit Schlüsselspalten. Löschungen in SAP werden damit **nicht** automatisch erkannt.
- **Voraussetzungen:** Fabric-Kapazität, On-premises Data Gateway (mindestens Version Mai 2026) mit 64-Bit **SAP Connector for Microsoft .NET**, Import der Transporte durch die SAP-Basis, **eingehendes RFC** vom Gateway zum SAP-System und **ausgehendes HTTPS** von Gateway und SAP-System zu `*.onelake.fabric.microsoft.com`.
- **Grenzen:** kein SAP Message Server; Abbruch nach **12 Stunden** (SAP → OneLake-Staging) bzw. **24 Stunden** Ende-zu-Ende je Tabelle; bei DATS-Watermark kann es Doppelungen geben (deshalb Merge); Auto-Partitionierung nicht bei mehreren Anwendungsserver-Instanzen.
- **ODP:** Das Add-on nutzt nicht die ODP-RFC-API und ist laut Microsoft von SAP-Hinweis 3255746 nicht betroffen.

Quellen: [Learn – Copy job for SAP via ABAP Add-On (24.11.2026)](https://learn.microsoft.com/fabric/data-factory/copy-job-tutorial-sap-abap), [Learn – SAP CDC in ADF, Hinweis zu Alternativen](https://learn.microsoft.com/azure/data-factory/sap-change-data-capture-introduction-architecture).

### Datasphere Outbound mit Copy Job (7)

Zweistufig:

1. **SAP Datasphere** extrahiert mit einem **Replication Flow** Anfangsbestand und Änderungen aus der SAP-Quelle und schreibt sie nach **ADLS Gen2, Amazon S3 oder Google Cloud Storage** (Parquet, Group Delta = None).
2. Ein **Fabric Copy Job** liest diesen Staging-Container und überträgt **Inserts, Updates und Deletes** in ein unterstütztes Ziel, etwa Lakehouse, Warehouse oder SQL-Datenbank.

Unterstützt werden alle Quellen, die Datasphere anbietet, u. a. S/4HANA, ECC, BW, BW/4HANA und Datasphere selbst. Voraussetzung ist **Premium Outbound Integration**. Vorteil gegenüber Mirroring: freies Ziel und eigener Zeitplan. Der Copy Job verbraucht Fabric-CU.

Quelle: [Learn – Copy job: SAP via SAP Datasphere Outbound](https://learn.microsoft.com/fabric/data-factory/copy-job-tutorial-sap-datasphere).

### Mirroring for SAP (8)

Mirroring ist **keine direkte Verbindung von SAP nach OneLake**. Microsoft beschreibt ausdrücklich einen zweistufigen Prozess:

1. Ein **SAP-Datasphere-Replication-Flow** extrahiert Anfangsbestand und Änderungen und legt sie in einem **ADLS-Gen2-Container** ab (Parquet, Group Delta = None, Load Type *Initial and Delta* oder *Initial Only*).
2. Die **Fabric-Mirroring-Engine** verbindet sich über einen Shortcut mit diesem Container und führt die Daten fortlaufend in einer **gespiegelten Datenbank** in OneLake zusammen.

Ergebnis ist eine **schreibgeschützte, kontinuierlich aktualisierte Kopie** mit automatisch erzeugtem SQL-Analyseendpunkt. Welche Objekte gespiegelt werden, steuert der Replication Flow, nicht Fabric.

Benötigt werden: SAP Datasphere mit **Premium Outbound Integration**, ein ADLS-Gen2-Container, ein Replication Flow, Parquet als Format und die Mirroring-Konfiguration in Fabric.

Kosten laut Microsoft: Die Fabric-Rechenleistung für die Replikation ist kostenlos, Mirroring-Speicher ist bis zu einer kapazitätsabhängigen Grenze frei, Abfragen mit SQL, Power BI oder Spark kosten normal. Auf SAP-Seite gilt die Preisstellung für Premium Outbound Integration.

Quellen: [Learn – Mirroring for SAP](https://learn.microsoft.com/fabric/mirroring/sap), [Learn – Tutorial Mirroring SAP via Datasphere](https://learn.microsoft.com/fabric/mirroring/sap-datasphere-tutorial), [Learn – Limitations](https://learn.microsoft.com/fabric/mirroring/sap-limitations).

{: .note }
> **Weg 7 und Weg 8 nicht verwechseln.** Beide nutzen Datasphere Outbound, das Ziel ist aber verschieden:
> - Datasphere Outbound → Staging-Speicher → **Fabric Copy Job** → Lakehouse / Warehouse
> - Datasphere Outbound → ADLS Gen2 → **Fabric Mirroring** → Mirrored SAP Database (schreibgeschützt)

### SAP CDC – ein Azure-Data-Factory-Weg (9)

Der **SAP-CDC-Connector** ist ODP-basiert und laut Microsoft als **Azure-Data-Factory-Datenfluss** dokumentiert, nicht als Fabric-Connector. Er nutzt die ODP-Delta-Queue, braucht kein Watermark und überträgt Inserts, Updates und Deletes. Ziel kann ADLS Gen2 oder OneLake sein.

Richtige Formulierung: *Für ODP-basiertes SAP CDC kann weiterhin der SAP-CDC-Connector in Azure Data Factory eingesetzt werden. Fabric bietet daneben eigene inkrementelle und spiegelungsbasierte Integrationswege.* Microsoft empfiehlt für neue SAP-Workloads mit Fabric als Analyseplattform die Integration in Fabric selbst; bestehende ADF-Pipelines müssen nicht sofort umgebaut werden.

{: .warning }
> **SAP-Hinweis 3255746 (ODP-RFC).** Laut Microsoft kündigt eine Aktualisierung dieses SAP-Hinweises einen Security-Patch an, der eingehende Aufrufe der ODP-RFC-API von Drittclients blockiert, **einschließlich des SAP-CDC-Connectors in Azure Data Factory**. Microsoft rät, den Hinweis (und Hinweis 3439624) vor der Installation zu prüfen und vor dem Einsatz zu klären, ob er für die eigene SAP-Lizenzierung relevant ist. Als **nicht betroffene** Alternativen nennt Microsoft: Mirroring for SAP über Datasphere, SAP BDC Connect for Fabric, den Copy Job mit ABAP-Add-on und zertifizierte Partnerlösungen mit Open Mirroring.
>
> Quellen: [Learn – SAP CDC in ADF (Hinweis oben auf der Seite)](https://learn.microsoft.com/azure/data-factory/sap-change-data-capture-introduction-architecture), [Learn – Extract SAP data](https://learn.microsoft.com/azure/sap/workloads/extract-sap-data), [SAP-Hinweis 3255746 (SAP for Me, Login nötig)](https://me.sap.com/notes/3255746).

### SAP Business Data Cloud Connect for Microsoft Fabric (10)

SAP und Microsoft haben auf der Microsoft Ignite 2025 **SAP BDC Connect for Microsoft Fabric** angekündigt: SAP-Datenprodukte sollen ohne Kopie (Delta Sharing) in OneLake nutzbar sein, in beide Richtungen. SAP nannte als GA-Ziel Q3 2026, Microsoft und SAP später die zweite Jahreshälfte 2026; zwischenzeitlich gab es eine eingeschränkte Vorschau. Eine GA-Meldung lag bei Redaktionsschluss nicht vor. Microsoft weist darauf hin, die SAP-Bedingungen zur Weiterverwendung der Daten in nachgelagerten Lösungen zu prüfen.

Quellen: [SAP News – BDC Connect for Microsoft Fabric](https://news.sap.com/2025/11/sap-bdc-connect-for-microsoft-fabric-business-insights-ai-innovation/), [Microsoft Fabric Blog – SAP and Microsoft accelerate business insights](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/sap-and-microsoft-accelerate-business-insights-and-ai-innovation-with-sap-busine/5172482), [Learn – SAP CDC in ADF (Alternativen)](https://learn.microsoft.com/azure/data-factory/sap-change-data-capture-introduction-architecture).

### Föderation in die andere Richtung

Die (inzwischen archivierte) gemeinsame Referenzarchitektur von SAP und Microsoft beschreibt außerdem, wie SAP Datasphere Fabric-Daten **live** einbindet oder Daten aus ADLS Gen2 importiert. Das ist nützlich, wenn SAP Analytics Cloud weiter genutzt wird.

Quelle: [SAP Architecture Center – Azure data integration with SAP Datasphere (archiviert)](https://architecture.learning.sap.com/docs/ref-arch/9ce2bd).

## OData: möglich, aber nicht universell

Fabric unterstützt OData in Pipelines, Copy Job und Dataflow Gen2. Die Authentifizierung unterscheidet sich ([Learn – OData connector overview](https://learn.microsoft.com/fabric/data-factory/connector-odata-overview)):

| Fabric-Komponente | Authentifizierung | Ladeart |
|---|---|---|
| Pipeline (Copy, Lookup) | Anonymous, Basic | Voll |
| Copy Job | Anonymous, Basic | nur Volllast |
| Dataflow Gen2 | Anonymous, Basic, **Organizational Account** | Voll |

SAP Datasphere verlangt für die OData-Nutzung durch Drittclients passende Rollen und Berechtigungen sowie einen **OAuth-Client**; SAP beschreibt dafür einen **dreibeinigen OAuth-2.0-Authorization-Code-Flow** mit Benutzeranmeldung ([SAP Help – Consume Data in Power BI and Other Clients via OData](https://help.sap.com/docs/SAP_DATASPHERE/c8a54ee704e94e15926551293243fd1d/add771abf6f54c9d8de4c7e470a0e6f0.html), [SAP Help – OAuth-Client mit Interactive Usage](https://help.sap.com/docs/SAP_DATASPHERE/9f804b8efa8043539289f42f372c4862/db71f7e867ca46889dc1ae33b1f75f19.html)). Dieser Flow ist in der Fabric-Connector-Übersicht nicht als Authentifizierungsart aufgeführt.

{: .note }
> **Formulierung für die Praxis:** OData ist grundsätzlich möglich. Die konkrete Umsetzbarkeit hängt von Endpunkt, OAuth-Flow, Fabric-Komponente und Connector ab und muss anhand der Authentifizierungsanforderungen geprüft werden. Für große Datenmengen sind Paging und Performance zu testen.

## Entscheidungsassistent

Diese Fragen der Reihe nach beantworten:

1. **Welche SAP-Quelle?** ECC, S/4HANA, BW, BW/4HANA, HANA oder Datasphere. (BW/4HANA → nicht Open Hub; ECC unter EhP 8 → nicht ABAP-Add-on.)
2. **Welche Datenebene?** Tabellen, CDS-Views, Extraktoren, BW-Objekte oder BW-Queries (siehe [Datenebenen](#sap-datenebenen-erst-die-semantik-dann-der-zugriff)).
3. **Welche Aktualität?** Einmallast, Batch, Watermark-Inkrement oder echtes CDC.
4. **Wie werden Löschungen behandelt?** Wenn Löschungen wichtig sind: Wege 7, 8, 9 oder BW-Delta, nicht Watermark.
5. **Welche Datenmenge und Ladezeit?** Zeitlimits (ABAP-Add-on 12 h/24 h), Partitionierung, Last auf dem SAP-System.
6. **Welche Geschäftslogik soll erhalten bleiben?** Je höher die Ebene, desto mehr Logik bleibt erhalten.
7. **Sind SAP- und Datasphere-Lizenzen vorhanden?** Nutzungsrechte, Premium Outbound Integration, SAP-Hinweis 3255746.
8. **Sind Gateway, RFC, ADLS und Netzwerkfreigaben möglich?** Gateway mit SAP .NET Connector, eingehendes RFC, ausgehendes HTTPS zu OneLake, ADLS-Gen2-Konto.

| Situation | Naheliegender Weg |
|---|---|
| Datasphere ist lizenziert, Delta mit Löschungen aus BW und S/4 wird gebraucht, schreibgeschützte Kopie reicht | **8 – Mirroring for SAP** |
| Wie oben, aber Ziel soll ein Warehouse oder eine SQL-Datenbank mit eigenem Zeitplan sein | **7 – Datasphere Outbound + Copy Job** |
| Kein Datasphere-Outbound, S/4HANA oder ECC EhP 8, Watermark-Inkrement genügt | **6 – ABAP-Add-on** |
| Bestehendes BW-Modell soll wiederverwendet werden (nicht BW/4HANA) | **4 – BW Open Hub** |
| Kuratierte BW-Kennzahlen für Berichte, kleinere Mengen | **3 – SAP BW Connector** |
| BDC ist lizenziert und die benötigten Datenprodukte existieren | **10 – BDC Connect** (Status prüfen) |
| Bestehende ADF-Pipelines mit SAP CDC | **9** weiter betreiben, SAP-Hinweis 3255746 prüfen, mittelfristig Alternative planen |

Für das [Szenario dieser Unterlage](index.html#das-szenario) mit BW und Datasphere sind **Weg 8** (Mirroring) und **Weg 7** (Copy Job) die naheliegenden Startpunkte, ergänzt um **Weg 6** für einzelne ERP-Tabellen. Mittelfristig kommt **Weg 10** (BDC Connect) als SAP-seitige Brücke hinzu.
