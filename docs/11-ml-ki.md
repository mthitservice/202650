---
title: 11. ML und KI-Analyse
nav_order: 10.2
---

# 11. ML und KI-Analyse in Fabric
{: .no_toc }

Welche Möglichkeiten gibt es, mit den Gold-Daten Machine Learning und KI-gestützte Analysen zu machen, und wer bezahlt die Rechenleistung?

1. TOC
{:toc}

## Kurzantwort zur Kapazität

{: .important }
> **ML in Fabric nutzt die Fabric-Kapazität**, keine eigene Rechenleistung. Training läuft auf Spark, Modell-Endpunkte und KI-Funktionen verbrauchen ebenfalls Kapazitätseinheiten (CU). Wer Spark-Last von der Kapazität trennen will, schaltet **Autoscale Billing for Spark** ein: Dann wird Spark nutzungsbasiert abgerechnet und belastet die Kapazität nicht mehr.

| Baustein | Rechenleistung | Abrechnung |
|---|---|---|
| Notebooks, Training, AutoML (Spark) | Spark-Pool der Kapazität | **1 CU = 2 Spark-vCores**; Verbrauch zählt gegen die Kapazität (Glättung, Bursting) |
| Spark mit **Autoscale Billing** | Serverless Spark | Pay-as-you-go pro vCore-Stunde, getrennt von der Kapazität |
| MLflow-Experimente und Modelle (Items) | Nur Speicher in OneLake | OneLake-Speicher |
| **Modell-Endpunkte** (Echtzeit-Vorhersage) | Von Fabric verwaltete Knoten | **5 CU-Sekunden pro Sekunde und Knoten**, Ruhemodus bei Inaktivität |
| Batch-Scoring mit `PREDICT` | Spark | wie Notebooks |
| **KI-Funktionen** (`ai.classify`, `ai.summarize` …) | Fabric-gehostete Sprachmodelle | Kapazität, Zähler **Copilot and AI** (tokenbasiert) |
| Data Agent, Copilot | Fabric-gehostete Sprachmodelle | Kapazität, Zähler **Copilot and AI**; nicht auf Trial, ab F2 |

Für die Planung heißt das: Ein großes Trainingslauf-Notebook kann die Kapazität genauso auslasten wie ein Ladeprozess. Trainings deshalb in Randzeiten legen, eine eigene Kapazität für Data Science nutzen oder Autoscale Billing einschalten. Die **Capacity Metrics App** zeigt den Verbrauch je Item.

