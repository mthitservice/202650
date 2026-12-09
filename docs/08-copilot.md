---
title: 8. Copilot und semantische Modelle
nav_order: 9
---

# 8. Copilot und semantische Modelle

## Voraussetzungen

- Copilot in Power BI und Fabric braucht eine **bezahlte Fabric-Kapazität ab F2** (oder Power BI Premium P1). **Testkapazitäten** und reine **Pro-Lizenzen ohne Kapazität** reichen nicht.
- Pro-Nutzer können Copilot verwenden, wenn der Workspace einer passenden Kapazität zugewiesen ist.
- Mit einer **Fabric Copilot Capacity** lässt sich der Copilot-Verbrauch auf eine eigene Kapazität buchen.
- Abfragen, die Copilot gegen ein semantisches Modell stellt, werden der **Kapazität des Modells** berechnet.

Quellen: [Microsoft Learn – Copilot in Power BI introduction](https://learn.microsoft.com/power-bi/create-reports/copilot-introduction), [Microsoft Learn – Enable Copilot in Power BI](https://learn.microsoft.com/power-bi/create-reports/copilot-enable-power-bi), [Microsoft Learn – Enable Copilot in Fabric](https://learn.microsoft.com/fabric/fundamentals/copilot-enable-fabric), [Microsoft Learn – Fabric Copilot capacity](https://learn.microsoft.com/fabric/enterprise/fabric-copilot-capacity).

## Modelle Copilot-fähig machen

| Maßnahme | Warum |
|---|---|
| Sprechende Tabellen- und Spaltennamen (keine SAP-Technamen wie `MATNR`, `WERKS`) | Copilot versteht Fachsprache, keine BW-Feldnamen |
| Beschreibungen an Tabellen, Spalten und Measures | Fließen in die Antworten ein |
| Sternschema im Gold-Layer | Eindeutige Beziehungen, weniger Fehlinterpretationen |
| Synonyme und „Prep data for AI“ (KI-Anweisungen, KI-Datenschema) | Steuert, welche Felder Copilot nutzt |
| Modell zertifizieren | Abteilungen und Copilot finden die verlässliche Quelle |

Quelle: [Microsoft Learn – Optimize your semantic model for Copilot](https://learn.microsoft.com/power-bi/create-reports/copilot-evaluate-data).

{: .highlight }
> **Bezug zum Szenario:** Die Übersetzung von SAP-Feldnamen in Fachbegriffe passiert am besten im **Silber-Layer** der Zentrale. Dann profitieren alle Standorte und Copilot gleichermaßen.

## Microsoft 365 Copilot fragt semantische Modelle ab (Fabric IQ)

Nicht nur Copilot in Power BI, auch **Microsoft 365 Copilot Chat** beantwortet Fragen aus Power-BI-Inhalten. Microsoft nennt das **Fabric IQ in Microsoft 365 Copilot Chat**, die Funktion ist allgemein verfügbar (GA).

- Copilot sucht selbst passende Berichte und nutzt die **semantischen Modelle** darunter. Man muss keinen Bericht nennen.
- **Zeilen- und Objektsicherheit (RLS, OLS)** des Modells gelten. Jeder sieht nur Daten, für die er berechtigt ist. Vertraulichkeitsbezeichnungen und DLP werden beachtet.
- Antworten beruhen auf der **letzten erfolgreichen Aktualisierung**, nicht auf Echtzeitdaten. Paginierte Berichte, Dashboards und Apps werden nicht unterstützt.

| Einstiegspunkt | Lizenz laut Microsoft |
|---|---|
| Microsoft-365-Copilot-App bzw. Web | **Microsoft 365 Copilot (Premium-Lizenz)** |
| Copilot-Einstiegspunkte in Power BI und Fabric | Einfachere Lizenzen genügen (Details auf der Lizenzseite) |
| In jedem Fall | Power-BI-Berechtigung auf Bericht bzw. Modell und lizenzierter Zugriff darauf |

Tenant-Einstellungen: im Microsoft 365 Admin Center **„Fabric data available in M365 Copilot“** (standardmäßig an), im Fabric-Adminportal **„Share Fabric data with your Microsoft 365 services“**. Die Verarbeitung erfolgt in den USA oder der EU.

{: .highlight }
> **Bezug zum Szenario:** Die Arbeit am Silber- und Gold-Layer (Fachbegriffe, Sternschema, Beschreibungen, RLS je Standort) zahlt sich hier doppelt aus. Dasselbe Modell bedient Power BI, Copilot in Power BI und Microsoft 365 Copilot, und die Standortrolle aus [Kapitel 9](09-demo-nachbau.html) gilt überall.

Quelle: [Microsoft Learn – Fabric IQ in Microsoft 365 Copilot Chat](https://learn.microsoft.com/fabric/iq/connectors/microsoft-365-copilot-overview).

### Praxistest mit der Demo

Getestet im Dezember 2026 mit dem Modell `SM_ST1_Umsatz` aus [Kapitel 9](09-demo-nachbau.html), Konto mit **Microsoft 365 Copilot (Premium)**. Das Modell liegt auf einer **Fabric-Testkapazität**. Das hat gereicht: Copilot in Fabric (ab F2) ist für diesen Weg nicht nötig.

**Frage 1** unter m365.cloud.microsoft im Copilot-Chat: *„Wie hoch ist der Umsatz je Werk im Power-BI-Modell SM_ST1_Umsatz?“* Die Summe stimmt auf den Cent mit dem Bericht `RPT_ST1_Umsatz` überein. Unter der Antwort verlinkt Copilot das Modell.

![Microsoft 365 Copilot fragt das Direct-Lake-Modell ab: Umsatz je Werk](assets/demo/img/24-m365-umsatz-je-werk.png)
*Microsoft 365 Copilot fragt das Direct-Lake-Modell ab: Umsatz je Werk*

**Frage 2** ohne Modellnamen: *„Welche Warengruppe hatte 2026 im Werk Süd den höchsten Umsatz, und wie verteilt sich der Umsatz auf die Monate?“* Copilot übersetzt „Werk Süd“ selbst in Werk 2000. Möglich ist das, weil `dim_werk` den Werksnamen als Spalte führt. Gefiltert wird über Jahr, Werk und Warengruppe, und die Antwort nennt die verwendeten Filter.

![Fachbegriff statt Schlüssel: Copilot ordnet Werk Süd dem Werk 2000 zu](assets/demo/img/25-m365-warengruppe.png)
*Fachbegriff statt Schlüssel: Copilot ordnet Werk Süd dem Werk 2000 zu*

![Monatswerte mit Quellenangabe: Modell und gesetzte Filter](assets/demo/img/25b-m365-monate.png)
*Monatswerte mit Quellenangabe: Modell und gesetzte Filter*

{: .warning }
> Im Test war der Benutzer **Workspace-Admin** und sah deshalb beide Werke. Ein Leser mit der Rolle *Standort 1* bekäme nur Werk 1000 zu sehen, denn RLS gilt auch in Copilot. Für die Vorführung einen Testbenutzer als *Viewer* mit Rollenzuordnung anlegen.

### Kann Microsoft 365 Copilot einen Bericht bauen?

**Nein, nicht im Power-BI-Sinn.** Getestet mit *„Erstelle daraus ein Liniendiagramm … und lege einen Power-BI-Bericht an“*:

1. Statt eines Diagramms lieferte Copilot Text und Tabellen. Das Diagramm wurde im Chat nicht angezeigt, nur ein Platzhalter.
2. Auf *„Lege den Bericht im Arbeitsbereich ST1-Demo an“* startete Copilot eine Aufgabe. Das Ergebnis: Die Power-BI-Anbindung erlaubt **nur lesende Zugriffe**. Es wurde **nichts gespeichert**, stattdessen kam eine Anleitung für das Visual im vorhandenen Bericht.

![Diagrammwunsch im Chat: Analyse als Text, kein Visual](assets/demo/img/26-m365-diagramm.png)
*Diagrammwunsch im Chat: Analyse als Text, kein Visual*

![Copilot startet eine Aufgabe zum Anlegen des Berichts](assets/demo/img/27-m365-bericht-aufgabe.png)
*Copilot startet eine Aufgabe zum Anlegen des Berichts*

![Ergebnis: Die Power-BI-Anbindung ist nur lesend, im Workspace wurde nichts geändert](assets/demo/img/28-m365-bericht-ergebnis.png)
*Ergebnis: Die Power-BI-Anbindung ist nur lesend, im Workspace wurde nichts geändert*

Das passt zur Dokumentation: Fabric IQ in Microsoft 365 Copilot ruft Werte ab, filtert, vergleicht und fasst zusammen. Berichte erstellt es nicht.

| | Microsoft 365 Copilot (Fabric IQ) | Copilot in Power BI |
|---|---|---|
| Fragen an Modell und Bericht | ja | ja |
| Antwort als | Text und Tabellen, kombinierbar mit Mails, Chats und Dateien | Text, Visuals, Zusammenfassungen |
| **Berichtsseite erstellen oder ändern** | **nein**, nur lesend | **ja**, in der Bearbeitungsansicht |
| Lizenz und Kapazität | Microsoft 365 Copilot (Premium) plus Leserecht auf das Modell. Copilot in Fabric ist nicht nötig, im Test genügte die Testkapazität. | Copilot in Fabric aktiviert, **bezahlte Kapazität ab F2 oder P1**, keine Testkapazität. Q&A am Modell an, Bearbeitungsrecht am Bericht. |

{: .highlight }
> **Für den Kurs:** Microsoft 365 Copilot ist das Werkzeug für **Fachanwender**, die schnell eine Zahl brauchen. Den Bericht baut das **BI-Team** mit Copilot in Power BI auf bezahlter Kapazität, oder klassisch von Hand.

Quellen: [Microsoft Learn – Fabric IQ in Microsoft 365 Copilot Chat](https://learn.microsoft.com/fabric/iq/connectors/microsoft-365-copilot-overview), [Microsoft Learn – Create and edit Power BI reports with Copilot](https://learn.microsoft.com/power-bi/create-reports/copilot-create-reports), [Microsoft Learn – Copilot for Power BI overview](https://learn.microsoft.com/power-bi/create-reports/copilot-introduction).

### Fabric Data Agent in Microsoft 365 Copilot

Ein **Fabric Data Agent** (über Warehouse, Lakehouse, semantisches Modell, KQL-Datenbank, gespiegelte Datenbank oder Ontologie) lässt sich beim Veröffentlichen mit **„Publish to Agent Store“** in Microsoft Copilot bereitstellen. Nutzer chatten dann direkt mit dem Agenten oder rufen ihn per @-Erwähnung auf.

- Voraussetzungen: bezahlte Kapazität **ab F2** (oder P1), Copilot-Lizenz oder Office-365-Abonnement, gleicher Tenant, Lesezugriff auf die Datenquellen.
- **Zeilen- und Spaltensicherheit** werden vollständig beachtet.
- Microsoft weist darauf hin, dass Antworten des Agenten die Compliance-Grenze bzw. Region von Fabric verlassen können.
- Ohne veröffentlichten Agenten beantwortet Copilot Chat keine Fragen über Data Agents oder Ontologien.

Quelle: [Microsoft Learn – Consume a data agent from Microsoft Copilot](https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-365-copilot).

## Demo: Copilot im Szenario vorführen

Die Demo zeigt Copilot entlang des Datenflusses, vom Warehouse bis zum Bericht. Sie dauert etwa 30 Minuten und läuft auf einer bezahlten Kapazität ab F2 (in einer Testkapazität ist Copilot nicht verfügbar).

### Vorbereitung (Administration)

1. Im Admin-Portal die Tenant-Einstellung **„Benutzer können Copilot und andere Features verwenden, die auf Azure OpenAI basieren“** aktivieren.
2. Die **Datenverarbeitungsregion** prüfen. Microsoft nennt je Funktion unterschiedliche Regionen: Copilot im Data Warehouse ist laut Dokumentation außerhalb der USA und Frankreichs standardmäßig aus, Power-BI-Datenantworten in Microsoft 365 Copilot werden in den USA oder der EU verarbeitet. Wo nötig, die Einstellung aktivieren, dass **an Azure OpenAI gesendete Daten außerhalb der geografischen Region verarbeitet werden dürfen**. Das ist ein Datenschutzthema, das man mit den Teilnehmenden ansprechen sollte.
3. Workspace der Gold-Schicht einer F-Kapazität zuweisen.

Quellen: [Learn – Enable Copilot in Fabric](https://learn.microsoft.com/fabric/fundamentals/copilot-enable-fabric), [Learn – Copilot in Fabric Data Warehouse](https://learn.microsoft.com/fabric/data-warehouse/copilot), [Learn – Copilot in Fabric overview](https://learn.microsoft.com/fabric/fundamentals/copilot-fabric-overview).

### Schritt 1 – Copilot im Warehouse (Gold-Schicht)

Im SQL-Abfrage-Editor des Gold-Warehouse den Copilot-Chat öffnen und fragen:

> *„Erstelle eine Sicht, die den Umsatz je Standort, Monat und Produktgruppe aus den Tabellen FaktVerkauf, DimStandort und DimMaterial summiert.“*

Zeigen: Copilot kennt das Schema, schlägt T-SQL vor, man prüft und führt es selbst aus. Danach die Codevervollständigung beim Tippen zeigen.

Quelle: [Learn – Copilot in Fabric Data Warehouse (Vorschau)](https://learn.microsoft.com/fabric/data-warehouse/copilot).

### Schritt 2 – Copilot im Notebook (Silber-Schicht)

In einem Notebook am Silber-Lakehouse fragen:

> *„Lies die Tabelle sap_mara, benenne die Spalten MATNR, MTART und MATKL in Materialnummer, Materialart und Warengruppe um und speichere das Ergebnis als Delta-Tabelle dim_material.“*

Zeigen: Genau hier entsteht die Übersetzung von SAP-Technamen in Fachbegriffe, von der später Copilot in Power BI profitiert.

Quelle: [Learn – Copilot for Data Engineering and Data Science notebooks](https://learn.microsoft.com/fabric/data-engineering/copilot-notebooks-overview).

### Schritt 3 – Modell für Copilot vorbereiten („Prep data for AI“)

Am semantischen Modell (Direct Lake auf Gold):

1. **KI-Datenschema**: nur die Tabellen und Spalten auswählen, die Copilot nutzen soll (technische Schlüssel ausblenden).
2. **KI-Anweisungen**, zum Beispiel: *„Umsatz bedeutet immer Nettoumsatz in EUR. Das Geschäftsjahr beginnt am 1. Oktober.“*
3. **Verifizierte Antworten**: ein Visual als geprüfte Antwort auf typische Fragen hinterlegen, zum Beispiel „Umsatz je Standort“.

Quellen: [Learn – Prepare your data for AI (Vorschau)](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai), [Learn – Verified answers](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai-verified-answers).

### Schritt 4 – Bericht mit Copilot erstellen

Im Power-BI-Dienst einen neuen Bericht auf dem Modell anlegen, den Copilot-Bereich öffnen und eingeben:

> *„Erstelle eine Berichtsseite, die den Umsatz je Standort im Zeitverlauf und die Top-10-Warengruppen zeigt.“*

Danach im fertigen Bericht fragen:

> *„Fasse die wichtigsten Unterschiede zwischen Standort 1 und Standort 2 im letzten Quartal zusammen.“*

Quelle: [Learn – Create reports with Copilot](https://learn.microsoft.com/power-bi/create-reports/copilot-create-reports).

### Schritt 5 – Fragen an die Daten (eigenständiges Copilot-Erlebnis)

Im eigenständigen Copilot in Power BI (Vorschau) ohne geöffneten Bericht fragen:

> *„Wie hat sich der Umsatz von Standort 2 gegenüber dem Vorjahr entwickelt?“*

Zeigen: Copilot sucht passende Modelle und Berichte selbst. Zertifizierte Modelle und gute Beschreibungen entscheiden über die Qualität der Antwort. Danach dieselbe Frage einmal **ohne** KI-Anweisungen stellen und den Unterschied besprechen.

Quelle: [Learn – Standalone Copilot experience in Power BI (Vorschau)](https://learn.microsoft.com/power-bi/explore-reports/copilot-chat-with-data-standalone).

### Schritt 6 (optional) – Fabric Data Agent

Einen **Data Agent** auf Warehouse und Modell anlegen, mit eigenen Anweisungen und Beispielabfragen. So entsteht ein Frage-Antwort-Assistent nur für die SAP-Kennzahlen, der sich auch in Copilot Studio einbinden lässt. Voraussetzung ist ebenfalls eine bezahlte Kapazität ab F2.

Wer mag, veröffentlicht den Agenten anschließend in Microsoft 365 Copilot (siehe oben) und stellt dort dieselbe Frage.

Quelle: [Learn – Fabric data agent](https://learn.microsoft.com/fabric/data-science/concept-data-agent).

### Kosten während der Demo beobachten

Nach der Demo in der **Capacity Metrics App** zeigen, welche CU die Copilot-Anfragen verbraucht haben, und daran erinnern: Abfragen gegen das Modell zählen auf die Kapazität des Modells.

Quelle: [Learn – Capacity Metrics App](https://learn.microsoft.com/fabric/enterprise/metrics-app).

{: .warning }
> Viele Copilot-Funktionen sind als **Vorschau** gekennzeichnet und verändern sich schnell. Die Demo vor dem Kurs einmal durchspielen, Menünamen können abweichen.
