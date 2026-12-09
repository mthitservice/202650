---
title: 10. Entwicklung und Betrieb
nav_order: 10.1
---

# 10. Entwicklung und Betrieb
{: .no_toc }

Praxisfragen aus dem Kurs: Lakehouse oder Warehouse, wie arbeitet man lokal, wie bringt man Schemaänderungen sicher nach Produktion, wie findet man genutzte Tabellen, und wer darf in welcher Stufe was?

1. TOC
{:toc}

## Notebooks lokal in VS Code bearbeiten

Fabric-Notebooks lassen sich mit der Erweiterung **Fabric Data Engineering** in Visual Studio Code bearbeiten. Der Code läuft dabei **nicht lokal**, sondern auf dem Spark der Fabric-Kapazität (Kernel *Microsoft Fabric Runtime*).

| Schritt | Was passiert |
|---|---|
| Im Fabric-Notebook **In VS Code öffnen** | Die Erweiterung verbindet sich mit dem Workspace |
| **Download** | Das Notebook landet im lokalen Arbeitsordner, Status **L** (lokal = remote) |
| Bearbeiten | Status **M** (lokal geändert, noch nicht veröffentlicht) |
| **Publish** | Lokale Änderung wird in den Workspace geschrieben. Wer das Notebook gerade im Portal offen hat, kann übernehmen oder ablehnen |
| **Update Notebook** | Holt die Workspace-Version, Unterschiede erscheinen in einem Diff, Status **C** bis zum Merge |

