---
title: 3. Musterarchitekturen
nav_order: 4
---

# 3. Musterarchitekturen: Zentrale plus zwei Standorte
{: .no_toc }

1. TOC
{:toc}

![Gesamtarchitektur als Poster](assets/architektur-poster.svg)

[Poster in voller Größe öffnen](assets/architektur-poster.svg){: .btn }

## Gemeinsamer Kern aller Varianten

- **SAP-Anbindung** zentral über SAP Datasphere (Weg A oder B, siehe [Kapitel 2](02-sap-anbindung.html)), später BDC Connect (Weg D).
- **Zentrale Workspaces** (Domäne *Zentrale Datenplattform*):
  - `ZEN-Bronze` – gespiegelte SAP-Daten und Rohdateien (Lakehouse oder Mirrored SAP).
  - `ZEN-Silber/Gold` – Lakehouse für Spark und **Warehouse** für die SQL-Modellierung, standortübergreifende Stammdaten und Kennzahlen.
  - `ZEN-Modelle` – zertifizierte semantische Modelle (Direct Lake) für Copilot.
- **Standort-Workspaces** (je Standort eine Domäne oder Unterdomäne):
  - `STx-Silber` – Lakehouse mit **Shortcuts** auf Gold/Silber der Zentrale plus eigene Standortdaten (MES, Excel, lokale Systeme).
  - Optional `STx-Warehouse` für standortspezifische Modelle.
- **Abteilungs-Workspaces** (Power BI): Berichte, die auf die zertifizierten Modelle zugreifen.
- **Dev / Test / Prod** je Kern-Workspace, verbunden über Git (Azure DevOps) und Deployment Pipelines (siehe [Kapitel 7](07-devops.html)).

## Variante 1 – Eine gemeinsame Kapazität (empfohlener Start)

| | |
|---|---|
| Aufbau | Eine reservierte F-Kapazität (zum Beispiel F32) für Zentrale und beide Standorte, Dev/Test auf einer kleinen Pay-as-you-go-Kapazität, die nachts pausiert |
| Stärken | Beste Auslastung durch gemeinsames Glätten (Smoothing) und Bursting, nur eine Reservierung, einfachste Verwaltung. Ab F64 brauchen reine Leser keine Pro-Lizenz. |
| Schwächen | Ein Standort mit schweren Abfragen kann die anderen ausbremsen (Throttling). Kostenverrechnung pro Standort nur über die Capacity Metrics App. |
| Passt, wenn | Beide Standorte ähnlich groß sind und die IT zentral organisiert ist |

## Variante 2 – Zentrale Kapazität plus eine Kapazität je Standort

| | |
|---|---|
| Aufbau | Zentrale F16/F32 für SAP-Ladung und Gold, dazu zwei kleinere Kapazitäten (F4 bis F8) für die Standorte |
| Stärken | Klare Kostentrennung je Standort, Lastisolierung, Standorte können ihre Kapazität skalieren oder pausieren |
| Schwächen | Drei Kapazitäten bedeuten mehr Leerlauf. Bei Shortcuts zahlt der **Standort** die Rechenleistung, wenn er Daten der Zentrale liest. Kleine SKUs throttlen schneller. Reservierungen müssen je Kapazität geplant werden. |
| Passt, wenn | Standorte eigene Budgets haben oder rechtlich getrennte Gesellschaften sind |

## Variante 3 – Hub and Spoke mit Lese-Kapazität für Power BI

| | |
|---|---|
| Aufbau | Eine Kapazität für Datenverarbeitung (Pipelines, Spark, Mirroring), eine zweite für semantische Modelle, Berichte und Copilot |
| Stärken | Schwere ETL-Läufe nachts bremsen die Berichte am Morgen nicht. Copilot-Last ist von der Datenaufbereitung getrennt. |
| Schwächen | Zwei Kapazitäten, Shortcut-Lesezugriffe gehen auf die Berichtskapazität |
| Passt, wenn | Viele Berichtsnutzer gleichzeitig arbeiten und ETL-Fenster lang sind |

