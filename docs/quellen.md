---
title: Quellenverzeichnis
nav_order: 20
---

# Quellenverzeichnis
{: .no_toc }

{: .important }
> **Von dieser Website geprüft am: 09.12.2026.** Alle Links wurden an diesem Tag automatisiert auf HTTP-Status und Weiterleitungen getestet (Skript [`tools/linkcheck.py`](https://github.com/mthitservice/202650/blob/main/tools/linkcheck.py)); Seiten, die automatisierte Abrufe blockieren, wurden im Browser geprüft. Der **Dokumentationsstand** ist bei Microsoft Learn das auf der Seite angezeigte Datum „Last updated on“, bei Blogs das Veröffentlichungsdatum.

1. TOC
{:toc}

## Quellenhierarchie

1. Microsoft Learn und SAP Help Portal (Primärquellen)
2. Offizielle SAP-Lerninhalte und SAP Architecture Center
3. SAP Notes und offizielle Produktmitteilungen
4. Hersteller- bzw. zertifizierte Partnerdokumentation
5. Fachblogs nur als ergänzende Praxisquelle

Blogs tragen in dieser Unterlage keine zentrale technische Aussage allein, wenn eine offizielle Produktdokumentation verfügbar ist.

## SAP-Integration (Kapitel 2)

Je Eintrag: Herausgeber · Thema · Dokumentationsstand · belegte Aussage · Quellentyp · Status.

### Extract SAP data (SAP-Datenquellen und Extraktionsoptionen)
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/azure/sap/workloads/extract-sap-data>
- **Thema:** SAP-Extraktion nach Fabric · **Dokumentationsstand:** 31.07.2025 · **Geprüft am:** 09.12.2026
- **Belegt:** Datenebenen (Tabellen, CDS/Extraktoren, BW-Objekte, BW-Queries), Connector-Übersicht, SAP CDC als ADF-Datenfluss, Lizenzhinweis, Partnerlösungen
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Copy job for SAP via ABAP Add-On
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/data-factory/copy-job-tutorial-sap-abap>
- **Thema:** Fabric Data Factory, SAP-Extraktion · **Dokumentationsstand:** 24.11.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Unterstützte SAP-Versionen und Objekte, Voll- und Watermark-Kopie, Gateway, .NET Connector, Transporte, RFC/HTTPS, Zeitlimits 12 h/24 h, kein Message Server
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Copy job: SAP via SAP Datasphere Outbound
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/data-factory/copy-job-tutorial-sap-datasphere>
- **Thema:** Fabric Copy Job, CDC · **Dokumentationsstand:** 22.05.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Zweistufiger Ablauf, Staging in ADLS Gen2/S3/GCS, Insert/Update/Delete, unterstützte Quellen, Premium Outbound Integration
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Mirroring for SAP
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/mirroring/sap>
- **Thema:** Fabric Mirroring · **Dokumentationsstand:** 27.06.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Zweistufiger Prozess über Datasphere und ADLS Gen2, schreibgeschützter SQL-Endpunkt, Kosten (Replikation frei, Speicher bis Grenze frei)
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Tutorial: Mirroring SAP via SAP Datasphere
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/mirroring/sap-datasphere-tutorial>
- **Thema:** Fabric Mirroring · **Dokumentationsstand:** 26.02.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Einrichtung Replication Flow, Parquet, Group Delta = None, Load Type
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Limitations of mirroring for SAP
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/mirroring/sap-limitations>
- **Thema:** Fabric Mirroring · **Dokumentationsstand:** 26.02.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Aktuelle Einschränkungen, Objektauswahl über Replication Flow, Regionen
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Mirroring overview
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/mirroring/overview>
- **Thema:** Fabric Mirroring · **Dokumentationsstand:** 19.11.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Mirroring-Konzept, Kostenmodell
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Overview and architecture of the SAP CDC capabilities
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/azure/data-factory/sap-change-data-capture-introduction-architecture>
- **Thema:** Azure Data Factory, ODP · **Dokumentationsstand:** 27.05.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Watermark vs. CDC, ODP-Delta, SAP-Hinweis 3255746 (Security-Patch), nicht betroffene Alternativen, Status Mirroring (GA) und ABAP-Add-on
- **Quellentyp:** Primärquelle · **Status:** aktuell

### SAP CDC connector in Azure Data Factory
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/azure/data-factory/connector-sap-change-data-capture>
- **Thema:** Azure Data Factory · **Dokumentationsstand:** 13.02.2025 · **Geprüft am:** 09.12.2026
- **Belegt:** Lademodi des SAP-CDC-Connectors (voll, inkrementell)
- **Quellentyp:** Primärquelle · **Status:** aktuell

### SAP connectors overview (Azure Data Factory)
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/azure/data-factory/industry-sap-connectors>
- **Thema:** Azure Data Factory · **Dokumentationsstand:** 25.03.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Versionsunterstützung, BW Open Hub ohne BW/4HANA, SAP CDC für ODP-fähige Releases
- **Quellentyp:** Primärquelle · **Status:** aktuell

### SAP Table Application Server connector overview
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/data-factory/connector-sap-table-application-server-overview>
- **Thema:** Fabric-Connector · **Dokumentationsstand:** 02.06.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Pipeline und Copy Job (voll, inkrementell), Gateway, Basic
- **Quellentyp:** Primärquelle · **Status:** aktuell

### SAP HANA connector overview
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/data-factory/connector-sap-hana-overview>
- **Thema:** Fabric-Connector · **Dokumentationsstand:** 25.06.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Dataflow Gen2, Pipeline, Copy Job (voll, inkrementell), Basic/Windows
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Set up your SAP BW Application Server connection
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/data-factory/connector-sap-bw-application-server>
- **Thema:** Fabric-Connector · **Dokumentationsstand:** 08.10.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Unterstützte Versionen BW 7.3, 7.5, BW/4HANA 2.0; Dataflow Gen2
- **Quellentyp:** Primärquelle · **Status:** aktuell

### SAP BW Open Hub Application Server connector overview
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/data-factory/connector-sap-bw-open-hub-application-server-overview>
- **Thema:** Fabric-Connector · **Dokumentationsstand:** 22.05.2026 · **Geprüft am:** 09.12.2026
- **Belegt:** Pipeline, Copy Job nur Volllast, Gateway, Basic
- **Quellentyp:** Primärquelle · **Status:** aktuell

### OData connector overview
{: .no_toc }

- **Herausgeber:** Microsoft · **Link:** <https://learn.microsoft.com/fabric/data-factory/connector-odata-overview>
- **Thema:** Fabric-Connector · **Dokumentationsstand:** 19.11.2025 · **Geprüft am:** 09.12.2026
- **Belegt:** Authentifizierung je Komponente (Anonymous, Basic, Organizational Account), Copy Job nur Volllast
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Consume Data in Power BI and Other Clients, Tools, and Apps via an OData Service
{: .no_toc }

- **Herausgeber:** SAP (SAP Help Portal) · **Link:** <https://help.sap.com/docs/SAP_DATASPHERE/c8a54ee704e94e15926551293243fd1d/add771abf6f54c9d8de4c7e470a0e6f0.html>
- **Thema:** SAP Datasphere, OData · **Dokumentationsstand:** nicht angegeben · **Geprüft am:** 09.12.2026
- **Belegt:** OData-Nutzung durch Drittclients mit OAuth-Client, dreibeiniger OAuth-2.0-Flow
- **Quellentyp:** Primärquelle · **Status:** aktuell

### Create an OAuth2.0 Client with an Interactive Usage Purpose
{: .no_toc }

- **Herausgeber:** SAP (SAP Help Portal) · **Link:** <https://help.sap.com/docs/SAP_DATASPHERE/9f804b8efa8043539289f42f372c4862/db71f7e867ca46889dc1ae33b1f75f19.html>
- **Thema:** SAP Datasphere, Sicherheit · **Dokumentationsstand:** nicht angegeben · **Geprüft am:** 09.12.2026
- **Belegt:** OAuth-Client für interaktive Nutzung (Authorization Code)
- **Quellentyp:** Primärquelle · **Status:** aktuell

### SAP-Hinweis 3255746 – Unpermitted usage of ODP Data Replication APIs
{: .no_toc }

- **Herausgeber:** SAP (SAP for Me, Login nötig) · **Link:** <https://me.sap.com/notes/3255746>
- **Thema:** ODP, Lizenz · **Dokumentationsstand:** laut SAP for Me · **Geprüft am:** 09.12.2026
- **Belegt:** Grundlage der ODP-RFC-Einschränkung; Inhalt hier nur über Microsoft Learn wiedergegeben
- **Quellentyp:** SAP Note · **Status:** vor Einsatz prüfen

### SAP BDC Connect for Microsoft Fabric (Pressemitteilung)
{: .no_toc }

- **Herausgeber:** SAP News · **Link:** <https://news.sap.com/2025/11/sap-bdc-connect-for-microsoft-fabric-business-insights-ai-innovation/>
- **Thema:** SAP Business Data Cloud · **Dokumentationsstand:** 18.11.2025 · **Geprüft am:** 09.12.2026
- **Belegt:** Ankündigung Zero-Copy, bidirektional, GA-Planung
- **Quellentyp:** Produktmitteilung · **Status:** angekündigt, GA-Status prüfen

### SAP and Microsoft accelerate business insights and AI innovation with SAP BDC Connect for Microsoft Fabric
{: .no_toc }

- **Herausgeber:** Microsoft (Fabric Updates Blog) · **Link:** <https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/sap-and-microsoft-accelerate-business-insights-and-ai-innovation-with-sap-busine/5172482>
- **Thema:** SAP Business Data Cloud · **Dokumentationsstand:** 18.11.2025 · **Geprüft am:** 09.12.2026
- **Belegt:** Gemeinsame Ankündigung, Delta Sharing
- **Quellentyp:** Produktmitteilung · **Status:** angekündigt

### Advancing SAP Connectivity in Microsoft Fabric
{: .no_toc }

- **Herausgeber:** Microsoft (Fabric Updates Blog) · **Link:** <https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/advancing-sap-connectivity-in-microsoft-fabric/5161119>
- **Thema:** SAP-Konnektivität · **Dokumentationsstand:** 19.11.2025 · **Geprüft am:** 09.12.2026
- **Belegt:** Überblick über die SAP-Wege (ergänzend)
- **Quellentyp:** Herstellerblog · **Status:** ergänzend

### What's new with SAP connectivity in Microsoft Fabric – July 2025
{: .no_toc }

- **Herausgeber:** Microsoft (Fabric Updates Blog) · **Link:** <https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/whats-new-with-sap-connectivity-in-microsoft-fabric---july-2025/5172690>
- **Thema:** SAP-Konnektivität · **Dokumentationsstand:** 10.07.2025 · **Geprüft am:** 09.12.2026
- **Belegt:** Empfehlung generischer OData-Connector für OData-Szenarien (ergänzend)
- **Quellentyp:** Herstellerblog · **Status:** ergänzend

### Azure data integration with SAP Datasphere
{: .no_toc }

- **Herausgeber:** SAP (SAP Architecture Center) · **Link:** <https://architecture.learning.sap.com/docs/ref-arch/9ce2bd>
- **Thema:** Referenzarchitektur · **Dokumentationsstand:** archiviert · **Geprüft am:** 09.12.2026
- **Belegt:** Föderation Datasphere ↔ Fabric/Azure
- **Quellentyp:** offizielle SAP-Lerninhalte · **Status:** archiviert

### Explore your hyperscaler data with SAP Business Data Cloud
{: .no_toc }

- **Herausgeber:** SAP (SAP Architecture Center) · **Link:** <https://architecture.learning.sap.com/docs/ref-arch/b27373>
- **Thema:** Referenzarchitektur · **Dokumentationsstand:** nicht angegeben · **Geprüft am:** 09.12.2026
- **Belegt:** BDC-Einbindung von Hyperscaler-Daten
- **Quellentyp:** offizielle SAP-Lerninhalte · **Status:** aktuell

### Open data ecosystem (SAP Business Data Cloud)
{: .no_toc }

- **Herausgeber:** SAP · **Link:** <https://www.sap.com/products/data-cloud/open-data-ecosystem.html>
- **Thema:** SAP Business Data Cloud · **Dokumentationsstand:** nicht angegeben · **Geprüft am:** 09.12.2026
- **Belegt:** Partner-Ökosystem der BDC
- **Quellentyp:** Produktseite · **Status:** aktuell

### sap-bdc-explore-hyperscaler-data: Fabric-Integration
{: .no_toc }

- **Herausgeber:** SAP (GitHub, archiviert) · **Link:** <https://github.com/SAP-archive/sap-bdc-explore-hyperscaler-data/blob/main/Azure/fabric-integration.md>
- **Thema:** Beispielcode · **Dokumentationsstand:** archiviert · **Geprüft am:** 09.12.2026
- **Belegt:** Beispiel zur Fabric-Integration
- **Quellentyp:** Beispielrepository · **Status:** archiviert

### SAP Note 3255746: ODP-RFC deadline 2026
{: .no_toc }

- **Herausgeber:** SAPinsider (Fachpresse) · **Link:** <https://sapinsider.org/blogs/sap-note-3255746-odp-rfc-deadline-2026/>
- **Thema:** ODP · **Dokumentationsstand:** nicht angegeben · **Geprüft am:** 09.12.2026
- **Belegt:** Einordnung des Hinweises (nur ergänzend)
- **Quellentyp:** Fachpresse · **Status:** ergänzend


## Plattform, Kosten und Lizenzen (Kapitel 1, 3, 4)

Geprüft am 09.12.2026. Quellentyp: Primärquelle, sofern nicht anders angegeben.

| Titel | Herausgeber | Dokumentationsstand | Belegt |
|---|---|---|---|
| [Microsoft Fabric pricing](https://azure.microsoft.com/pricing/details/microsoft-fabric/) | Microsoft (Azure) | laufend | Preise je CU und Speicher, Reservierung |
| [Azure-Preisrechner](https://azure.microsoft.com/pricing/calculator/) | Microsoft (Azure) | laufend | Kostenschätzung |
| [Power BI pricing](https://www.microsoft.com/microsoft-fabric/features/power-bi/pricing) | Microsoft | laufend | Pro-/PPU-Preise |
| [Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses) | Microsoft Learn | 05.08.2026 | Kapazitäts-SKUs, F64-Grenze für Leser ohne Pro |
| [Power BI service features by license type](https://learn.microsoft.com/power-bi/fundamentals/service-features-license-type) | Microsoft Learn | 17.11.2026 | Funktionen je Lizenz |
| [Fabric capacity estimator](https://learn.microsoft.com/fabric/enterprise/fabric-sku-estimator) | Microsoft Learn | 19.05.2025 | Kapazitätsschätzung |
| [Throttling](https://learn.microsoft.com/fabric/enterprise/throttling) | Microsoft Learn | 14.08.2026 | Smoothing und Drosselung |
| [Pause and resume capacity](https://learn.microsoft.com/fabric/enterprise/pause-resume) | Microsoft Learn | 20.04.2026 | Kapazität pausieren |
| [Capacity Metrics App](https://learn.microsoft.com/fabric/enterprise/metrics-app) | Microsoft Learn | 20.11.2026 | CU-Verbrauch überwachen |
| [OneLake overview](https://learn.microsoft.com/fabric/onelake/onelake-overview) | Microsoft Learn | 23.08.2026 | OneLake, Shortcuts |
| [OneLake compute and storage consumption](https://learn.microsoft.com/fabric/onelake/onelake-consumption) | Microsoft Learn | 20.11.2026 | Speicher- und Transaktionskosten |
| [Fabric capacity and OneLake consumption](https://learn.microsoft.com/fabric/onelake/onelake-capacity-consumption) | Microsoft Learn | 18.09.2026 | Shortcut-Regel (lesende Kapazität zahlt Compute) |
| [Use OneLake shortcuts to access data across capacities](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/use-onelake-shortcuts-to-access-data-across-capacities-even-when-the-producing-c/5173055) | Microsoft (Fabric Updates Blog) | 22.10.2024 | Shortcuts bei pausierter Kapazität (ergänzend) |
| [Medallion lakehouse architecture](https://learn.microsoft.com/fabric/onelake/onelake-medallion-lakehouse-architecture) | Microsoft Learn | 17.07.2026 | Bronze, Silber, Gold |
| [Decision guide: data store](https://learn.microsoft.com/fabric/fundamentals/decision-guide-data-store) | Microsoft Learn | 16.09.2026 | Lakehouse vs. Warehouse |
| [Direct Lake overview](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview) | Microsoft Learn | 18.09.2026 | Direct Lake |
| [Workspaces](https://learn.microsoft.com/fabric/fundamentals/workspaces) | Microsoft Learn | 18.11.2026 | Workspaces |
| [What is Fabric Apps?](https://learn.microsoft.com/fabric/apps/overview) | Microsoft Learn | 19.11.2026 | Fabric Apps |

## Governance und Domänen (Kapitel 6)

Geprüft am 09.12.2026. Quellentyp: Primärquelle, sofern nicht anders angegeben.

| Titel | Herausgeber | Dokumentationsstand | Belegt |
|---|---|---|---|
| [Fabric domains](https://learn.microsoft.com/fabric/governance/domains) | Microsoft Learn | 01.05.2025 | Domänen und Subdomänen |
| [Domains best practices](https://learn.microsoft.com/fabric/governance/domains-best-practices) | Microsoft Learn | 16.10.2024 | Domänenschnitt |
| [Delegate settings](https://learn.microsoft.com/fabric/admin/delegate-settings) | Microsoft Learn | 21.04.2024 | Delegierte Einstellungen |
| [Easily implement data mesh architecture with domains in Fabric](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/easily-implement-data-mesh-architecture-with-domains-in-fabric/5172019) | Microsoft (Fabric Updates Blog) | 12.02.2024 | Data Mesh (ergänzend) |
| [Workspace roles](https://learn.microsoft.com/fabric/fundamentals/roles-workspaces) | Microsoft Learn | 18.08.2026 | Rollen |
| [OneLake security](https://learn.microsoft.com/fabric/onelake/security/get-started-security) | Microsoft Learn | 01.09.2026 | Datenzugriffsrollen |
| [Endorsement](https://learn.microsoft.com/fabric/governance/endorsement-overview) | Microsoft Learn | 11.07.2024 | Zertifizierung |
| [Microsoft Purview in Fabric](https://learn.microsoft.com/fabric/governance/microsoft-purview-fabric) | Microsoft Learn | 29.09.2026 | Purview |

## Staging, Git und Azure DevOps (Kapitel 7)

Geprüft am 09.12.2026. Quellentyp: Primärquelle, sofern nicht anders angegeben.

| Titel | Herausgeber | Dokumentationsstand | Belegt |
|---|---|---|---|
| [Introduction to Git integration](https://learn.microsoft.com/fabric/cicd/git-integration/intro-to-git-integration) | Microsoft Learn | 09.12.2026 | Git mit Azure DevOps |
| [Get started with Git integration](https://learn.microsoft.com/fabric/cicd/git-integration/git-get-started) | Microsoft Learn | 01.09.2026 | Einrichtung |
| [Deployment pipelines overview](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines) | Microsoft Learn | 09.12.2026 | Dev/Test/Prod |
| [CI/CD workflow options](https://learn.microsoft.com/fabric/cicd/manage-deployment) | Microsoft Learn | 19.10.2026 | Branching-Optionen |
| [Get started with deployment pipelines](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/get-started-with-deployment-pipelines) | Microsoft Learn | 15.12.2025 | Pipeline anlegen, Phasen zuweisen (Praxisteil) |
| [Create deployment rules](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/create-rules) | Microsoft Learn | 01.09.2026 | Bereitstellungsregeln, z. B. Standard-Lakehouse (Praxisteil) |
| [Automate deployment pipelines](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/pipeline-automation) | Microsoft Learn | 01.09.2026 | REST-API, Automatisierung |
| [microsoft/fabric-cicd](https://github.com/microsoft/fabric-cicd) | Microsoft (GitHub) | laufend | Bereitstellung per Python-Bibliothek |
| [Delta optimization and V-Order](https://learn.microsoft.com/fabric/data-engineering/delta-optimization-and-v-order) | Microsoft Learn | 04.08.2026 | Massendaten, V-Order |
| [Lakehouse table maintenance](https://learn.microsoft.com/fabric/data-engineering/lakehouse-table-maintenance) | Microsoft Learn | 04.08.2026 | OPTIMIZE, VACUUM |

## Copilot und semantische Modelle (Kapitel 8)

Geprüft am 09.12.2026. Quellentyp: Primärquelle, sofern nicht anders angegeben.

| Titel | Herausgeber | Dokumentationsstand | Belegt |
|---|---|---|---|
| [Copilot in Power BI introduction](https://learn.microsoft.com/power-bi/create-reports/copilot-introduction) | Microsoft Learn | 17.11.2026 | Copilot-Voraussetzungen |
| [Enable Copilot in Power BI](https://learn.microsoft.com/power-bi/create-reports/copilot-enable-power-bi) | Microsoft Learn | 26.05.2026 | Aktivierung |
| [Enable Copilot in Fabric](https://learn.microsoft.com/fabric/fundamentals/copilot-enable-fabric) | Microsoft Learn | 29.09.2026 | Tenant-Einstellungen, Regionen |
| [Fabric Copilot capacity](https://learn.microsoft.com/fabric/enterprise/fabric-copilot-capacity) | Microsoft Learn | 20.10.2026 | Copilot-Kapazität |
| [Optimize semantic model for Copilot](https://learn.microsoft.com/power-bi/create-reports/copilot-evaluate-data) | Microsoft Learn | 29.09.2026 | Modellvorbereitung |
| [Copilot in Fabric overview](https://learn.microsoft.com/fabric/fundamentals/copilot-fabric-overview) | Microsoft Learn | 04.09.2026 | Überblick, F2+ |
| [Copilot in Fabric Data Warehouse](https://learn.microsoft.com/fabric/data-warehouse/copilot) | Microsoft Learn | 02.09.2026 | Warehouse |
| [Copilot in notebooks](https://learn.microsoft.com/fabric/data-engineering/copilot-notebooks-overview) | Microsoft Learn | 29.09.2026 | Notebooks |
| [Prepare your data for AI](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai) | Microsoft Learn | 30.05.2026 | AI-Daten-Schema, Anweisungen |
| [Verified answers](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai-verified-answers) | Microsoft Learn | 10.09.2026 | Verifizierte Antworten |
| [Create reports with Copilot](https://learn.microsoft.com/power-bi/create-reports/copilot-create-reports) | Microsoft Learn | 09.07.2026 | Berichtserstellung |
| [Standalone Copilot in Power BI](https://learn.microsoft.com/power-bi/explore-reports/copilot-chat-with-data-standalone) | Microsoft Learn | 09.12.2026 | Chat mit Daten |
| [Fabric data agent](https://learn.microsoft.com/fabric/data-science/concept-data-agent) | Microsoft Learn | 11.05.2026 | Data Agent |
| [Fabric IQ in Microsoft 365 Copilot Chat](https://learn.microsoft.com/fabric/iq/connectors/microsoft-365-copilot-overview) | Microsoft Learn | 23.09.2026 | M365 Copilot, RLS/OLS, Lizenzen |
| [Data agent in Microsoft Copilot](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-365-copilot) | Microsoft Learn | 26.10.2026 | Publish to Agent Store |

## Weitere Lektüre (Drittanbieter, nicht normativ)

| Titel | Herausgeber | Belegt |
|---|---|---|
| [What is Microsoft Fabric Workspace](https://www.hexaviewtech.com/blog/what-is-microsoft-fabric-workspace) | Hexaview (Drittanbieter) | nichts Zentrales; nur Lesetipp |

## Hinweis zu Grafiken und Marken

Alle Grafiken in diesem Repository sind eigene Darstellungen. Microsoft, Fabric, Power BI, Azure, SAP, SAP HANA, SAP BW und SAP Datasphere sind Marken der jeweiligen Inhaber. Wer die offiziellen Symbole einsetzen möchte, findet sie bei Microsoft unter [Azure architecture icons](https://learn.microsoft.com/azure/architecture/icons/) (Nutzungsbedingungen beachten).
