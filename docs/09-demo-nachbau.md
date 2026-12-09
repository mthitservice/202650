---
title: 9. Demo zum Nachbauen
nav_order: 10
---

# 9. Demo zum Nachbauen: Zentrale und zwei Standorte
{: .no_toc }

1. TOC
{:toc}

Diese Demo baut die Musterarchitektur aus [Kapitel 3](03-musterarchitektur.html) und [Kapitel 6](06-domaenen.html) im Kleinen nach. Weil kein SAP-System zur Verfügung steht, erzeugt ein Notebook **fiktive SAP-ähnliche Testdaten** (Tabellen T001W, KNA1, MARA, VBAK, VBAP). Alle Namen und Werte sind frei erfunden.

Getestet mit einer **Fabric-Testkapazität** (Trial) im Dezember 2026. Aufwand: etwa 45 Minuten.

## Zielbild

| Workspace | Inhalt | Rolle im Szenario |
|---|---|---|
| `ZEN-Demo` | `LH_Bronze`, `LH_Silber`, `LH_Gold`, Notebook `NB_01_Bronze_SAP_Testdaten` | Zentrale: lädt SAP-Daten, bereinigt sie und stellt das Sternschema bereit |
| `ST1-Demo` | `LH_ST1` (Shortcuts auf Gold), Modell `SM_ST1_Umsatz`, Bericht `RPT_ST1_Umsatz` | Standort 1, Werk 1000 |
| `ST2-Demo` | `LH_ST2` (Shortcuts auf Gold), Modell `SM_ST2_Umsatz`, Bericht `RPT_ST2_Umsatz` | Standort 2, Werk 2000 |


![Workspace ZEN-Demo nach dem Aufbau: drei Lakehouses mit SQL-Endpunkt und das Notebook](assets/demo/img/01-zen-workspace.png)
*Workspace ZEN-Demo nach dem Aufbau: drei Lakehouses mit SQL-Endpunkt und das Notebook*