Quellen: [Microsoft Learn – Fabric capacities, Smoothing und Throttling](https://learn.microsoft.com/fabric/enterprise/throttling), [Microsoft Learn – Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses), [Microsoft Learn – OneLake capacity consumption](https://learn.microsoft.com/fabric/onelake/onelake-capacity-consumption), [Microsoft Learn – Capacity Metrics App](https://learn.microsoft.com/fabric/enterprise/metrics-app).

## Wichtige Detailentscheidung: Abteilungs-Workspaces mit Pro

Die Idee „Abteilungen bauen eigene Power-BI-Workspaces und holen Kerndaten per Lake-Link“ hat eine Falle:

- Ein Workspace **ohne** Fabric-Kapazität (nur Pro, „Shared Capacity“) kann **keine Fabric-Items** wie Lakehouses oder Shortcuts enthalten und **kein Direct Lake** nutzen.
- Variante a: Abteilungen bauen **Berichte** in ihrem Pro-Workspace auf den **zertifizierten semantischen Modellen** der Zentrale oder des Standorts (Live-Verbindung). Das kostet keine eigene Kapazität. Die Abfragelast fällt auf der Kapazität an, in der das Modell liegt.
- Variante b: Abteilungs-Workspaces werden einer Kapazität zugeordnet. Dann sind Shortcuts, Direct Lake und Copilot möglich, aber die Kapazität muss mitwachsen.

Quellen: [Microsoft Learn – Direct Lake overview](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview), [Microsoft Learn – Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses).

{: .highlight }
> **Empfehlung:** Abteilungen arbeiten mit **Variante a** (Pro-Workspace, Live-Verbindung auf zertifizierte Modelle). Wer eigene Daten modellieren will, bekommt einen Workspace in der Standort-Kapazität.

## Eigene Daten-Apps mit Fabric Apps

Neben Berichten können Fachbereiche oder die IT mit **Fabric Apps** eigene datengetriebene Anwendungen direkt auf Fabric bauen, zum Beispiel eine Erfassungsmaske für Standortplanwerte, die zurück ins Warehouse schreibt.

- Grundlage ist das **Rayfin SDK**. Das **Datenmodell wird in TypeScript** mit Dekoratoren beschrieben, Fabric erzeugt daraus Datenbankschema (SQL-Datenbank in Fabric) und **GraphQL-Endpunkte**.
- Fabric stellt **APIs, serverseitige Funktionen, Dateispeicher in OneLake, Anmeldung per Fabric-SSO (Entra ID) und Hosting** bereit und übernimmt Netzwerk und Skalierung.
- Konnektoren: lesend auf den SQL-Analyseendpunkt eines Lakehouse, lesend und schreibend auf Warehouse oder SQL-Datenbank, Abfragen gegen semantische Modelle.
- Betrieb **auf einer Kapazität** (auch eine aktive Testkapazität reicht) oder in einem **Pro-Workspace ohne Kapazität**, dann mit den Grenzen von Power BI Pro.
- Bereitstellung über die Rayfin-CLI (`npm create @microsoft/rayfin@latest`, `npx rayfin up`). Nach der Bereitstellung funktioniert nur noch die Fabric-Anmeldung.

{: .note }
> Fabric Apps ist neu. Den aktuellen Status (Vorschau oder GA) und die Lizenzdetails vor dem Einsatz auf Microsoft Learn prüfen.

Quelle: [Microsoft Learn – What is Fabric Apps?](https://learn.microsoft.com/fabric/apps/overview).

## Bronze, Silber, Gold im Szenario

| Schicht | Wo | Wer pflegt | Wer liest |
|---|---|---|---|
| Bronze | Zentrale (Mirrored SAP / Lakehouse) | Zentrales Datenteam | Nur Datenteam |
| Silber zentral | Zentrale Lakehouse | Zentrales Datenteam | Standorte per Shortcut |
| Silber Standort | Standort-Lakehouse | Standort-Datenteam | Standort-Abteilungen |
| Gold | Zentrale Warehouse | Zentrales Datenteam | Alle, über semantische Modelle |
