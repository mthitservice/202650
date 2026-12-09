# Notebook 02 – Bronze -> Silber -> Gold
# Standard-Lakehouse: LH_Gold. LH_Bronze und LH_Silber liegen im selben Workspace und werden über ihren Namen angesprochen.
from pyspark.sql import functions as F

b = lambda t: spark.read.table(f"LH_Bronze.sap_{t}")

# Silber: SAP-Feldnamen in Fachbegriffe übersetzen, Typen bereinigen
werk = b("t001w").select(F.col("WERKS").alias("Werk"), F.col("NAME1").alias("Werksname"), F.col("ORT01").alias("Ort"))
kunde = b("kna1").select(F.col("KUNNR").alias("Kundennummer"), F.col("NAME1").alias("Kundenname"),
                         F.col("ORT01").alias("Ort"), F.col("KTOKD").alias("Kontengruppe"))
material = b("mara").select(F.col("MATNR").alias("Materialnummer"), F.col("MAKTX").alias("Materialtext"),
                            F.col("MATKL").alias("Warengruppe"), F.col("MTART").alias("Materialart"))
kopf = b("vbak").select(F.col("VBELN").alias("Auftrag"), F.col("ERDAT").alias("Auftragsdatum"),
                        F.col("KUNNR").alias("Kundennummer"), F.col("VKORG").alias("Verkaufsorganisation"))
pos = b("vbap").select(F.col("VBELN").alias("Auftrag"), F.col("POSNR").alias("Position"),
                       F.col("MATNR").alias("Materialnummer"), F.col("WERKS").alias("Werk"),
                       F.col("KWMENG").alias("Menge"), F.col("NETWR").alias("Nettowert"))
for name, df in {"werk":werk, "kunde":kunde, "material":material, "auftrag_kopf":kopf, "auftrag_position":pos}.items():
    df.write.mode("overwrite").format("delta").saveAsTable(f"LH_Silber.{name}")

# Gold: Sternschema
s = lambda t: spark.read.table(f"LH_Silber.{t}")
fakt = (s("auftrag_position").join(s("auftrag_kopf"), "Auftrag")
        .select("Auftrag","Position","Auftragsdatum","Kundennummer","Materialnummer","Werk","Menge","Nettowert"))
datum = (fakt.select(F.col("Auftragsdatum").alias("Datum")).distinct()
         .withColumn("Jahr", F.year("Datum")).withColumn("Monat", F.month("Datum"))
         .withColumn("JahrMonat", F.date_format("Datum", "yyyy-MM")))
for name, df in {"fakt_umsatz":fakt, "dim_kunde":s("kunde"), "dim_material":s("material"),
                 "dim_werk":s("werk"), "dim_datum":datum}.items():
    df.write.mode("overwrite").format("delta").option("overwriteSchema","true").saveAsTable(f"LH_Gold.{name}")
    print(name, df.count())