Die Daten liegen **nur einmal** in `LH_Gold`. Die Standorte lesen sie über **OneLake-Shortcuts**, ohne Kopie. Die Rechenleistung für ihre Abfragen zahlt die Kapazität des Standort-Workspace (siehe [Kapitel 1](01-grundlagen.html#onelake-shortcuts)).

## Schritt 1: Workspaces anlegen

1. In Fabric **Arbeitsbereiche → Neuer Arbeitsbereich**.
2. Name `ZEN-Demo`, unter **Erweitert** den Lizenzmodus **Fabric-Testversion** (oder eine F-Kapazität) wählen.
3. Dasselbe für `ST1-Demo` und `ST2-Demo`.

![Neuer Arbeitsbereich, Lizenzmodus Fabric-Testversion](assets/demo/img/00-workspace-testversion.png)
*Neuer Arbeitsbereich, Lizenzmodus Fabric-Testversion*

{: .note }
Ein Workspace ohne Kapazität (nur Pro) kann keine Lakehouses enthalten. Für die Standorte braucht es deshalb ebenfalls eine Kapazität, im Kurs reicht die Testkapazität.

## Schritt 2: Lakehouses der Zentrale

Im Workspace `ZEN-Demo` über **Neues Element → Lakehouse** drei Lakehouses anlegen: `LH_Bronze`, `LH_Silber`, `LH_Gold`. Das Häkchen **Lakehouse-Schemas** für die Demo **abwählen**, damit die Notebooks mit zweiteiligen Namen wie `LH_Gold.fakt_umsatz` arbeiten können.

## Schritt 3: SAP-Testdaten nach Bronze

1. **Neues Element → Notebook**, Name `NB_01_Bronze_SAP_Testdaten`.
2. Links **Datenelemente hinzufügen → Aus OneLake-Katalog → `LH_Bronze`**. Das wird das Standard-Lakehouse.
3. Den Code aus [`01_bronze_sap_testdaten.py`](assets/demo/01_bronze_sap_testdaten.py) in die erste Zelle kopieren und ausführen.

Ergebnis in `LH_Bronze`:

| Tabelle | SAP-Vorbild | Zeilen |
|---|---|---|
| `sap_t001w` | Werke | 2 (Werk 1000 Nord, Werk 2000 Süd) |
| `sap_kna1` | Kundenstamm | 200 |
| `sap_mara` | Materialstamm | 100 |
| `sap_vbak` | Verkaufsbeleg Kopf | 5.000 |
| `sap_vbap` | Verkaufsbeleg Position | ca. 15.000 |

Die Spalten heißen wie im SAP-Original (`MANDT`, `VBELN`, `WERKS`, `MATNR`, `NETWR` …). So sieht Bronze aus, wenn ein Kopierauftrag oder der SAP-Table-Konnektor die Rohdaten 1:1 ablegt (siehe [Kapitel 2](02-sap-anbindung.html)).

![LH_Bronze mit der Tabelle sap_vbap in SAP-Feldnamen](assets/demo/img/03-bronze-sap-vbap.png)
*LH_Bronze mit der Tabelle sap_vbap in SAP-Feldnamen*

## Schritt 4: Silber und Gold

Den Code aus [`02_silber_gold.py`](assets/demo/02_silber_gold.py) in eine zweite Zelle kopieren und ausführen. Das Notebook

- übersetzt in **Silber** die SAP-Feldnamen in Fachbegriffe (`WERKS` → `Werk`, `NETWR` → `Nettowert`) und
- baut in **Gold** ein Sternschema: `fakt_umsatz`, `dim_kunde`, `dim_material`, `dim_werk`, `dim_datum`.

Lakehouses im selben Workspace lassen sich in Spark über ihren Namen ansprechen, ohne sie anzuhängen.

![Notebook nach beiden Zellen: Zeilenzahlen für Bronze (oben) und Gold (unten)](assets/demo/img/02-notebook-bronze-gold.png)
*Notebook nach beiden Zellen: Zeilenzahlen für Bronze (oben) und Gold (unten)*

{: .note }
Im Screenshot steht der Code kompakt als base64-Einzeiler, weil er so per Automatisierung eingefügt wurde. Für den Nachbau die lesbaren Dateien `01_bronze_sap_testdaten.py` und `02_silber_gold.py` verwenden, das Ergebnis ist dasselbe.

![LH_Gold mit der Faktentabelle fakt_umsatz in Fachbegriffen](assets/demo/img/04-gold-fakt-umsatz.png)
*LH_Gold mit der Faktentabelle fakt_umsatz in Fachbegriffen*

{: .highlight }
> **Diskussionspunkt:** Genau hier entsteht der Mehrwert für Copilot und für die Standorte. Wer `MATNR` liest, braucht SAP-Wissen. Wer `Materialnummer` liest, nicht.

## Schritt 5: Standorte per Shortcut anbinden

Für `ST1-Demo` (und analog `ST2-Demo`):

1. Lakehouse `LH_ST1` anlegen (Schemas abwählen).
2. **Neue Verknüpfung → Microsoft OneLake → `LH_Gold`**, Verbindung **Passthrough-Identität**.
3. Unter `Tables` alle fünf Tabellen markieren und **Erstellen**.

![Neue Verknüpfung: Quelle Microsoft OneLake wählen](assets/demo/img/05a-shortcut-quelle.png)
*Neue Verknüpfung: Quelle Microsoft OneLake wählen*

![LH_Gold aus dem Workspace ZEN-Demo als Ziel auswählen](assets/demo/img/05b-shortcut-lh-gold.png)
*LH_Gold aus dem Workspace ZEN-Demo als Ziel auswählen*

![Alle fünf Gold-Tabellen markieren](assets/demo/img/05c-shortcut-tabellen.png)
*Alle fünf Gold-Tabellen markieren*

Die Tabellen erscheinen mit Verknüpfungssymbol in `LH_ST1`. Es wurde nichts kopiert.

![LH_ST1 im Standort-Workspace: dieselben Daten wie in Gold, ohne Kopie](assets/demo/img/06-st1-shortcuts.png)
*LH_ST1 im Standort-Workspace: dieselben Daten wie in Gold, ohne Kopie*

## Schritt 6: Direct-Lake-Modell mit Standortrolle

1. Im Lakehouse `LH_ST1` **Neues Semantikmodell**, Name `SM_ST1_Umsatz`, alle Tabellen auswählen.
2. Im Modell unten auf **TMDL-Ansicht** wechseln und dieses Skript einfügen, dann **Übernehmen**:

```
createOrReplace
	relationship rel_kunde
		fromColumn: fakt_umsatz.Kundennummer
		toColumn: dim_kunde.Kundennummer

	relationship rel_material
		fromColumn: fakt_umsatz.Materialnummer
		toColumn: dim_material.Materialnummer

	relationship rel_werk
		fromColumn: fakt_umsatz.Werk
		toColumn: dim_werk.Werk

	relationship rel_datum
		fromColumn: fakt_umsatz.Auftragsdatum
		toColumn: dim_datum.Datum

	role 'Standort 1'
		modelPermission: read

		tablePermission dim_werk = [Werk] = "1000"

	ref table fakt_umsatz
		measure Umsatz = SUM(fakt_umsatz[Nettowert])
			formatString: #,0.00 "EUR"

		measure 'Menge gesamt' = SUM(fakt_umsatz[Menge])

		measure 'Anzahl Auftraege' = DISTINCTCOUNT(fakt_umsatz[Auftrag])
```

Für Standort 2 heißt die Rolle `'Standort 2'` mit dem Filter `"2000"`.

![SM_ST1_Umsatz nach dem Skript: Sternschema mit Beziehungen und Measures](assets/demo/img/07-modell-beziehungen.png)
*SM_ST1_Umsatz nach dem Skript: Sternschema mit Beziehungen und Measures*

{: .warning }
Ein Measure darf nicht so heißen wie eine Spalte. `measure Menge` scheitert, weil `fakt_umsatz` schon eine Spalte `Menge` hat.

**Rolle zuweisen:** Im Workspace beim Modell **… → Sicherheit**, dann die Leser des Standorts der Rolle hinzufügen. Workspace-Admins, Mitglieder und Mitwirkende unterliegen der Rolle nicht, sie sehen immer alle Daten. Leser bekommen deshalb nur die Rolle **Viewer** oder Zugriff über eine App.

![Sicherheit auf Zeilenebene: hier die Leser von Standort 1 eintragen](assets/demo/img/08-rls-rolle.png)
*Sicherheit auf Zeilenebene: hier die Leser von Standort 1 eintragen*

## Schritt 7: Bericht

Im Workspace beim Modell **… → Bericht automatisch erstellen**, rechts die Felder anpassen (zum Beispiel `Warengruppe`, `Werksname`, `Umsatz`) und als `RPT_ST1_Umsatz` speichern. Wer mag, baut den Bericht danach mit **Bearbeiten** aus.

![Workspace ST1-Demo: Lakehouse mit Shortcuts, Modell und Bericht](assets/demo/img/06a-st1-workspace.png)
*Workspace ST1-Demo: Lakehouse mit Shortcuts, Modell und Bericht*

![Automatisch erstellter Bericht. Als Workspace-Admin sieht man beide Werke, ein Leser mit Rolle Standort 1 nur Werk Nord](assets/demo/img/09-bericht-st1.png)
*Automatisch erstellter Bericht. Als Workspace-Admin sieht man beide Werke, ein Leser mit Rolle Standort 1 nur Werk Nord*

## Wer darf was lesen? (Lizenz)

| Zugriffsweg | Benötigte Lizenz des Lesers unter F64 | Wer zahlt die Rechenleistung |
|---|---|---|
| Bericht oder „In Excel analysieren“ auf `SM_ST1_Umsatz` | **Pro** (oder PPU) | Kapazität von `ST1-Demo` |
| SQL-Analyseendpunkt von `LH_ST1` (Excel, SSMS, Power BI Desktop) | Kostenlose Lizenz plus Berechtigung genügt (kein Power-BI-Item) | Kapazität von `ST1-Demo` |
| Import-Modell in einem Pro-Workspace, das aus dem SQL-Endpunkt aktualisiert | **Pro** | Nur die Aktualisierung auf der Kapazität, Abfragen auf der gemeinsamen Pro-Kapazität |

Erst ab **F64** dürfen Nutzer mit kostenloser Lizenz und Viewer-Rolle Power-BI-Inhalte ansehen. Die Kapazität bezahlt also die Rechenleistung, **nicht** die Leserlizenz. Quelle: [Microsoft Learn – Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses).

## Copilot vorführen

Auf der Testkapazität ist Copilot nicht verfügbar, das Symbol im Bericht bleibt grau. Für die Vorführung den Workspace einer bezahlten Kapazität ab F2 zuweisen und die Schritte aus [Kapitel 8](08-copilot.html) mit dem Modell `SM_ST1_Umsatz` durchspielen.

## Aufräumen

Die drei Workspaces über **Arbeitsbereichseinstellungen → Diesen Arbeitsbereich entfernen** löschen. Die Testkapazität läuft nach 60 Tagen von selbst aus.
