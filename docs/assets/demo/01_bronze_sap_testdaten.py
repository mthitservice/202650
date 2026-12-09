# Notebook 01 – Fiktive SAP-Testdaten nach Bronze schreiben
# Standard-Lakehouse: LH_Bronze (Workspace ZEN-Demo)
# Alle Werte sind frei erfunden. Keine echten Kunden- oder Firmendaten.
import random, datetime
from pyspark.sql import Row

random.seed(42)
MANDT = "100"

# T001W – Werke (2 Standorte)
t001w = [Row(MANDT=MANDT, WERKS="1000", NAME1="Werk Nord", ORT01="Musterstadt Nord", LAND1="DE"),
         Row(MANDT=MANDT, WERKS="2000", NAME1="Werk Süd",  ORT01="Musterstadt Süd",  LAND1="DE")]

# KNA1 – Kunden
orte = ["Berlin","Hamburg","München","Köln","Leipzig","Dresden","Stuttgart","Hannover"]
kna1 = [Row(MANDT=MANDT, KUNNR=f"{100000+i:010d}", NAME1=f"Musterkunde {i:03d} GmbH",
            ORT01=random.choice(orte), LAND1="DE", KTOKD=random.choice(["0001","0002"]))
        for i in range(1, 201)]

# MARA – Materialien
gruppen = {"PUMP":"Pumpen","VENT":"Ventile","MOTR":"Motoren","ERSA":"Ersatzteile"}
mara = []
for i in range(1, 101):
    mg = random.choice(list(gruppen))
    mara.append(Row(MANDT=MANDT, MATNR=f"{mg}-{i:05d}", MTART=random.choice(["FERT","HAWA"]),
                    MATKL=mg, MEINS="ST", BRGEW=round(random.uniform(0.5, 120), 2), GEWEI="KG",
                    MAKTX=f"{gruppen[mg]} Typ {i:03d}"))

# VBAK / VBAP – Verkaufsbelege Kopf/Position
vbak, vbap = [], []
start = datetime.date(2025, 1, 1)
for n in range(1, 5001):
    vbeln = f"{n:010d}"
    werks = random.choices(["1000","2000"], weights=[60, 40])[0]
    vkorg = "1000" if werks == "1000" else "2000"
    erdat = start + datetime.timedelta(days=random.randint(0, 699))
    kunnr = random.choice(kna1).KUNNR
    netwr_kopf = 0.0
    for p in range(1, random.randint(1, 5) + 1):
        m = random.choice(mara)
        menge = random.randint(1, 50)
        preis = round(random.uniform(20, 2500), 2)
        netwr = round(menge * preis, 2)
        netwr_kopf += netwr
        vbap.append(Row(MANDT=MANDT, VBELN=vbeln, POSNR=f"{p*10:06d}", MATNR=m.MATNR,
                        WERKS=werks, KWMENG=float(menge), VRKME="ST", NETWR=netwr, WAERK="EUR"))
    vbak.append(Row(MANDT=MANDT, VBELN=vbeln, ERDAT=erdat, AUART="TA", VKORG=vkorg,
                    VTWEG="10", SPART="00", KUNNR=kunnr, NETWR=round(netwr_kopf, 2), WAERK="EUR"))

for name, rows in {"t001w":t001w, "kna1":kna1, "mara":mara, "vbak":vbak, "vbap":vbap}.items():
    spark.createDataFrame(rows).write.mode("overwrite").format("delta").saveAsTable(f"sap_{name}")
    print(name, len(rows))
