---
title: 1. Ausgangslage und Grundbegriffe
nav_order: 2
---

# 1. Ausgangslage und Grundbegriffe
{: .no_toc }

1. TOC
{:toc}

![Aufbau von Microsoft Fabric: Tenant, Domänen, Workspaces, Items, OneLake und Kapazität](assets/fabric-hierarchie.svg)

## Die Ebenen von Microsoft Fabric

| Ebene | Aufgabe | Was sie **nicht** ist |
|---|---|---|
| **Tenant** | Oberster Container der Organisation, eine Fabric-Instanz pro Microsoft-Entra-Tenant | – |
| **Domäne** (und Unterdomäne) | Logische Gruppierung von Workspaces nach Geschäftsbereich, Grundlage für Data Mesh und delegierte Verwaltung | Keine Sicherheits- oder Speichergrenze für Daten |
| **Workspace** | Zusammenarbeit, Rollen (Admin, Member, Contributor, Viewer), Git-Anbindung, Bereitstellung | Kein Speicher und keine Rechenleistung |
| **Item** | Lakehouse, Warehouse, Pipeline, Notebook, Dataflow, semantisches Modell, Bericht | – |
| **OneLake** | Ein logischer Data Lake für den ganzen Tenant, Daten im offenen Delta-Parquet-Format | Keine Rechenleistung |
| **Kapazität** (F-SKU) | Rechenleistung in Capacity Units (CU), wird Workspaces zugewiesen | Kein Speicherort |

Quellen: [Microsoft Learn – Fabric domains](https://learn.microsoft.com/fabric/governance/domains), [Microsoft Learn – OneLake overview](https://learn.microsoft.com/fabric/onelake/onelake-overview), [Microsoft Learn – Workspaces](https://learn.microsoft.com/fabric/fundamentals/workspaces), [Microsoft Learn – Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses).

{: .note }
> Merksatz für den Kurs: **Der Workspace organisiert, OneLake speichert, die Kapazität rechnet.** Wer Kosten verstehen will, muss diese drei Dinge auseinanderhalten.

## Medallion-Architektur

| Schicht | Inhalt | Typisches Item in Fabric |
|---|---|---|
| **Bronze** | Rohdaten 1:1 aus SAP, unverändert, mit Ladezeitpunkt | Lakehouse (Dateien und Delta-Tabellen) oder gespiegelte Datenbank |
| **Silber** | Bereinigt, typisiert, dedupliziert, mit Standortdaten angereichert | Lakehouse oder Warehouse |
| **Gold** | Fachliche Sternschemata, Kennzahlen, für alle Standorte gültig | Warehouse oder Lakehouse, darüber semantisches Modell (Direct Lake) |

Quelle: [Microsoft Learn – Implement medallion lakehouse architecture in Fabric](https://learn.microsoft.com/fabric/onelake/onelake-medallion-lakehouse-architecture).

## Lakehouse oder Warehouse?

| Kriterium | Lakehouse | Warehouse |
|---|---|---|
| Hauptsprache | Spark (PySpark, Spark SQL), dazu SQL-Analyseendpunkt nur lesend | T-SQL mit vollem Schreibzugriff (DML, DDL) |
| Datenformate | Strukturiert und unstrukturiert (Dateien, Delta) | Strukturiert (Delta-Tabellen) |
| Typische Nutzer | Data Engineers | SQL-Entwickler, BI-Teams, frühere BW-Modellierer |
| Transaktionen | Pro Tabelle | Tabellenübergreifend |

Quelle: [Microsoft Learn – Choose a data store (Fabric decision guide)](https://learn.microsoft.com/fabric/fundamentals/decision-guide-data-store).

Im Szenario bedeutet das: Das **Warehouse** der Zentrale ist die Heimat der Teams, die heute in BW modellieren. Das **Lakehouse** nimmt Bronze auf und stellt Silber und Gold für Spark-Workloads und für die Standorte bereit.

## OneLake-Shortcuts

Ein Shortcut ist ein Verweis auf Daten an anderer Stelle (anderer Workspace, ADLS Gen2, S3 und andere). Die Daten werden **nicht kopiert**. Für die Kosten gilt:

- **Rechenleistung und Transaktionen** zahlt die Kapazität des Workspace, **in dem der Shortcut liegt** (der lesende Workspace). Gemeint ist die Rechenleistung, nicht die Lizenz der Personen, die Berichte ansehen: Unter F64 braucht jeder Leser von Power-BI-Inhalten weiterhin Pro (siehe [Kapitel 4](04-kosten.html)).
- **Speicher** zahlt weiterhin die Kapazität, **in der die Daten liegen** (der Erzeuger).
- Ist die Kapazität des Erzeugers pausiert, kann der lesende Workspace trotzdem über den Shortcut lesen. Ist dessen Kapazität pausiert, geht es nicht.

Quellen: [Microsoft Learn – Fabric capacity and OneLake consumption](https://learn.microsoft.com/fabric/onelake/onelake-capacity-consumption), [Microsoft Fabric Blog – Shortcuts across capacities](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/use-onelake-shortcuts-to-access-data-across-capacities-even-when-the-producing-c/5173055).
