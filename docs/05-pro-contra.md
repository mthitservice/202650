---
title: 5. Pro und Contra
nav_order: 6
---

# 5. Pro und Contra
{: .no_toc }

1. TOC
{:toc}

## SAP-Anbindungswege

| Weg | Pro | Contra |
|---|---|---|
| **8 – Mirroring for SAP** (über Datasphere) | Von Microsoft und SAP dokumentiert, Delta inklusive Löschungen, Replikations-Compute kostenlos, Mirroring-Speicher bis zur Grenze frei, wenig Code | Datasphere Premium Outbound Integration nötig, Staging über ADLS Gen2, Ergebnis schreibgeschützt, Objektauswahl nur im Replication Flow |
| **7 – Datasphere Outbound + Copy Job** | Frei wählbares Ziel (auch Warehouse), Zeitplan steuerbar, Insert/Update/Delete | Copy Job verbraucht CU, sonst Voraussetzungen wie Weg 8 |
| **6 – ABAP-Add-on (Copy Job)** | Kein Datasphere nötig, liest Tabellen und CDS-Views direkt im SAP-System, Pool- und Clustertabellen, nicht von ODP-RFC abhängig | Nur Watermark (keine Löschungen), SAP-Transporte, Gateway mit .NET Connector, RFC und HTTPS-Freigaben, ab NetWeaver 7.50, Zeitlimits 12 h/24 h, kein Message Server |
| **1–5 – Klassische Connectoren** (SAP Table, HANA, BW, Open Hub, OData) | Schnell eingerichtet, BW-Connector und Open Hub nutzen vorhandene BW-Logik | Überwiegend Snapshot oder Watermark, Gateway nötig, Last auf dem SAP-System, Open Hub ohne BW/4HANA, OData mit Authentifizierungsgrenzen |
| **9 – SAP CDC in Azure Data Factory** | Echtes ODP-Delta mit Löschungen, bewährt | Kein Fabric-Connector, zusätzlicher ADF-Betrieb, SAP-Hinweis 3255746 kann Zugriffe blockieren, Lizenz prüfen |
| **10 – BDC Connect** | Zero-Copy, bidirektional, SAP-Semantik bleibt in den Datenprodukten erhalten | Erfordert SAP Business Data Cloud, nur verfügbare Datenprodukte, GA-Status prüfen |
| **Föderation** | Keine Datenbewegung, SAP Analytics Cloud bleibt nutzbar | Live-Abfragen belasten beide Seiten, Referenzarchitektur archiviert |

Nummern wie in der [Vergleichsmatrix in Kapitel 2](02-sap-anbindung.html#vergleichsmatrix-der-integrationswege).

## Kapazitätsmodelle

| Modell | Pro | Contra |
|---|---|---|
| **Eine gemeinsame Kapazität** | Beste Auslastung, eine Reservierung, Spitzen werden geglättet | Ein lauter Nachbar kann alle bremsen, Kostenverrechnung nur über Auswertung |
| **Kapazität je Standort** | Budget und Last getrennt, Standorte autonom | Mehr Leerlauf, mehr Verwaltung, kleine SKUs throttlen früh, Shortcut-Lesekosten beim Standort |
| **Trennung ETL / Reporting** | Berichte bleiben schnell | Zwei Kapazitäten, Planung nötig |

## Lakehouse oder Warehouse im Gold-Layer

| | Pro | Contra |
|---|---|---|
| **Warehouse** | T-SQL wie gewohnt, ideal für ehemalige BW-Modellierer, tabellenübergreifende Transaktionen | Weniger flexibel für unstrukturierte Daten |
| **Lakehouse** | Spark, große Datenmengen, Dateien und Tabellen | SQL-Endpunkt nur lesend, Spark-Wissen nötig |

## SAP BW als Reporting-Schicht ablösen – ja oder nein?

Gemeint ist nur die **Reporting-Schicht in SAP BW**. SAP bleibt Quellsystem, und die Brücke nach Fabric bleibt SAP-seitig (Datasphere heute, Business Data Cloud morgen). Die Ablösung der BW-Reporting-Schicht ist ein mehrjähriges Vorhaben. Laufende SAP-Verträge geben den Rahmen vor, in dem man schrittweise vorgeht.

| Pro (BW-Reporting in Fabric) | Contra (BW-Reporting in Fabric) |
|---|---|
| Eine Plattform für SAP- und Nicht-SAP-Daten, offene Formate (Delta Parquet) | SAP-Fachlogik in BW (Extraktoren, Währungsumrechnung, Hierarchien, Berechtigungen) muss nachgebaut werden |
| Copilot und Fabric-KI direkt auf den Daten | Die SAP-seitige Brücke (Datasphere mit Premium Outbound Integration, später BDC) bleibt und kostet weiter |
| Kosten sinken langfristig, wenn der BW-Reporting-Betrieb entfällt | Parallelbetrieb kostet in der Übergangszeit doppelt |
| Power BI ist in vielen Unternehmen bereits lizenziert | Abhängigkeit von SAPs Schnittstellenpolitik (ODP-RFC) bleibt, solange das ERP SAP ist |

{: .highlight }
> **Einordnung für den Kurs:** **SAP BW als Reporting-Schicht ablösen** und **SAP als Quellsystem behalten**. Die Brücke bleibt SAP-seitig (Datasphere heute, Business Data Cloud morgen), alles danach passiert in Fabric.

Quellen: siehe [Kapitel 2](02-sap-anbindung.html) und das [Quellenverzeichnis](quellen.html).
