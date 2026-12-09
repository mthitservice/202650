---
title: Start
nav_order: 1
---

# SAP-Daten in Microsoft Fabric integrieren
{: .fs-9 }

Integrationswege, Architektur und Grenzen – Lernunterlage für ein Unternehmen mit SAP BW, SAP Datasphere und zwei Standorten.
{: .fs-6 .fw-300 }

{: .note }
> **Zusatzmaterial zur DP-700-Schulung** (Microsoft Fabric Data Engineer) von **Michael Lindner**, Microsoft Certified Trainer. Das Szenario beschreibt ein **fiktives Musterunternehmen**, Ähnlichkeiten mit realen Unternehmen sind nicht beabsichtigt.

{: .important }
> **Stand: 9. Dezember 2026.** Die SAP-Integration in Microsoft Fabric entwickelt sich schnell. Produktstatus, unterstützte SAP-Versionen, Regionen, Lizenzbedingungen und Connector-Einschränkungen sind vor einer Implementierung anhand der verlinkten Herstellerdokumentation erneut zu prüfen.

Diese Dokumentation beschreibt die derzeit verfügbaren Wege, Daten aus **SAP ECC, SAP S/4HANA, SAP BW, SAP BW/4HANA, SAP HANA und SAP Datasphere** in Microsoft Fabric bereitzustellen. Sie vergleicht Connectoren, Replikationsverfahren, Voraussetzungen, Einschränkungen und Lizenzaspekte. Dabei wird zwischen **Snapshot-Extraktion, watermark-basierter inkrementeller Übernahme, Change Data Capture, Mirroring und föderiertem Zugriff** unterschieden. SAP bleibt dabei Quellsystem: Es geht um Extraktion, Replikation oder Föderation von SAP-Daten nach OneLake und deren Analyse.

{: .highlight }
> **Einordnung für den Kurs:** **SAP BW als Reporting-Schicht ablösen** und **SAP als Quellsystem behalten**. Die Brücke bleibt SAP-seitig (**Datasphere heute, Business Data Cloud morgen**), alles danach passiert in **Fabric**.

