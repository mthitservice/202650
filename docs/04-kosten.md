---
title: 4. Kosten
nav_order: 5
---

# 4. Wo entstehen Kosten?
{: .no_toc }

1. TOC
{:toc}

![Kostenpunkte entlang des Datenflusses](assets/kostenpunkte.svg)

## Die Kostenstellen im Überblick

| # | Kostenpunkt | Wer zahlt | Abrechnung | Hebel zum Sparen |
|---|---|---|---|---|
| 1 | **SAP Datasphere Premium Outbound Integration** | SAP-Vertrag | Nach Datenvolumen (Blöcke) laut SAP-Preisliste | Nur benötigte Tabellen und Felder replizieren, Delta statt Voll |
| 2 | **SAP Business Data Cloud** (für BDC Connect) | SAP-Vertrag | Lizenz | Im Rahmen des SAP-Vertrags verhandeln |
| 3 | **ADLS-Gen2-Zwischenablage** (Wege 7 und 8) | Azure-Abo | Speicher + Transaktionen | Lebenszyklusregeln, alte Dateien löschen |
| 4 | **Fabric-Kapazität** | Azure-Abo | Pro Stunde je CU (Pay-as-you-go) oder Reservierung | Reservieren, Dev/Test pausieren, richtig dimensionieren |
| 5 | **OneLake-Speicher** | Kapazität, in der die Daten liegen | Pro GB und Monat | Mirroring-Freikontingent nutzen, Shortcuts statt Kopien, VACUUM |
| 6 | **Netzwerk / Gateway** | Azure-Abo | VM für Gateway, ggf. Datenausgang zwischen Regionen | SAP, ADLS und Fabric in **derselben Region** |
| 7 | **Power BI Pro / PPU** | Lizenz je Person | Monatlich | Gegen F64 mit kostenlosen Lesern abwägen (siehe unten) |
| 8 | **Copilot** | Kapazität | CU-Verbrauch | Eigene Kapazität für Copilot (Fabric Copilot Capacity) |

## Fabric-Kapazität: Preislogik

- Abgerechnet wird pro **Capacity Unit (CU) und Stunde**. Eine F2 hat 2 CU, eine F64 hat 64 CU.
- **Pay-as-you-go**: sekundengenau, Kapazität kann **pausiert** werden, dann fällt keine Rechenleistung an (Speicher schon).
- **Reservierung** für ein oder drei Jahre spart laut Microsoft rund **41 %**, läuft aber auch bei Nichtnutzung weiter.
- **Überschreitungen** (Overage) werden zum Pay-as-you-go-Preis berechnet.
- Ab **F64** dürfen Nutzer mit kostenloser Lizenz Power-BI-Inhalte ansehen. Unter F64 braucht jeder Leser Pro oder PPU. Wer ohnehin alle Nutzer mit Pro ausstattet, braucht **F64 aus Lizenzsicht nicht**.