Quellen: [Microsoft Learn – Create and manage Fabric notebooks in VS Code](https://learn.microsoft.com/fabric/data-engineering/author-notebook-with-vs-code), [Microsoft Learn – Get started with the Fabric Data Engineering VS Code extension](https://learn.microsoft.com/fabric/data-engineering/setup-vs-code-extension).

{: .highlight }
> **Best Practice:** Publish aus VS Code schreibt **direkt in den Workspace**, an Git vorbei. Im Team sauberer ist der Weg über Git: Das Repository aus [Kapitel 7](07-devops.html) lokal klonen, das Notebook liegt dort als lesbare Datei `notebook-content.py`. In einem **Feature-Branch** ändern, Pull Request, Merge, dann im Dev-Workspace **Update** in der Quellcodeverwaltung. VS Code-Publish eignet sich für den eigenen Feature-Workspace (in Fabric: **Branchen** in einen neuen Workspace).

Ablauf im Team:

1. In Fabric unter **Quellcodeverwaltung → Branchen** einen eigenen Workspace mit Feature-Branch anlegen.
2. Lokal den Feature-Branch auschecken und in VS Code bearbeiten. Testläufe gehen über die Erweiterung gegen den Feature-Workspace.
3. Commit und Push, dann Pull Request nach `main` mit Review.
4. Nach dem Merge zieht der Dev-Workspace die Änderung (Update), die Pipeline bringt sie nach Test und Prod.

## Lakehouse oder Warehouse?

Beide speichern Daten als **Delta-Tabellen in OneLake**, beide lassen sich per T-SQL lesen und als Direct-Lake-Quelle nutzen. Der Unterschied liegt darin, **wer schreibt und womit**.

| Kriterium | Lakehouse | Warehouse |
|---|---|---|
| Schreiben | **Spark** (PySpark, Spark SQL), Dataflows, Pipelines | **T-SQL** (INSERT, UPDATE, DELETE, MERGE, CTAS), Pipelines, Dataflows |
| Lesen per T-SQL | SQL-Endpunkt, **nur lesend** | Voll lesend und schreibend |
| Datenformate | Tabellen **und** Dateien (CSV, Parquet, JSON, Bilder) | Nur Tabellen |
| Transaktionen | Je Tabelle | **Mehrere Tabellen** in einer Transaktion |
| Schema-Änderungen | Spark (`ALTER TABLE`, `overwriteSchema`) | T-SQL (`ALTER TABLE ADD/DROP COLUMN`, siehe unten) |
| Sicherheit | OneLake-Sicherheit, SQL-Berechtigungen am Endpunkt | SQL-Berechtigungen bis auf Spalte und Zeile, dynamische Maskierung |
| Git und Deployment | Nur Metadaten, Shortcuts, Rollen | Schema als SQL-Projekt (DacFx, Vorschau) |
| Typische Nutzer | Data Engineers mit Python/Spark | SQL-Entwickler, bisherige BW- und DWH-Teams |

**Typisches Muster für das Szenario:**

- **Bronze und Silber im Lakehouse.** Rohdaten aus SAP kommen als Dateien oder Tabellen an, Bereinigung läuft in Notebooks.
- **Gold je nach Team.** Arbeitet das Team mit Spark, bleibt Gold im Lakehouse (so in der [Demo](09-demo-nachbau.html)). Kommt das Team aus der SQL- oder BW-Welt, oder braucht Gold Transaktionen über mehrere Tabellen und feine SQL-Rechte, ist ein **Warehouse `wh_gold`** die bessere Wahl. Das Warehouse kann Silber-Tabellen aus dem Lakehouse per dreiteiligem Namen direkt lesen (`SELECT … FROM LH_Silber.dbo.tabelle`).
- **Nicht mischen ohne Grund.** Eine Schicht, ein Werkzeug. Zwei Gold-Varianten nebeneinander verdoppeln Pflege und Rechte.

Faustregel: **Spark-Team und Dateien → Lakehouse. SQL-Team, Transaktionen und feine Rechte → Warehouse.**

Quellen: [Microsoft Learn – Fabric decision guide: Choose a data store](https://learn.microsoft.com/fabric/fundamentals/decision-guide-data-store), [Microsoft Learn – Lakehouse and Warehouse decision guide](https://learn.microsoft.com/fabric/fundamentals/decision-guide-lakehouse-warehouse).

## Schemaänderungen deployen (zum Beispiel Spalte löschen in `wh_gold`)

Wie eine Schemaänderung weiterwandert, hängt vom Element ab:

| Element | Was Git und Pipeline mitnehmen | Folge für Schemaänderungen |
|---|---|---|
| **Lakehouse** | Nur Hülle, SQL-Endpunkt-Metadaten, Shortcut-Definitionen. **Keine Tabellen.** | Tabellen werden nie überschrieben. Die Änderung muss in jeder Stufe ein Notebook ausführen (zum Beispiel `overwriteSchema` oder `mergeSchema`) |
| **Warehouse** | Das Schema als SQL-Datenbankprojekt (DacFx): Tabellen, Sichten, Prozeduren | Die Pipeline gleicht das Schema an. Bei Änderungen, die nicht per `ALTER` gehen, wird die Tabelle **gelöscht und neu angelegt, die Daten sind weg** |
| **Semantisches Modell** | Definition (TMDL) | Spalten hinzufügen oder entfernen geht, danach **Refresh**. Bei brechenden Änderungen Vollaktualisierung |

Quellen: [Microsoft Learn – Lakehouse Git integration and deployment pipelines](https://learn.microsoft.com/fabric/data-engineering/lakehouse-git-deployment-pipelines), [Microsoft Learn – Git integration for Fabric Data Warehouse](https://learn.microsoft.com/fabric/data-warehouse/how-to-git-integration), [Microsoft Learn – The deployment pipelines process](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/understand-the-deployment-process), [Microsoft Learn – T-SQL surface area (ALTER TABLE)](https://learn.microsoft.com/fabric/data-warehouse/tsql-surface-area).

{: .warning }
> **Datenverlust im Warehouse:** Nach Erfahrungsberichten aus der Praxis legt die Bereitstellungspipeline eine Warehouse-Tabelle bei einer Schemaänderung ohne Rückfrage neu an. Die Tabelle hat dann das neue Schema, aber keine Zeilen. Quelle: [Keyrus – How to deploy Fabric schema changes without losing data](https://keyrus.com/en/resources/insights/microsoft-fabric-deployment-pipeline-warehouse-data-loss-schema-changes) (Partnerbeitrag, nicht Microsoft). Vor dem ersten Einsatz in Test nachstellen.

Was das Warehouse per T-SQL direkt kann: `ADD` (nur Spalten, die NULL erlauben), `DROP COLUMN`, Umbenennen per `sp_rename`. `ALTER COLUMN` ist in der Vorschau.

### Empfohlenes Muster für `wh_gold`

1. **Gold aus Silber neu aufbaubar halten.** Gold ist abgeleitet. Ein Notebook oder eine Prozedur je Faktentabelle baut sie aus Silber vollständig neu auf. Dann ist eine leere Tabelle nach dem Deployment kein Schaden, sondern ein Ladelauf.
2. **Änderung als Migrationsskript.** Statt die Pipeline das Schema angleichen zu lassen, vor dem Deployment je Stufe ein Skript ausführen, zum Beispiel:

   ```sql
   -- 1. Sicherung
   CREATE TABLE dbo.fakt_umsatz_bak AS SELECT * FROM dbo.fakt_umsatz;
   -- 2. Spalte entfernen
   ALTER TABLE dbo.fakt_umsatz DROP COLUMN Altspalte;
   -- 3. nach erfolgreicher Prüfung
   DROP TABLE dbo.fakt_umsatz_bak;
   ```

   Ist das Ziel schon im neuen Stand, findet die Pipeline keinen Unterschied mehr und muss nichts neu anlegen.
3. **Reihenfolge Dev → Test → Prod einhalten** und in Test mit echten Datenmengen prüfen, ob die Zeilenzahl nach dem Deployment stimmt.
4. **Automatisieren:** Skript und Pipeline-Deployment in einer Azure-DevOps-Release-Pipeline hintereinander ausführen (Fabric REST API oder `fabric-cicd`), mit Freigabe vor Prod.
5. **Modelle zuletzt:** Semantische Modelle erst nach dem Warehouse ausrollen und danach aktualisieren. Measures, die die gelöschte Spalte nutzen, vorher anpassen.

## Lineage: Welche Tabellen werden wirklich genutzt?

Die Herkunftsansicht (Lineage) in Fabric zeigt **Elemente**, nicht Tabellen oder Spalten: Lakehouse → Semantikmodell → Bericht. Auch Microsoft Purview erfasst Fabric-Lineage nur auf Elementebene. Tabellen und Spalten im Lakehouse kann Purview in der Vorschau als **Metadaten** scannen, aber ohne Lineage. Elementübergreifende Lineage über Workspaces hinweg gibt es für Nicht-Power-BI-Elemente nicht.

Quellen: [Microsoft Learn – Lineage in Fabric](https://learn.microsoft.com/fabric/governance/lineage), [Microsoft Learn – Metadata and lineage from Fabric into Purview](https://learn.microsoft.com/purview/data-map-lineage-fabric).

Für die Frage „welche Gold-Tabellen und -Spalten braucht wer?“ hilft eine Kombination:

| Werkzeug | Liefert | Ebene |
|---|---|---|
| **Herkunft / Auswirkungsanalyse** in Fabric | Welche Modelle und Berichte hängen an einem Lakehouse oder Warehouse, auch in anderen Workspaces | Element |
| **Scanner-API** (Admin, Metadatenscan) | Je semantischem Modell Tabellen, Spalten, Measures, DAX- und M-Ausdrücke | Tabelle/Spalte im Modell |
| **DAX-Funktionen `INFO.VIEW.TABLES`, `INFO.VIEW.COLUMNS`** bzw. Semantic Link (`sempy`) im Notebook | Welche Quelltabellen ein Direct-Lake-Modell einbindet | Tabelle/Spalte |
| **Query Insights** im Warehouse bzw. SQL-Endpunkt (`queryinsights.exec_requests_history`, 30 Tage) | Welche SQL-Abfragen tatsächlich liefen, Suche nach Tabellennamen im Abfragetext | Abfrage |

Quellen: [Microsoft Learn – Metadata scanning overview](https://learn.microsoft.com/fabric/governance/metadata-scanning-overview), [Microsoft Learn – Impact analysis](https://learn.microsoft.com/fabric/governance/impact-analysis), [Microsoft Learn – Query insights](https://learn.microsoft.com/fabric/data-warehouse/query-insights), [Microsoft Learn – INFO.VIEW.TABLES](https://learn.microsoft.com/dax/info-view-tables-function-dax).

{: .highlight }
> **Praxis:** Ein kleines Notebook in der Zentrale liest per Semantic Link alle zertifizierten Modelle aus und schreibt eine Tabelle `meta_nutzung` (Modell, Tabelle, Spalte). Dazu kommt Query Insights für direkte SQL-Zugriffe. Bevor eine Spalte in `wh_gold` entfällt, zeigt diese Tabelle, wer betroffen ist.

## Rollenmodell für Dev, Test und Prod

Microsoft empfiehlt, Bereitstellungsrechte in Produktion auf eine kleine Gruppe zu beschränken und allen anderen **Viewer** zu geben. Für das Szenario:

| Gruppe | Dev | Test | Prod |
|---|---|---|---|
| Data Engineers (Zentrale) | Contributor (eigene Feature-Workspaces: Admin) | Contributor | Contributor nur für das Deployment-Team, sonst Viewer |
| BI-Entwickler (Modelle, Berichte) | Contributor | Contributor | Viewer, Deployment über Pipeline |
| Fachliche Tester | – | Viewer | – |
| Leser in Abteilungen und Standorten | – | – | Zugriff über **App** oder Viewer am Modell-Workspace, Leserecht auf das Modell |
| Plattform-Admins | Admin | Admin | Admin (wenige Personen) |

Wichtig dabei:

- **Bereitstellen** dürfen nur Pipeline-Admins, die in Quell- und Ziel-Workspace mindestens **Contributor** sind. Ein reiner Viewer kann nicht deployen.
- **Viewer sieht mehr, als man denkt:** Die Rolle darf Lakehouse- und Warehouse-Daten per **T-SQL über den SQL-Endpunkt** lesen. Die Zeilensicherheit eines semantischen Modells gilt dort nicht. Wer Gold nur gefiltert sehen darf, bekommt **keine** Workspace-Rolle, sondern nur Leserecht auf das Modell oder eine App. Alternativ greift **OneLake-Sicherheit** bzw. SQL-Berechtigungen am Endpunkt.
- **RLS greift nur bei Viewern.** Admin, Member und Contributor sehen immer alle Zeilen (siehe [Kapitel 9](09-demo-nachbau.html)).
- Für Prod empfiehlt sich, das Deployment über einen **Service Principal** in einer Azure-DevOps-Pipeline laufen zu lassen. Dann braucht kein Mensch dauerhaft Schreibrechte.

Quellen: [Microsoft Learn – Best practices for lifecycle management](https://learn.microsoft.com/fabric/cicd/best-practices-cicd), [Microsoft Learn – Roles in workspaces](https://learn.microsoft.com/fabric/fundamentals/roles-workspaces), [Microsoft Learn – The deployment pipelines process (Permissions)](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/understand-the-deployment-process).

## Wem gehört das semantische Modell?

Nicht per Definition dem Data Engineer. Bewährt hat sich eine Trennung nach Verantwortung:

| Schicht | Verantwortlich | Begründung |
|---|---|---|
| Bronze, Silber, Gold (Tabellen, Sternschema) | **Data Engineering** der Zentrale | Technik, Ladeprozesse, Datenqualität |
| **Zertifiziertes Kernmodell** (Direct Lake auf Gold, Measures, RLS) | **BI-Team bzw. Analytics Engineer** der Zentrale, eng mit Data Engineering | Fachliche Kennzahlen, Sicherheit, Copilot-Fähigkeit. Liegt in eigenem Workspace `ZEN-Modelle` (siehe [Kapitel 3](03-musterarchitektur.html)) |
| Abteilungsberichte, eigene kleine Modelle | **Fachbereich** (Self-Service) | Auf zertifizierten Modellen, Live-Verbindung, kein Zugriff auf Gold-Tabellen nötig |

Microsoft beschreibt das als **verwaltetes Self-Service-BI**: Ein zentrales Team pflegt geteilte Modelle, die Fachbereiche bauen ihre Berichte darauf. Damit sinkt die Zahl der Modelle, und Kennzahlen bleiben einheitlich.

Quelle: [Microsoft Learn – Power BI usage scenarios: Managed self-service BI](https://learn.microsoft.com/power-bi/guidance/powerbi-implementation-planning-usage-scenario-managed-self-service-bi).

## Praxis: Abteilungsbericht als Power-BI-Projekt

Ziel: Die Vertriebsabteilung bekommt einen eigenen Bericht auf den Gold-Daten. Modell und Bericht liegen als **Code im Git-Repository** (Power-BI-Projektformat) und laufen über die Bereitstellungspipeline nach Test. Alles passiert im Browser, Power BI Desktop ist nicht nötig.

### Schritt 1: Semantisches Modell auf Gold

In `LH_Gold` über **Neues Semantikmodell** das Modell `SM_Vertrieb` anlegen und alle fünf Gold-Tabellen auswählen. Das Modell arbeitet im Modus **Direct Lake** und liest die Delta-Tabellen direkt aus OneLake.

![Neues Direct-Lake-Modell SM_Vertrieb auf LH_Gold](assets/demo/img/30-pbip-neues-modell.png)
*Neues Direct-Lake-Modell SM_Vertrieb auf LH_Gold*

Dann im Webmodell unter **Beziehungen verwalten** die vier Beziehungen des Sternschemas anlegen (`fakt_umsatz` zu `dim_datum`, `dim_kunde`, `dim_material`, `dim_werk`) und zwei Measures ergänzen:

```
Umsatz = SUM(fakt_umsatz[Nettowert])
Menge gesamt = SUM(fakt_umsatz[Menge])
```

![Vier Beziehungen n:1 von der Faktentabelle zu den Dimensionen](assets/demo/img/31-pbip-beziehungen.png)
*Vier Beziehungen n:1 von der Faktentabelle zu den Dimensionen*

Die **TMDL-Ansicht** zeigt das Modell als Text. Genau dieser Text landet später im Repository.

![TMDL-Ansicht: Tabelle fakt_umsatz mit den Measures als Code](assets/demo/img/32-pbip-tmdl.png)
*TMDL-Ansicht: Tabelle fakt_umsatz mit den Measures als Code*

### Schritt 2: Bericht für die Abteilung

Über **Neuer Bericht** entsteht `RPT_Vertrieb`: Umsatz nach Warengruppe, ein Datenschnitt auf das Werk und eine Tabelle mit Material, Menge und Umsatz.

![RPT_Vertrieb mit Filter auf Werk Nord](assets/demo/img/33-pbip-bericht.png)
*RPT_Vertrieb mit Filter auf Werk Nord*

{: .note }
> Der Datenschnitt zeigt einen Eintrag **(Leer)**. Die Testdaten enthalten Umsätze ohne passenden Eintrag in `dim_werk`. In einem echten Projekt ist das ein Fall für eine **Datenqualitätsprüfung in Silber**, nicht für den Bericht.

### Schritt 3: Commit ins Repository

In der **Quellcodeverwaltung** des Workspace erscheinen Modell und Bericht als *Uncommitted*. Mit einer Commit-Nachricht übernehmen.

![Modell und Bericht werden ins Git-Repository übernommen](assets/demo/img/34-pbip-commit.png)
*Modell und Bericht werden ins Git-Repository übernommen*

Im Repository liegen danach zwei Ordner im **Power-BI-Projektformat (PBIP)**:

| Ordner | Inhalt |
|---|---|
| `SM_Vertrieb.SemanticModel/` | `definition.pbism` und unter `definition/` je Tabelle eine `.tmdl`-Datei, dazu `relationships.tmdl` und `model.tmdl` |
| `RPT_Vertrieb.Report/` | `definition.pbir` (Verweis auf das Modell) und der Berichtsaufbau als JSON (PBIR) |

Damit lassen sich Änderungen an Measures oder Visuals im **Pull Request** prüfen. Wer lokal mit **Power BI Desktop** arbeiten will, klont das Repository und öffnet die Datei `definition.pbir` im Berichtsordner. Eine `.pbip`-Datei legt Fabric im Repository nicht an.

### Schritt 4: Nach Test bereitstellen

In `PL_Demo_Staging` die Stufe **Test** wählen, `SM_Vertrieb` und `RPT_Vertrieb` markieren und **Bereitstellen**.

![Nur die beiden neuen Elemente werden nach Test bereitgestellt](assets/demo/img/35-pbip-deploy-auswahl.png)
*Nur die beiden neuen Elemente werden nach Test bereitgestellt*

Der Bericht in Test zeigt zunächst **Fehler**:

![Bericht in Test direkt nach dem Deployment: Felder nicht verfügbar](assets/demo/img/36-pbip-test-ohne-daten.png)
*Bericht in Test direkt nach dem Deployment: Felder nicht verfügbar*

Das ist der Kernpunkt dieses Kapitels: Die Pipeline hat das Modell korrekt an das `LH_Gold` **des Test-Workspace** gebunden, aber Lakehouse-**Tabellen werden nie mit deployt**. Das Test-Lakehouse war leer. Abhilfe in der Demo: das Notebook `NB_01_Bronze_SAP_Testdaten` im Workspace `ZEN-Demo [Test]` einmal ausführen und danach das Modell in Test **aktualisieren**.

![Derselbe Bericht in ZEN-Demo [Test] nach Ladelauf und Modellaktualisierung](assets/demo/img/37-pbip-test-mit-daten.png)
*Derselbe Bericht in ZEN-Demo [Test] nach Ladelauf und Modellaktualisierung*

{: .highlight }
> **Merksatz:** Die Pipeline bringt **Code und Metadaten**. **Daten** bringt der Ladeprozess der jeweiligen Stufe. Nach jedem Deployment eines Modells gehört eine **Aktualisierung** dazu, in einer Azure-DevOps-Pipeline als eigener Schritt.

Quellen: [Microsoft Learn – Power BI Desktop projects (PBIP)](https://learn.microsoft.com/power-bi/developer/projects/projects-overview), [Microsoft Learn – TMDL view](https://learn.microsoft.com/power-bi/transform-model/desktop-tmdl-view), [Microsoft Learn – The deployment pipelines process](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/understand-the-deployment-process).