Quellen: [Microsoft Learn – Spark compute configuration (Capacity und vCores)](https://learn.microsoft.com/fabric/data-engineering/spark-compute), [Microsoft Learn – Autoscale Billing for Spark](https://learn.microsoft.com/fabric/data-engineering/autoscale-billing-for-spark-overview), [Microsoft Learn – Model endpoints](https://learn.microsoft.com/fabric/data-science/model-endpoints), [Microsoft Learn – AI functions overview](https://learn.microsoft.com/fabric/data-science/ai-functions/overview).

## Werkzeuge im Überblick

| Werkzeug | Wofür | Wer nutzt es |
|---|---|---|
| **Notebooks mit Python, scikit-learn, SynapseML** | Eigene Modelle, z. B. Absatzprognose je Werk | Data Scientist |
| **MLflow-Experimente** | Läufe, Parameter und Metriken automatisch protokollieren (Autologging) | Data Scientist |
| **ML-Modelle** (Item) | Versionierte Modelle, Batch-Scoring mit `PREDICT`, optional Endpunkt | Data Scientist, Data Engineer |
| **AutoML** (FLAML, Assistent) | Modell- und Parameterwahl automatisch | Analyst mit Python-Grundlagen |
| **Semantic Link** (`sempy`) | Measures und Tabellen eines semantischen Modells in Python lesen | Analyst, BI-Team |
| **KI-Funktionen** | Texte klassifizieren, zusammenfassen, übersetzen, Stimmung erkennen, direkt auf DataFrames | Data Engineer, Analyst |
| **Data Agent** | Fragen in natürlicher Sprache an Lakehouse, Warehouse oder Modell | Fachbereich (siehe [Kapitel 8](08-copilot.html)) |

Typische Anwendungsfälle im Szenario mit Zentrale und zwei Standorten:

- **Absatz- und Umsatzprognose** je Werk und Materialgruppe aus `fakt_umsatz`.
- **Ausreißer** bei Preisen oder Mengen erkennen, bevor sie in Berichte gehen.
- **Freitexte** aus SAP (z. B. Reklamationsgründe) mit KI-Funktionen klassifizieren.

Das Ergebnis landet als eigene Gold-Tabelle (z. B. `fakt_prognose`) im Lakehouse und wird wie jede andere Tabelle im semantischen Modell genutzt. Die Standorte sehen Prognosen dann über dieselbe Zeilensicherheit.

Quellen: [Microsoft Learn – Data Science in Microsoft Fabric](https://learn.microsoft.com/fabric/data-science/data-science-overview), [Microsoft Learn – Machine learning experiments](https://learn.microsoft.com/fabric/data-science/machine-learning-experiment), [Microsoft Learn – Score models with PREDICT](https://learn.microsoft.com/fabric/data-science/model-scoring-predict), [Microsoft Learn – AutoML in Fabric](https://learn.microsoft.com/fabric/data-science/automated-ml-fabric), [Microsoft Learn – Semantic link](https://learn.microsoft.com/fabric/data-science/semantic-link-overview).

## Rollen und Ablage

- ML-Notebooks, Experimente und Modelle gehören in den **Dev-Workspace der Zentrale** und laufen über dieselbe Bereitstellungspipeline wie die Ladeprozesse (siehe [Kapitel 7](07-devops.html) und [Kapitel 10](10-entwicklung-betrieb.html)).
- Data Scientists brauchen **Contributor** in Dev. In Test und Prod laufen die Notebooks geplant, nicht interaktiv.
- Prognosetabellen sind Gold-Tabellen. Dafür gelten dieselben Regeln wie für jede andere Gold-Tabelle, auch bei Schemaänderungen.

## Praxis: Umsatzprognose in der Demo

Ein kleines Notebook im Dev-Workspace `ZEN-Demo` sagt den Monatsumsatz je Werk voraus. Es ist bewusst einfach gehalten (lineare Regression), damit der **Ablauf** im Vordergrund steht: Daten aus Gold, Training, Protokoll in MLflow, registriertes Modell, Ergebnis zurück nach Gold.

### Schritt 1: Daten vorbereiten

Neues Notebook `NB_02_ML_Umsatzprognose`, `LH_Gold` als Datenelement hinzufügen. Die erste Zelle verdichtet `fakt_umsatz` auf Monat und Werk.

![Monatsumsatz je Werk aus Gold](assets/demo/img/40-ml-daten.png)
*Monatsumsatz je Werk aus Gold*

```python
import pandas as pd
df = spark.sql("""SELECT Werk, trunc(Auftragsdatum, 'MM') AS Monat, SUM(Nettowert) AS Umsatz
                  FROM LH_Gold.fakt_umsatz
                  WHERE Auftragsdatum < '2026-12-01'
                  GROUP BY Werk, trunc(Auftragsdatum, 'MM')""").toPandas()
df["Monat"] = pd.to_datetime(df["Monat"])
df["t"] = df["Monat"].dt.year * 12 + df["Monat"].dt.month
X = pd.get_dummies(df[["t", "Werk"]], columns=["Werk"], dtype=int)
train = df["Monat"] < "2026-06-01"
```

### Schritt 2: Trainieren und protokollieren

```python
import mlflow, mlflow.sklearn
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_percentage_error
mlflow.set_experiment("EXP_Umsatzprognose")
run = mlflow.start_run(run_name="lineare_regression")
model = LinearRegression().fit(X[train], df.loc[train, "Umsatz"])
mape = mean_absolute_percentage_error(df.loc[~train, "Umsatz"], model.predict(X[~train]))
mlflow.log_metric("mape_test", mape)
mlflow.sklearn.log_model(model, "model", registered_model_name="ML_Umsatzprognose", input_example=X.head(2))
mlflow.end_run()
df["Prognose"] = model.predict(X)
spark.createDataFrame(df[["Werk", "Monat", "Umsatz", "Prognose"]]).write.mode("overwrite") \
    .option("overwriteSchema", "true").saveAsTable("LH_Gold.fakt_prognose")
```

![Training mit MLflow: Experiment angelegt, Modell als neue Version registriert, 10,5 % Abweichung im Testzeitraum](assets/demo/img/42-ml-ergebnis.png)
*Training mit MLflow: Experiment angelegt, Modell als neue Version registriert, 10,5 % Abweichung im Testzeitraum*

{: .note }
> **Aus der Demo gelernt:** Der erste Lauf hatte eine Abweichung von fast 300 %. Ursache war der **laufende Monat**, der in den Testdaten nur wenige Tage enthält. Erst der Filter `Auftragsdatum < '2026-12-01'` brachte das Modell auf rund 10 %. Datenaufbereitung schlägt Algorithmus.

### Schritt 3: Ergebnis prüfen

Im Workspace sind zwei neue Elemente entstanden: das **Experiment** `EXP_Umsatzprognose` mit beiden Läufen und das **ML-Modell** `ML_Umsatzprognose` in Version 2. Im Experiment lassen sich Läufe vergleichen und Metriken, Eingabeschema und Quelle (das Notebook) nachvollziehen.

![Experiment mit zwei Läufen, Metrik mape_test und Verweis auf Modellversion 2](assets/demo/img/43-ml-experiment.png)
*Experiment mit zwei Läufen, Metrik mape_test und Verweis auf Modellversion 2*

Die Prognose liegt als normale Tabelle `fakt_prognose` in `LH_Gold` und kann wie jede andere Gold-Tabelle in ein semantisches Modell aufgenommen werden.

![Tabelle fakt_prognose in LH_Gold: Ist-Umsatz und Prognose je Werk und Monat](assets/demo/img/44-ml-prognose-gold.png)
*Tabelle fakt_prognose in LH_Gold: Ist-Umsatz und Prognose je Werk und Monat*

**Kapazität in der Demo:** Beide Zellen liefen auf der Spark-Sitzung der Trial-Kapazität, zusammen gut eine Minute. Training kleiner Modelle ist damit kaum spürbar. Teuer wird es bei großen Datenmengen, vielen Läufen (Hyperparameter-Suche, AutoML) oder dauerhaft aktiven Modell-Endpunkten.
