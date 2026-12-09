# SAP-Daten in Microsoft Fabric integrieren – Lernunterlage (DP-700)

Zusatzmaterial zur DP-700-Schulung von Michael Lindner (MCT) für ein Big-Data-Projekt: Integrationswege, Architektur und Grenzen, wenn ein Unternehmen mit **SAP BW**, **SAP Datasphere** und zwei Standorten SAP-Daten in **Microsoft Fabric** analysieren will. SAP bleibt Quellsystem; abgelöst wird nur SAP BW als Reporting-Schicht.

**Online lesen:** https://mthitservice.github.io/202650/

![Architektur-Poster](docs/assets/architektur-poster.svg)

## Inhalt

| Kapitel | Thema |
|---|---|
| [1. Grundlagen](docs/01-grundlagen.md) | Tenant, Domäne, Workspace, Kapazität, OneLake, Medallion |
| [2. SAP-Anbindung](docs/02-sap-anbindung.md) | Vergleichsmatrix: Connectoren, ABAP-Add-on, Datasphere Outbound, Mirroring, ADF SAP CDC, BDC Connect; Snapshot, Watermark, CDC; Datenebenen; Lizenzhinweise |
| [3. Musterarchitekturen](docs/03-musterarchitektur.md) | Zentrale plus zwei Standorte, drei Kapazitätsvarianten |
| [4. Kosten](docs/04-kosten.md) | Kostenpunkte, Preislogik, Beispielrechnung, günstigstes Reporting |
| [5. Pro und Contra](docs/05-pro-contra.md) | Anbindungswege, Kapazitätsmodelle, Ablösung der BW-Reporting-Schicht |
| [6. Domänen](docs/06-domaenen.md) | Domänenarchitektur und Governance |
| [7. DevOps](docs/07-devops.md) | Git mit Azure DevOps, Deployment Pipelines, Massendaten |
| [8. Copilot](docs/08-copilot.md) | Voraussetzungen, Modellgestaltung, M365 Copilot, Data Agent, Demo |
| [9. Demo zum Nachbauen](docs/09-demo-nachbau.md) | Zentrale und zwei Standorte mit SAP-Testdaten in Fabric |
| [Poster](docs/poster.md) | Architektur-Poster als SVG und PNG |
| [Quellen](docs/quellen.md) | Alle Microsoft- und SAP-Quellen |

## Aufbau des Repositorys

```
docs/            GitHub-Pages-Seite (Jekyll, Theme „Just the Docs“)
docs/assets/     Poster und Grafiken (SVG, Poster zusätzlich als PNG)
tools/           Python-Skripte, die alle Grafiken erzeugen
```

## Hinweise

- Preise und Produktstatus haben den Stand **9. Dezember 2026**. Vor Entscheidungen bitte an den verlinkten Quellen prüfen.
- Alle Grafiken sind eigene Darstellungen. Microsoft, Fabric, Power BI, Azure, SAP und weitere Namen sind Marken ihrer Inhaber.

Zusatzmaterial zur **DP-700-Schulung** (Microsoft Fabric Data Engineer) von **Michael Lindner**, Microsoft Certified Trainer. Das Szenario beschreibt ein fiktives Musterunternehmen.