Quellen: [Azure – Microsoft Fabric pricing](https://azure.microsoft.com/pricing/details/microsoft-fabric/), [Microsoft Learn – Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses), [Microsoft Learn – Pause and resume capacity](https://learn.microsoft.com/fabric/enterprise/pause-resume), [Microsoft Learn – Fabric capacity estimator](https://learn.microsoft.com/fabric/enterprise/fabric-sku-estimator).

### Beispielrechnung (Größenordnung)

{: .warning }
> Die Werte sind **US-Listenpreise** als Rechenbeispiel (rund 0,18 USD je CU-Stunde Pay-as-you-go). Preise in **West Europe / Germany West Central** und in EUR weichen ab. Für Angebote immer den [Azure-Preisrechner](https://azure.microsoft.com/pricing/calculator/) mit eigenem Vertrag nutzen.

| Kapazität | CU | Pay-as-you-go je Monat (730 h) | Reserviert (≈ −41 %) |
|---|---|---|---|
| F2 | 2 | ≈ 263 USD | ≈ 156 USD |
| F4 | 4 | ≈ 526 USD | ≈ 313 USD |
| F8 | 8 | ≈ 1.051 USD | ≈ 625 USD |
| F16 | 16 | ≈ 2.102 USD | ≈ 1.251 USD |
| F32 | 32 | ≈ 4.205 USD | ≈ 2.501 USD |
| F64 | 64 | ≈ 8.410 USD | ≈ 5.003 USD |

**Rechenbeispiel Variante 1 gegen Variante 2:**

| | Variante 1 | Variante 2 |
|---|---|---|
| Produktion | 1 × F32 reserviert ≈ 2.501 USD | 1 × F16 reserviert ≈ 1.251 USD + 2 × F8 reserviert ≈ 1.251 USD |
| Dev/Test | 1 × F8 PAYG, 10 h an 21 Tagen ≈ 302 USD | gleich |
| **Summe** | **≈ 2.803 USD** | **≈ 2.804 USD** |
| Spitzenlast je Standort | bis 32 CU gemeinsam | nur 8 CU, danach Throttling |

Die Summe ist fast gleich. Der Unterschied liegt in der **Spitzenlast**: In Variante 1 kann jeder Standort kurzfristig die ganze F32 nutzen, in Variante 2 ist ein Standort auf F8 begrenzt. Dafür gibt Variante 2 jedem Standort ein eigenes Budget.

## OneLake und Mirroring

- OneLake-Speicher wird pro GB und Monat abgerechnet, zusätzlich gibt es Kosten für BCDR-Speicher und Soft-Delete.
- **Mirroring**: Replikations-Compute ist kostenlos, und je CU der Kapazität gibt es **1 TB freien Mirroring-Speicher** (eine F64 also 64 TB). Darüber hinaus normaler OneLake-Preis.
- **Shortcuts** kopieren nichts, also kein zusätzlicher Speicher. Die Lesekosten trägt die Kapazität des lesenden Workspace.

Quellen: [Microsoft Learn – OneLake compute and storage consumption](https://learn.microsoft.com/fabric/onelake/onelake-consumption), [Microsoft Learn – Mirroring overview, Kosten](https://learn.microsoft.com/fabric/mirroring/overview), [Microsoft Learn – OneLake capacity consumption](https://learn.microsoft.com/fabric/onelake/onelake-capacity-consumption).

## Versteckte Kosten, die gern vergessen werden

1. **Leerlauf kleiner Kapazitäten**: Zwei Standort-Kapazitäten, die tagsüber nur zu 20 % ausgelastet sind, kosten mehr als eine gemeinsame.
2. **Doppelte Datenhaltung**: Wer Gold in jeden Standort **kopiert** statt verknüpft, zahlt Speicher und Ladezeit mehrfach.
3. **Hintergrundaktualisierungen** von Import-Modellen laufen auf der Kapazität. Direct Lake spart diese Last weitgehend.
4. **SAP-Outbound-Volumen** wächst mit jedem zusätzlichen Feld. Daher Felder bewusst wählen.
5. **Region**: SAP-System, ADLS-Zwischenablage und Fabric-Kapazität in unterschiedlichen Regionen bedeuten Datenausgangsgebühren und Latenz.
6. **Parallelbetrieb**: Solange BW und Fabric parallel laufen, zahlt man beide.

## Günstigste Lösung fürs Reporting
{: #reporting }

Für das Reporting entscheiden drei Fragen über die Kosten: **Welche Lizenz brauchen die Leser?** **Auf welcher Kapazität rechnet das semantische Modell?** **Welcher Speichermodus (Import oder Direct Lake)?**

| Option | Aufbau | Kosten | Grenzen |
|---|---|---|---|
| **R1 – Pro-Workspace mit Import-Modell** | Modell und Berichte in einem Workspace **ohne** Kapazität. Das Modell importiert aus dem Gold-Warehouse bzw. dem SQL-Endpunkt. | Nur **Power BI Pro je Nutzer**. Abfragen laufen auf der gemeinsamen Microsoft-Kapazität. Die Aktualisierung liest einmal aus Fabric und kostet dort wenig CU. | Modell max. **1 GB**, max. **8 Aktualisierungen pro Tag**, kein Direct Lake, kein Copilot |
| **R2 – Modell auf Fabric-Kapazität (Direct Lake)** | Modell in einem Workspace auf F-Kapazität, liest direkt die Delta-Tabellen. Leser haben Pro. | Pro je Nutzer **plus** Kapazität, die alle Berichtsabfragen trägt | Leitplanken je SKU (Modellgröße, Speicher) beachten, Kapazität muss mit der Nutzerzahl wachsen |
| **R3 – F64 oder größer mit kostenlosen Lesern** | Inhalte auf F64+, Leser ohne Pro | F64 reserviert ≈ 5.003 USD/Monat (US-Liste), Ersteller brauchen weiter Pro | Lohnt erst bei vielen reinen Lesern |

**Faustregel Break-even für R3:** F64 reserviert ≈ 5.003 USD geteilt durch Power BI Pro ≈ 14 USD je Nutzer und Monat ergibt rund **360 reine Leser**. Darunter ist Pro für alle günstiger, darüber kann F64 günstiger sein (US-Listenpreise, mit eigenem Vertrag nachrechnen).

{: .highlight }
> **Empfehlung (günstigste Kombination):**
> 1. **Standard-Reporting der Abteilungen nach R1**: Import-Modelle in Pro-Workspaces auf Basis der zertifizierten Gold-Tabellen. Das kostet außer Pro keine Rechenleistung.
> 2. **Fabric-Kapazität klein halten** (zum Beispiel F8 bis F16 reserviert) und nur für SAP-Ladung, Silber/Gold und wenige zentrale Modelle nutzen.
> 3. **Copilot und Direct Lake gezielt (R2)** nur für die zentralen, großen oder KI-relevanten Modelle. Copilot braucht einen Workspace auf mindestens F2.
> 4. **R3 erst prüfen**, wenn die Zahl reiner Leser deutlich über dem Break-even liegt.

**Weitere Lizenzpunkte rund ums Reporting:**

- **Microsoft 365 Copilot** kann semantische Modelle abfragen. In der Microsoft-365-Copilot-App braucht jeder Nutzer eine **Microsoft-365-Copilot-Lizenz (Premium)**. Über die Copilot-Einstiegspunkte in Power BI und Fabric genügen einfachere Lizenzen, dann zählt der Verbrauch auf die Kapazität ([Learn – Fabric IQ in M365 Copilot](https://learn.microsoft.com/fabric/iq/connectors/microsoft-365-copilot-overview)).
- **Fabric Apps** laufen entweder auf einer Kapazität (verbrauchen CU) oder in einem **Pro-Workspace ohne Kapazität** ([Learn – Fabric Apps](https://learn.microsoft.com/fabric/apps/overview)). Für einfache Erfassungs- oder Auskunfts-Apps ist der Pro-Weg die günstigste Variante.

Quellen: [Microsoft Learn – Power BI service features by license type](https://learn.microsoft.com/power-bi/fundamentals/service-features-license-type), [Microsoft Learn – Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses), [Microsoft Learn – Direct Lake overview](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview), [Microsoft Learn – Copilot in Power BI](https://learn.microsoft.com/power-bi/create-reports/copilot-introduction), [Microsoft – Power BI pricing](https://www.microsoft.com/microsoft-fabric/features/power-bi/pricing), [Azure – Microsoft Fabric pricing](https://azure.microsoft.com/pricing/details/microsoft-fabric/).