[Zum Architektur-Poster](poster.html){: .btn .btn-primary .mr-2 }
[Zur Vergleichsmatrix](02-sap-anbindung.html#vergleichsmatrix-der-integrationswege){: .btn .mr-2 }
[Günstigstes Reporting](04-kosten.html#reporting){: .btn }

---

## Das Szenario

Ein fiktives Musterunternehmen betreibt **SAP BW** und **SAP Datasphere**. Die SAP-Systeme laufen in Azure. Künftig soll **Microsoft Fabric** die Analyseplattform werden:

- Eine **Zentrale** mit Fabric Warehouse und Lakehouse (Bronze, Silber, Gold).
- **Zwei Standorte** mit je eigenem Workspace und eventuell eigener Kapazität, die Standortdaten anreichern.
- **Abteilungen** bauen eigene Power-BI-Workspaces und beziehen die Kerndaten über OneLake-Verknüpfungen (Shortcuts) oder zertifizierte semantische Modelle.
- Das Reporting soll **möglichst günstig** sein, langfristig soll **Copilot** auf den semantischen Modellen genutzt werden.
- Die Frage im Raum: **Kann SAP BW als Reporting-Schicht abgelöst werden?** SAP selbst bleibt Quellsystem.

Diese Unterlage wägt die Optionen ab und begründet jede Aussage mit einer Quelle von Microsoft oder SAP.

## Kapitel

| Nr. | Kapitel | Kernfrage |
|---|---|---|
| 1 | [Ausgangslage und Grundbegriffe](01-grundlagen.html) | Tenant, Domäne, Workspace, Kapazität, OneLake – wer macht was? |
| 2 | [SAP-Integrationswege](02-sap-anbindung.html) | Welche Wege gibt es, was leisten sie, was setzen sie voraus? |
| 3 | [Musterarchitekturen](03-musterarchitektur.html) | Zentrale plus zwei Standorte: drei Varianten im Vergleich |
| 4 | [Kosten](04-kosten.html) | Wo entstehen Kosten, und was ist das günstigste Reporting? |
| 5 | [Pro und Contra](05-pro-contra.html) | Was spricht für und gegen jede Option, auch beim Ablösen der BW-Reporting-Schicht? |
| 6 | [Domänenarchitektur und Governance](06-domaenen.html) | Wie ordnet man Standorte und Fachbereiche? |
| 7 | [Staging, Git und Azure DevOps](07-devops.html) | Wie entwickelt und verteilt man sauber, auch bei Massendaten? |
| 8 | [Copilot und semantische Modelle](08-copilot.html) | Was braucht Copilot, was kostet er, und wie führt man ihn vor? |
| 9 | [Demo zum Nachbauen](09-demo-nachbau.html) | Zentrale und zwei Standorte mit SAP-Testdaten in Fabric nachbauen |
| 10 | [Entwicklung und Betrieb](10-entwicklung-betrieb.html) | Lakehouse oder Warehouse, VS Code, Schemaänderungen, Lineage, Rollen und Abteilungsbericht als Power-BI-Projekt |
| 11 | [ML und KI-Analyse](11-ml-ki.html) | Welche ML- und KI-Werkzeuge gibt es, und was verbrauchen sie an Kapazität? |
| 12 | [Verteilung an Endnutzer](12-verteilung.html) | Dashboards, Berichte für kleine Kreise, Datenportal mit Excel-Export: was ist sinnvoll? |
| – | [Quellenverzeichnis](quellen.html) | Quellen mit Herausgeber, Dokumentationsstand, Prüfdatum und belegter Aussage |

## Integrationswege auf einen Blick

| Weg | Charakteristik | Wichtige Einschränkung |
|---|---|---|
| SAP Table Connector | Tabellen, DDIC-Sichten und CDS-Views über den SAP-Anwendungsserver | Snapshot, im Copy Job Watermark-Inkrement; kein echtes CDC |
| SAP HANA Connector | Tabellen, SQL-Sichten und Calculation Views | Tabellenzugriff ohne SAP-Anwendungssemantik |
| SAP BW Connector | Kuratierte analytische Ebene: Queries und Kennzahlen | Keine Rohdatenextraktion |
| SAP BW Open Hub | Export aus BW-verwalteten Datenmodellen | BW/4HANA nicht unterstützt; im Copy Job nur Volllast |
| OData | REST-Services und freigegebene Geschäftsobjekte | Authentifizierung (OAuth), Paging, Performance |
| SAP Datasphere Outbound + Copy Job | SAP-seitige Replikation über Cloudspeicher, Copy Job überträgt Insert/Update/Delete | Premium Outbound Integration und Staging-Stufe nötig |
| Fabric Mirroring für SAP | Kontinuierlich aktualisierte, schreibgeschützte Kopie | Über Datasphere und ADLS Gen2, nicht direkt aus SAP nach OneLake |
| ABAP-Add-on (Copy Job) | Microsoft-Add-on im SAP-System schreibt in OneLake-Staging | SAP-Versionen, Gateway, Transporte, RFC, OneLake-Netzwerkzugriff; Watermark statt CDC |
| Azure Data Factory SAP CDC | ODP-basierte Deltaextraktion | Kein Fabric-Connector; SAP-Hinweis 3255746 und Lizenz prüfen |
| SAP BDC Connect for Fabric | Zero-Copy-Freigabe von SAP-Datenprodukten | Angekündigt, GA-Status prüfen |

Details, Voraussetzungen, Kosten und Entscheidungsassistent: [Kapitel 2](02-sap-anbindung.html).

{: .warning }
> **Lizenzhinweis:** Vor jeder Extraktion aus SAP die SAP-Lizenzberechtigungen prüfen. Microsoft weist ausdrücklich darauf hin, dass manche Extraktionsmethoden zusätzliche Lizenzen oder Nutzungsrechte erfordern ([Learn – Extract SAP data](https://learn.microsoft.com/azure/sap/workloads/extract-sap-data)).

## Die Kurzfassung

{: .highlight }
> 1. **Datasphere-Wege:** Ein **SAP-Datasphere-Replication-Flow** (Premium Outbound Integration) legt Anfangsbestand und Änderungen in ADLS Gen2 ab. Von dort übernimmt entweder **Fabric Mirroring** (schreibgeschützte Kopie) oder ein **Copy Job** (freies Ziel) die Daten. Ergänzend, etwa für einzelne ERP-Tabellen, gibt es die Connectoren **SAP Table, SAP HANA, SAP BW, BW Open Hub, OData** und den **Copy Job mit ABAP-Add-on** (Voll- und Watermark-Kopie).
> 2. **Inkrementell ist nicht CDC:** Watermark-Verfahren erkennen keine Löschungen. Echtes Delta liefern Datasphere Replication Flows, BW-Delta und ODP-basiertes CDC, das als SAP-CDC-Connector in **Azure Data Factory** dokumentiert ist, nicht als Fabric-Connector.
> 3. **SAP-Hinweis 3255746:** Ein SAP-Security-Patch kann ODP-RFC-Aufrufe von Drittclients blockieren, auch die des ADF-SAP-CDC-Connectors. Microsoft nennt Mirroring, ABAP-Add-on, BDC Connect und Partnerlösungen als nicht betroffene Alternativen. **SAP BDC Connect for Fabric** (Zero-Copy) ist angekündigt; Status vor dem Einsatz prüfen.
> 4. **Kosten entstehen** bei Fabric-Kapazitäten (CU), OneLake-Speicher, SAP-Outbound-Volumen, Netzwerk und Lizenzen. Bei Shortcuts zahlt die **lesende** Kapazität die Rechenleistung, die **speichernde** den Speicher.
> 5. **Günstigstes Reporting:** Berichte und Import-Modelle in Pro-Workspaces ohne Kapazität, Fabric-Kapazität klein halten und nur für Datenaufbereitung sowie wenige zentrale Direct-Lake-/Copilot-Modelle nutzen. F64 lohnt sich erst bei mehreren hundert reinen Lesern.
> 6. **Empfehlung für den Start:** eine gemeinsame, reservierte Kapazität für Zentrale und Standorte, Standorte als eigene **Domänen** mit eigenen Workspaces, eigene Kapazitäten nur dort, wo Isolation oder Kostenverrechnung wirklich nötig ist.
