---
title: 7. Staging, Git und Azure DevOps
nav_order: 8
---

# 7. Staging, Git und Azure DevOps
{: .no_toc }

1. TOC
{:toc}

![Lebenszyklus mit Azure DevOps und Deployment Pipelines](assets/devops-staging.svg)

## Zwei Werkzeuge, zwei Aufgaben

| Werkzeug | Aufgabe |
|---|---|
| **Git-Integration** | Verbindet einen Workspace mit einem Branch in **Azure DevOps** (Azure Repos) oder GitHub. Items werden als Quelltext versioniert, Entwickler arbeiten in eigenen Branches. |
| **Deployment Pipelines** | Verteilen Inhalte von **Dev → Test → Prod** zwischen Workspaces, mit Bereitstellungsregeln (zum Beispiel andere Verbindung je Stufe). |

Unterstützt werden Azure DevOps (nur Cloud), GitHub und GitHub Enterprise (nur Cloud). Nicht jedes Item ist Git-fähig, nicht unterstützte Items werden ignoriert. Grenzen: keine Submodule, keine doppelten Namen, Vertraulichkeitsbezeichnungen eingeschränkt, Größenlimits je Commit.

Quellen: [Microsoft Learn – Introduction to Git integration](https://learn.microsoft.com/fabric/cicd/git-integration/intro-to-git-integration), [Microsoft Learn – Get started with Git integration](https://learn.microsoft.com/fabric/cicd/git-integration/git-get-started), [Microsoft Learn – Deployment pipelines overview](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines), [Microsoft Learn – CI/CD workflow options](https://learn.microsoft.com/fabric/cicd/manage-deployment).

## Empfohlener Ablauf mit Azure DevOps

1. **Repository** in Azure DevOps je Kern-Workspace (oder ein Repo mit Ordnern je Workspace).
2. Der **Dev-Workspace** ist mit dem Branch `main` verbunden. Entwickler arbeiten in **eigenen Feature-Workspaces** mit Feature-Branches.
3. **Pull Request** mit Review und Build-Validierung in Azure DevOps.
4. Nach dem Merge synchronisiert sich der Dev-Workspace.
5. **Deployment Pipeline** oder eine **Azure-DevOps-Release-Pipeline** (über die Fabric REST APIs oder das Python-Paket `fabric-cicd`) bringt die Änderung nach Test und Prod.
6. **Bereitstellungsregeln** setzen je Stufe die richtige Datenquelle (Dev liest Testdaten, Prod liest Produktivdaten).

Quellen: [Microsoft Learn – CI/CD workflow options in Fabric](https://learn.microsoft.com/fabric/cicd/manage-deployment), [Microsoft Learn – Automate deployment pipelines with APIs](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/pipeline-automation), [GitHub – microsoft/fabric-cicd](https://github.com/microsoft/fabric-cicd).

{: .warning }
> **Git versioniert Definitionen, keine Daten.** Ein Lakehouse wird als Hülle versioniert, die Tabellen darin nicht. Daten kommen in jeder Stufe aus Pipelines oder Mirroring.

## Praxis: Staging in der Demo

Aufbauend auf der [Demo aus Kapitel 9](09-demo-nachbau.html) bekommt der Zentrale-Workspace `ZEN-Demo` eine Bereitstellungspipeline und eine Git-Anbindung an Azure DevOps. Getestet im Dezember 2026 mit einer Fabric-Testkapazität.

### Schritt 1: Pipeline anlegen

Links **Bereitstellungspipelines → Neue Pipeline**, Name `PL_Demo_Staging`. Fabric schlägt die drei Phasen Development, Test und Production vor, die sich umbenennen oder ergänzen lassen. **Erstellen und fortfahren**.

![Startseite der Bereitstellungspipelines mit den vier Schritten](assets/demo/img/10-pipeline-start.png)
*Startseite der Bereitstellungspipelines mit den vier Schritten*

### Schritt 2: Dev-Workspace zuweisen

In der Phase **Development** unter *Arbeitsbereich zuweisen* `ZEN-Demo` wählen und mit dem Häkchen bestätigen. Der Workspace trägt danach das Abzeichen *Development*.

![ZEN-Demo ist der Development-Phase zugewiesen, Test und Production sind noch leer](assets/demo/img/11-pipeline-dev.png)
*ZEN-Demo ist der Development-Phase zugewiesen, Test und Production sind noch leer*

### Schritt 3: Nach Test bereitstellen

Phase **Test** anklicken. Unten steht, was in Test fehlt (*Nur in der Quelle*). Alle Elemente markieren und **Bereitstellen**, optional mit einem Hinweis zur Version.

![Vergleich Development gegen Test: vier neue Elemente sind markiert](assets/demo/img/12-bereitstellen-auswahl.png)
*Vergleich Development gegen Test: vier neue Elemente sind markiert*

![Bereitstellungsdialog mit Hinweis zur Version](assets/demo/img/13-bereitstellen-dialog.png)
*Bereitstellungsdialog mit Hinweis zur Version*

Ist der Test-Phase noch kein Workspace zugewiesen, legt Fabric ihn selbst an: `ZEN-Demo [Test]`. Dasselbe von Test nach **Production** ergibt `ZEN-Demo [Production]`.

![Alle drei Phasen gefüllt, Test und Production mit erfolgreicher Bereitstellung](assets/demo/img/14-pipeline-prod.png)
*Alle drei Phasen gefüllt, Test und Production mit erfolgreicher Bereitstellung*

{: .warning }
> **Es werden Definitionen verteilt, keine Daten.** Die Lakehouses in Test und Production sind nach der Bereitstellung leer. Erst wenn das Notebook dort läuft, entstehen die Tabellen. So bleibt Produktivdatenschutz in Test steuerbar.

### Schritt 4: Bereitstellungsregeln

Über das Regelsymbol einer Phase lassen sich je Element Werte austauschen. Beim Notebook ist das das **Standard-Lakehouse**. In der Demo ist keine Regel nötig: Fabric bindet das Notebook automatisch an das `LH_Bronze` der jeweiligen Phase, weil es mit bereitgestellt wurde. Eine Regel braucht es, wenn Test zum Beispiel aus einem anderen Lakehouse lesen soll.

![Regel für das Standard-Lakehouse des Notebooks in Production](assets/demo/img/15-bereitstellungsregel.png)
*Regel für das Standard-Lakehouse des Notebooks in Production*

![Bereitstellungsverlauf: wer hat wann wie viele Elemente in welche Phase gebracht](assets/demo/img/16-bereitstellungsverlauf.png)
*Bereitstellungsverlauf: wer hat wann wie viele Elemente in welche Phase gebracht*

### Schritt 5: Dev-Workspace mit Azure DevOps verbinden

Voraussetzung: eine Azure-DevOps-Organisation im selben Entra-Mandanten, darin ein Projekt mit Repository und mindestens einem Branch (zum Beispiel per **Initialize** mit README).

1. In `ZEN-Demo` **Arbeitsbereichseinstellungen → Git-Integration → Azure DevOps**.
2. Konto **Entra-Konto** wählen und **Verbinden**. Ein Token ist nicht nötig.
3. Organisation, Projekt `Fabric-Demo`, Repository, Branch und einen **Git-Ordner** (hier `zen`) wählen, dann **Verbinden und synchronisieren**.

![Git-Integration: Anbieter Azure DevOps oder GitHub](assets/demo/img/17-git-anbieter.png)
*Git-Integration: Anbieter Azure DevOps oder GitHub*

![Organisation, Projekt, Repository, Branch und Ordner auswählen](assets/demo/img/18-git-verbinden.png)
*Organisation, Projekt, Repository, Branch und Ordner auswählen*

Fabric schreibt alle unterstützten Elemente als Ordner ins Repository. Die Spalte **Git-Status** zeigt danach *Synced*.

![Workspace nach der ersten Synchronisierung, unten Branch und Commit](assets/demo/img/19-git-synchronisiert.png)
*Workspace nach der ersten Synchronisierung, unten Branch und Commit*

![Dasselbe in Azure Repos: ein Ordner je Element](assets/demo/img/21-devops-repo.png)
*Dasselbe in Azure Repos: ein Ordner je Element*

### Schritt 6: Änderung committen und weiterreichen

Eine Änderung im Notebook (hier eine zusätzliche Zelle) markiert das Element als *Uncommitted*. In **Quellcodeverwaltung** eine Commit-Nachricht eintragen, das Element markieren und **Commit**.

![Quellcodeverwaltung mit einer offenen Änderung am Notebook](assets/demo/img/20-git-commit.png)
*Quellcodeverwaltung mit einer offenen Änderung am Notebook*

![Der Commit in Azure DevOps: Notebooks liegen als lesbare .py-Datei im Repository, Änderungen sind zeilengenau sichtbar](assets/demo/img/22-devops-diff.png)
*Der Commit in Azure DevOps: Notebooks liegen als lesbare .py-Datei im Repository, Änderungen sind zeilengenau sichtbar*

Die Pipeline erkennt den Unterschied sofort: In Test steht das Notebook auf *Unterscheidet sich von der Quelle*. Nur dieses Element markieren und bereitstellen, danach zeigt Production den Unterschied gegenüber Test.

![Vergleich Development gegen Test nach dem Commit: nur das Notebook ist anders](assets/demo/img/23-pipeline-unterschied.png)
*Vergleich Development gegen Test nach dem Commit: nur das Notebook ist anders*

{: .highlight }
> **Diskussionspunkt:** Wer gibt Production frei? Bereitstellen darf, wer Admin der Pipeline und mindestens Mitwirkender in Quell- und Ziel-Workspace ist. Für ein Vier-Augen-Prinzip den Schritt Test → Production über eine Azure-DevOps-Release-Pipeline mit Genehmigung und den Fabric REST APIs automatisieren (siehe oben).

Quellen: [Microsoft Learn – Get started with deployment pipelines](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/get-started-with-deployment-pipelines), [Microsoft Learn – Create deployment rules](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/create-rules), [Microsoft Learn – Get started with Git integration](https://learn.microsoft.com/fabric/cicd/git-integration/git-get-started).

## Massendaten in Dev und Test

SAP-Bestände sind groß. Drei Muster helfen, Dev und Test bezahlbar zu halten:

| Muster | Umsetzung | Effekt |
|---|---|---|
| **Shortcut statt Kopie** | Test-Lakehouse verweist per Shortcut auf Bronze der Produktion (nur lesend, Rechte prüfen) | Kein doppelter Speicher, aber Produktivdaten in Test, Datenschutz beachten |
| **Teilmenge laden** | Parameter in Pipelines: in Dev nur ein Monat, ein Werk oder eine Stichprobe | Kleine Kapazität reicht |
| **Getrennte Kapazität für Dev/Test** | Kleine Pay-as-you-go-Kapazität, nachts und am Wochenende **pausiert** | Entwicklung belastet Produktion nicht |

Weitere Punkte für große Datenmengen:

- **Partitionierung** und **V-Order** bei Delta-Tabellen, regelmäßig `OPTIMIZE` und `VACUUM`.
- **Inkrementelle Ladung** (Delta aus SAP, Wasserzeichen) statt Vollladung.
- **Direct Lake** statt Import, damit Modelle nicht stündlich große Datenmengen kopieren.
- Ladefenster außerhalb der Berichtsspitzen, damit Smoothing greift.

Quellen: [Microsoft Learn – Delta Lake table optimization and V-Order](https://learn.microsoft.com/fabric/data-engineering/delta-optimization-and-v-order), [Microsoft Learn – Lakehouse table maintenance](https://learn.microsoft.com/fabric/data-engineering/lakehouse-table-maintenance), [Microsoft Learn – Direct Lake overview](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview).
