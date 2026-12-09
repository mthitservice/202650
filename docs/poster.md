---
title: Architektur-Poster
nav_order: 11
---

# Architektur-Poster

Eigene Darstellung der Musterarchitektur: SAP-Landschaft in Azure, Integrationswege, Fabric-Tenant mit Zentrale und zwei Standorten, Nutzung, Lebenszyklus, Governance und die acht Kostenpunkte.

[SVG öffnen (verlustfrei skalierbar)](assets/architektur-poster.svg){: .btn .btn-primary .mr-2 }
[PNG herunterladen (4800 × 3400 px)](assets/architektur-poster.png){: .btn }

![Architektur-Poster: SAP-Daten in Microsoft Fabric](assets/architektur-poster.svg)

## Weitere Grafiken

| Grafik | Kapitel |
|---|---|
| [Fabric-Hierarchie](assets/fabric-hierarchie.svg) | [1. Grundlagen](01-grundlagen.html) |
| [SAP-Anbindungswege](assets/sap-anbindungswege.svg) | [2. SAP-Anbindung](02-sap-anbindung.html) |
| [Kostenpunkte](assets/kostenpunkte.svg) | [4. Kosten](04-kosten.html) |
| [Domänenarchitektur](assets/domaenen.svg) | [6. Domänen](06-domaenen.html) |
| [Staging und DevOps](assets/devops-staging.svg) | [7. DevOps](07-devops.html) |

## Drucken

Das SVG hat das Seitenverhältnis von DIN A (2400 × 1700). Für den Druck in A1 oder A0 das SVG direkt verwenden, es bleibt in jeder Größe scharf.

## Grafiken anpassen

Alle Grafiken entstehen aus `tools/build_svgs.py` (Python 3, keine Zusatzpakete):

```powershell
python tools/build_svgs.py
```

Die Symbole sind eigene, vereinfachte Zeichnungen in `tools/svgkit.py`, keine Original-Logos. Wer die offiziellen Symbole einsetzen möchte, findet sie unter [Azure architecture icons](https://learn.microsoft.com/azure/architecture/icons/).
