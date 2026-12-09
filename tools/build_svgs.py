"""Erzeugt alle Grafiken der Lernunterlage nach docs/assets/.

Aufruf:  python tools/build_svgs.py
"""
from pathlib import Path
from svgkit import (C, svg_open, svg_close, rect, text, lines, icon, arrow, pill, euro, item_tile)

OUT = Path(__file__).resolve().parent.parent / "docs" / "assets"
OUT.mkdir(parents=True, exist_ok=True)


def save(name, parts):
    (OUT / name).write_text("".join(parts), encoding="utf-8")
    print("geschrieben:", OUT / name)


def env_chips(x, y, w=68, gap=8):
    out = []
    for i, (lab, col) in enumerate([("Dev", "#7fb8ff"), ("Test", "#9a7cf0"), ("Prod", "#1a5fd0")]):
        out.append(pill(x + i * (w + gap), y, w, 24, lab, col, "#fff", 12))
    return "".join(out)


# ---------------------------------------------------------------------------
# 1) Fabric-Hierarchie
# ---------------------------------------------------------------------------
def fabric_hierarchie():
    W, H = 1600, 1010
    p = [svg_open(W, H, "Aufbau von Microsoft Fabric",
                  "Tenant, Domäne, Workspace, Items, OneLake und Kapazität – eigene Darstellung")]
    p.append(rect(0, 0, W, H, "url(#g-bg)", rx=0))
    p.append(text(40, 52, "Microsoft Fabric – wer organisiert, wer speichert, wer rechnet?", 28, 700))
    p.append(text(40, 82, "Eigene Darstellung nach Microsoft Learn (Fabric domains, OneLake overview, Fabric licenses)", 15, 400, C["muted"]))

    cx, cw = 560, 480
    rows = [
        (120, "fabric", "Microsoft Fabric", "Tenant", C["teal"], C["teal_l"],
         "Oberster Container der Organisation:", "eine Fabric-Instanz je Microsoft-Entra-Tenant.", "Fabric-Admin"),
        (270, "domain", "Domäne", "z. B. Zentrale · Standort 1 · Standort 2", C["purple"], C["purple_l"],
         "Gruppiert Workspaces nach Bereich oder Standort,", "Unterdomänen und delegierte Einstellungen möglich.", "Domänen-Admin"),
        (420, "users", "Workspace", "Zusammenarbeit · Rollen · Git · Bereitstellung", C["blue"], C["blue_l"],
         "Arbeitsbereich für Items und Berechtigungen", "(Admin, Member, Contributor, Viewer).", "Workspace-Admin"),
    ]
    for y, ic, t1, t2, col, bg, a1, a2, role in rows:
        p.append(rect(cx, y, cw, 112, "#fff", col, 18, 2, "shadow"))
        p.append(rect(cx, y, 10, 112, col, rx=5))
        p.append(icon(ic, cx + 34, y + 22, 68))
        p.append(text(cx + 124, y + 52, t1, 30, 700))
        p.append(text(cx + 124, y + 82, t2, 16, 500, C["muted"]))
        # Erläuterung rechts
        p.append(f'<path d="M{cx + cw} {y + 56} H{cx + cw + 50}" stroke="{C["line"]}" stroke-width="2" stroke-dasharray="4 4"/>')
        p.append(f'<circle cx="{cx + cw + 4}" cy="{y + 56}" r="4" fill="{col}"/>')
        p.append(rect(1090, y + 14, 470, 84, bg, None, 14))
        p.append(lines(1110, y + 49, [a1, a2], 15.5, 23))
        # Rolle links
        p.append(pill(330, y + 42, 190, 30, role, col, "#fff", 14))
        p.append(f'<path d="M520 {y + 57} H{cx}" stroke="{col}" stroke-width="2" stroke-dasharray="4 4"/>')
        if y < 420:
            p.append(arrow([(cx + cw / 2, y + 112), (cx + cw / 2, y + 148)], C["muted"], "arr-gray", 2, "5 4"))
    p.append(text(330, 108, "VERWALTET DURCH", 12.5, 700, C["muted"], ls=1.5))

    # Items
    p.append(rect(40, 575, 1520, 200, "none", "#9fc3f5", 22, 2, dash="6 6"))
    p.append(pill(64, 560, 230, 32, "Fabric-Items im Workspace", C["blue"], "#fff", 14.5))
    items = [("lakehouse", "Lakehouse"), ("warehouse", "Warehouse"), ("pipeline", "Pipeline / Copy Job"),
             ("notebook", "Notebook"), ("dataflow", "Dataflow Gen2"), ("mirror", "Gespiegelte DB"),
             ("model", "Semantisches Modell"), ("report", "Bericht")]
    tw, gap = 170, 18
    x0 = 40 + (1520 - (len(items) * tw + (len(items) - 1) * gap)) / 2
    for i, (ic, lab) in enumerate(items):
        x = x0 + i * (tw + gap)
        p.append(item_tile(x, 612, ic, lab, tw, 140, 68))
    p.append(arrow([(800, 532), (800, 572)], C["blue"], "arr-blue", 2.2, "5 4"))

    # Unten: OneLake, Kapazität, Hinweis
    p.append(arrow([(420, 778), (420, 812)], C["blue"], "arr-blue", 2.2, "5 4", both=True))
    p.append(arrow([(940, 778), (940, 812)], C["purple"], "arr-purple", 2.2, "5 4", both=True))
    p.append(rect(40, 815, 650, 150, "#fff", "#9fc3f5", 18, 2, "shadow"))
    p.append(icon("onelake", 70, 845, 90))
    p.append(text(185, 875, "OneLake", 28, 700, C["blue"]))
    p.append(lines(185, 905, ["Ein Data Lake für den ganzen Tenant,", "offenes Delta-Parquet-Format, Shortcuts."], 16, 23))
    p.append(rect(715, 815, 450, 150, "#fff", "#c6b3f5", 18, 2, "shadow"))
    p.append(icon("capacity", 740, 845, 90))
    p.append(text(850, 875, "Kapazität (F-SKU)", 26, 700, C["purple"]))
    p.append(lines(850, 905, ["Rechenleistung in Capacity Units,", "Workspaces zugewiesen."], 16, 23))
    p.append(rect(1190, 815, 370, 150, C["blue_l"], "#9fc3f5", 18, 1.5))
    p.append(f'<circle cx="1230" cy="890" r="20" fill="{C["blue"]}"/>' + text(1230, 898, "i", 24, 700, "#fff", "middle"))
    p.append(lines(1265, 862, ["Merksatz:", "Workspace organisiert,", "OneLake speichert,", "Kapazität rechnet."], 16, 24, weight=600))
    p.append(svg_close())
    save("fabric-hierarchie.svg", p)


# ---------------------------------------------------------------------------
# 2) SAP-Anbindungswege
# ---------------------------------------------------------------------------
def sap_wege():
    W, H = 1700, 1040
    p = [svg_open(W, H, "Integrationswege für SAP-Daten in Microsoft Fabric", "Integrationswege 1 bis 10 – eigene Darstellung")]
    p.append(rect(0, 0, W, H, "url(#g-bg)", rx=0))
    p.append(text(40, 52, "Integrationswege für SAP-Daten in Microsoft Fabric", 30, 700))
    p.append(text(40, 84, "Stand 9. Dezember 2026 – Nummern wie in der Vergleichsmatrix (Kapitel 2). Status, Lizenzen und Preise vor Entscheidungen prüfen", 15, 400, C["muted"]))
    for x, t in [(40, "SAP-QUELLEN"), (470, "BRÜCKE / ZWISCHENSCHRITT"), (1010, "MICROSOFT FABRIC")]:
        p.append(text(x, 130, t, 14, 700, C["muted"], ls=1.6))

    # Quellen
    p.append(rect(30, 145, 380, 860, "#fff", C["line"], 20, 1.5, "shadow"))
    src = [("sap", "SAP S/4HANA / ECC", "ERP, CDS-Views, Tabellen"),
           ("sap", "SAP BW / BW/4HANA", "InfoProvider, Open Hub"),
           ("sap", "SAP HANA", "Datenbank"),
           ("datasphere", "SAP Datasphere", "Replication Flows"),
           ("bdc", "SAP Business Data Cloud", "Datenprodukte")]
    ys = [170, 300, 430, 610, 800]
    for (ic, t1, t2), y in zip(src, ys):
        p.append(rect(50, y, 340, 104, C["sap_l"], "#b9cdf0", 16, 1.2))
        p.append(icon(ic, 66, y + 20, 64))
        p.append(text(145, y + 46, t1, 19, 700, C["sap"]))
        p.append(text(145, y + 72, t2, 14.5, 400, C["muted"]))
    # interne SAP-Pfeile zu Datasphere
    p.append(arrow([(70, 274), (70, 300)], C["sap"], "arr-sap", 0.001))
    p.append(f'<path d="M58 230 C 30 300, 30 560, 58 650" stroke="{C["sap"]}" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#arr-sap)"/>')
    p.append(f'<path d="M58 360 C 40 430, 40 560, 58 640" stroke="{C["sap"]}" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#arr-sap)"/>')

    # Brücke
    p.append(rect(440, 145, 480, 860, "#fff", C["line"], 20, 1.5, "shadow"))
    br = [(250, "gateway", "On-premises Data Gateway", "SAP Table, HANA, BW, Open Hub, OData;", "ABAP-Add-on schreibt in OneLake-Staging"),
          (560, "adls", "Azure Data Lake Storage Gen2", "Replication Flow, Premium Outbound", "Parquet, Initial + Delta (Staging)"),
          (800, "bdc", "SAP BDC Connect for Fabric", "Delta Sharing, Zero-Copy, bidirektional", "angekündigt – Status prüfen")]
    for y, ic, t1, a, b in br:
        p.append(rect(460, y, 440, 120, "#fff", "#c9d8ee", 16, 1.5, "shadow-s"))
        p.append(icon(ic, 478, y + 26, 66))
        p.append(text(560, y + 42, t1, 17.5, 700))
        p.append(lines(560, y + 70, [a, b], 14.5, 20, C["muted"]))

    # Fabric
    p.append(rect(980, 145, 690, 860, "#fff", "#9fdccc", 20, 2, "shadow"))
    p.append(icon("fabric", 1000, 160, 48))
    p.append(text(1056, 195, "Fabric-Workspace Zentrale", 20, 700, C["teal"]))
    fab = [(250, "pipeline", "Copy Job / Pipeline", "Snapshot oder Watermark"),
           (440, "pipeline", "Copy Job (Outbound)", "Insert / Update / Delete"),
           (580, "mirror", "Mirrored SAP", "schreibgeschützt, fortlaufend"),
           ]
    for y, ic, t1, t2 in fab:
        p.append(rect(1000, y, 300, 110, C["teal_l"], "#a8e3d6", 16, 1.2))
        p.append(icon(ic, 1015, y + 25, 60))
        p.append(text(1088, y + 50, t1, 17, 700))
        p.append(text(1088, y + 76, t2, 13.5, 400, C["muted"]))
    # Lakehouse / OneLake Ziel
    p.append(rect(1350, 250, 300, 440, C["blue_l"], "#9fc3f5", 18, 1.5))
    p.append(icon("lakehouse", 1450, 290, 100))
    p.append(text(1500, 430, "Bronze", 24, 700, C["blue"], "middle"))
    p.append(lines(1500, 462, ["Lakehouse / Warehouse", "Delta-Tabellen in OneLake"], 15, 21, C["muted"], anchor="middle"))
    p.append(icon("onelake", 1460, 540, 80))
    p.append(rect(1000, 820, 650, 110, "#fff", "#9fc3f5", 16, 1.5, "shadow-s"))
    p.append(icon("onelake", 1015, 840, 70))
    p.append(text(1100, 865, "OneLake-Shortcut auf Datenprodukte", 18, 700, C["blue"]))
    p.append(text(1100, 892, "keine Kopie, Abfragekosten beim Leser", 14.5, 400, C["muted"]))

    # Pfeile und Wegmarken
    def tag(x, y, l, col):
        r = 17 if len(l) < 2 else 24
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#fff" stroke-width="3" filter="url(#shadow-s)"/>' +
                text(x, y + 7, l, 18, 800, "#fff", "middle"))
    # C: Quellen -> Gateway -> Copy Job
    for y in (222, 352, 482):
        p.append(arrow([(390, y), (425, y), (425, 310), (458, 310)], C["blue"], "arr-blue", 2.4))
    p.append(arrow([(900, 305), (998, 305)], C["blue"], "arr-blue", 2.6))
    p.append(arrow([(1300, 305), (1348, 305)], C["blue"], "arr-blue", 2.6))
    p.append(tag(950, 305, "1-6", C["blue"]))
    # A/B: Datasphere -> ADLS -> Mirror / CopyJob
    p.append(arrow([(390, 662), (458, 620)], C["sap"], "arr-sap", 2.8))
    p.append(arrow([(900, 600), (940, 600), (940, 495), (998, 495)], C["purple"], "arr-purple", 2.6))
    p.append(arrow([(900, 635), (998, 635)], C["teal"], "arr-teal", 2.8))
    p.append(arrow([(1300, 495), (1348, 495)], C["purple"], "arr-purple", 2.6))
    p.append(arrow([(1300, 635), (1348, 635)], C["teal"], "arr-teal", 2.6))
    p.append(tag(965, 470, "7", C["purple"]))
    p.append(tag(965, 660, "8", C["teal"]))
    # D: BDC -> Connect -> OneLake
    p.append(arrow([(390, 852), (458, 860)], C["sap"], "arr-sap", 2.8, both=True))
    p.append(arrow([(900, 860), (998, 870)], C["orange"], "arr-orange", 2.8, "8 5", both=True))
    p.append(tag(950, 835, "10", C["orange"]))
    # E: Föderation zurück
    p.append(f'<path d="M1350 700 C 1250 760, 700 760, 392 690" fill="none" stroke="{C["muted"]}" stroke-width="2" stroke-dasharray="3 5" marker-end="url(#arr-gray)"/>')
    p.append(text(600, 772, "Föderation: Datasphere liest Fabric live", 13.5, 500, C["muted"]))

    # Kostenmarker
    p.append(euro(340, 612, "1"))
    p.append(euro(340, 802, "2"))
    p.append(euro(860, 562, "3"))
    p.append(euro(1268, 252, "4"))

    # Warnung ODP
    p.append(rect(460, 400, 440, 130, C["red_l"], "#f1a7a9", 16, 1.5))
    p.append(icon("warn", 476, 418, 50))
    p.append(text(540, 437, "9 · SAP CDC nur in Azure Data Factory", 16.5, 700, C["red"]))
    p.append(lines(540, 462, ["SAP-Hinweis 3255746: Security-Patch kann", "ODP-RFC von Drittclients blockieren.", "Nicht betroffen: 6, 8, 10. Lizenz prüfen."], 13.5, 19, C["ink"]))

    # Legende unten
    p.append(rect(30, 960, 1640, 0.1, "#fff"))
    p.append(svg_close())
    save("sap-anbindungswege.svg", p)


# ---------------------------------------------------------------------------
# 3) Architektur-Poster
# ---------------------------------------------------------------------------
def poster():
    W, H = 2400, 1700
    p = [svg_open(W, H, "Architektur-Poster: SAP-Daten in Microsoft Fabric",
                  "Musterarchitektur Zentrale plus zwei Standorte – eigene Darstellung")]
    p.append(rect(0, 0, W, H, "url(#g-bg)", rx=0))
    # Kopf
    p.append(rect(0, 0, W, 132, "#14213d", rx=0))
    p.append(icon("fabric", 40, 24, 84))
    p.append(text(140, 70, "SAP-Daten in Microsoft Fabric – Musterarchitektur", 44, 700, "#fff"))
    p.append(text(140, 108, "Zentrale + 2 Standorte · Medallion · OneLake-Shortcuts · Copilot · Azure DevOps · Kostenpunkte", 21, 400, "#c8d3ea"))
    # Legende Kopf
    lx = 1610
    p.append(arrow([(lx, 50), (lx + 60, 50)], C["sap"], "arr-sap", 3) + text(lx + 72, 56, "SAP-Datenfluss", 15, 500, "#e6ecf7"))
    p.append(arrow([(lx, 86), (lx + 60, 86)], "#7fb8ff", "arr-blue", 3) + text(lx + 72, 92, "Fabric-Datenfluss", 15, 500, "#e6ecf7"))
    p.append(arrow([(lx + 230, 50), (lx + 290, 50)], "#4fe0b5", "arr-teal", 3, "7 5") + text(lx + 302, 56, "OneLake-Shortcut", 15, 500, "#e6ecf7"))
    p.append(arrow([(lx + 230, 86), (lx + 290, 86)], "#ffa25c", "arr-orange", 3, "7 5") + text(lx + 302, 92, "Zero-Copy (BDC)", 15, 500, "#e6ecf7"))
    p.append(euro(lx + 470, 36, "n", 34) + text(lx + 515, 59, "Kostenpunkt", 15, 500, "#e6ecf7"))

    TOP = 160
    # ---- Spalte A: SAP ----
    ax, aw = 30, 410
    p.append(rect(ax, TOP, aw, 1150, "#fff", "#b9cdf0", 22, 1.8, "shadow"))
    p.append(icon("azure", ax + 20, TOP + 16, 40))
    p.append(text(ax + 70, TOP + 44, "SAP-Landschaft in Azure", 22, 700, C["sap"]))
    sap = [(TOP + 80, "sap", "SAP S/4HANA / ECC", ["ERP – Tabellen, CDS-Views"]),
           (TOP + 215, "sap", "SAP BW / BW/4HANA", ["InfoProvider, Open Hub"]),
           (TOP + 350, "sap", "SAP HANA", ["Datenbank, Calculation Views"]),
           (TOP + 520, "datasphere", "SAP Datasphere", ["Replication Flows,", "Premium Outbound Integration"]),
           (TOP + 700, "bdc", "SAP Business Data Cloud", ["Datenprodukte – die SAP-seitige", "Brücke von morgen"])]
    for y, ic, t, sub in sap:
        p.append(rect(ax + 20, y, aw - 40, 118, C["sap_l"], "#b9cdf0", 16, 1.2))
        p.append(icon(ic, ax + 36, y + 24, 70))
        p.append(text(ax + 122, y + 48, t, 20, 700, C["sap"]))
        p.append(lines(ax + 122, y + 76, sub, 15, 20, C["muted"]))
    p.append(f'<path d="M{ax + 28} {TOP + 140} C {ax + 4} {TOP + 300}, {ax + 4} {TOP + 480}, {ax + 28} {TOP + 570}" stroke="{C["sap"]}" stroke-width="2.4" fill="none" marker-end="url(#arr-sap)"/>')
    p.append(f'<path d="M{ax + 30} {TOP + 280} C {ax + 14} {TOP + 380}, {ax + 14} {TOP + 480}, {ax + 30} {TOP + 556}" stroke="{C["sap"]}" stroke-width="2.4" fill="none" marker-end="url(#arr-sap)"/>')
    p.append(arrow([(ax + aw / 2, TOP + 638), (ax + aw / 2, TOP + 698)], C["sap"], "arr-sap", 2.4, "5 4"))
    p.append(text(ax + aw / 2 + 12, TOP + 674, "Weiterentwicklung", 13.5, 500, C["muted"]))
    p.append(euro(ax + aw - 62, TOP + 506, "1", 36))
    p.append(euro(ax + aw - 62, TOP + 686, "2", 36))
    # Warnbox
    p.append(rect(ax + 20, TOP + 860, aw - 40, 170, C["red_l"], "#f1a7a9", 16, 1.5))
    p.append(icon("warn", ax + 36, TOP + 880, 54))
    p.append(text(ax + 104, TOP + 900, "ODP-RFC für Drittclients", 18, 700, C["red"]))
    p.append(text(ax + 104, TOP + 924, "eingeschränkt", 18, 700, C["red"]))
    p.append(lines(ax + 40, TOP + 962, ["SAP-Hinweis 3255746: Security-Patch kann", "ODP-RFC-Aufrufe (z. B. ADF SAP CDC)", "blockieren. SAP-Lizenzrechte prüfen."], 14.5, 20))
    p.append(rect(ax + 20, TOP + 1046, aw - 40, 88, C["gray_l"], C["line"], 14, 1))
    p.append(lines(ax + 40, TOP + 1078, ["Einordnung: SAP bleibt Quellsystem,", "nur BW als Reporting-Schicht ablösen.", "Brücke: Datasphere heute, BDC morgen."], 14.5, 21, weight=600))

    # ---- Spalte B: Integration ----
    bx, bw = 470, 330
    p.append(rect(bx, TOP, bw, 1150, "#fff", C["line"], 22, 1.5, "shadow"))
    p.append(text(bx + 22, TOP + 44, "Integration", 22, 700))
    integ = [(TOP + 200, "gateway", "Data Gateway", ["SAP Table · HANA · BW", "Open Hub · OData", "ABAP-Add-on → Staging"], "1-6"),
             (TOP + 500, "adls", "ADLS Gen2", ["Staging (Parquet)", "Initial + Delta aus", "Replication Flows"], "7·8"),
             (TOP + 690, "bdc", "BDC Connect", ["for Microsoft Fabric", "Zero-Copy, bidirektional", "angekündigt"], "10")]
    for y, ic, t, sub, tg in integ:
        p.append(rect(bx + 18, y, bw - 36, 150, "#fff", "#c9d8ee", 16, 1.5, "shadow-s"))
        p.append(icon(ic, bx + 32, y + 20, 58))
        p.append(text(bx + 102, y + 46, t, 19, 700))
        p.append(lines(bx + 34, y + 100, sub, 14, 18.5, C["muted"]))
        p.append(pill(bx + bw - 86, y + 18, 54, 26, tg, C["ink"], "#fff", 13))
    p.append(euro(bx + bw - 64, TOP + 456, "3", 36))
    p.append(euro(bx + bw - 64, TOP + 156, "6", 36))
    p.append(rect(bx + 18, TOP + 880, bw - 36, 250, C["gray_l"], C["line"], 14, 1))
    p.append(text(bx + 36, TOP + 912, "Wege (Kapitel 2)", 16, 700))
    p.append(lines(bx + 36, TOP + 942, ["1–5  SAP-Connectoren", "6  ABAP-Add-on (Copy Job)", "7  Datasphere Outbound + Copy Job", "8  Mirroring for SAP", "9  SAP CDC (Azure Data Factory)", "10  BDC Connect (Zero-Copy)"], 14.5, 22))
    p.append(text(bx + 36, TOP + 1094, "Alle Komponenten in derselben", 13.5, 500, C["muted"]))
    p.append(text(bx + 36, TOP + 1114, "Azure-Region betreiben.", 13.5, 500, C["muted"]))

    # SAP -> Integration Pfeile
    for y in (TOP + 139, TOP + 274, TOP + 409):
        p.append(arrow([(ax + aw - 20, y), (ax + aw + 14, y), (ax + aw + 14, TOP + 275), (bx + 16, TOP + 275)], C["sap"], "arr-sap", 2.2))
    p.append(arrow([(ax + aw - 20, TOP + 579), (bx + 16, TOP + 579)], C["sap"], "arr-sap", 2.6))
    p.append(arrow([(ax + aw - 20, TOP + 759), (bx + 16, TOP + 765)], C["orange"], "arr-orange", 2.6, "7 5", both=True))

    # ---- Spalte C: Fabric ----
    cx, cw = 830, 1090
    p.append(rect(cx, TOP, cw, 1150, "#fff", "#9fdccc", 22, 2, "shadow"))
    p.append(icon("fabric", cx + 20, TOP + 12, 48))
    p.append(text(cx + 76, TOP + 46, "Microsoft Fabric – Tenant", 24, 700, C["teal"]))
    p.append(text(cx + cw - 22, TOP + 46, "Domänen gruppieren, Kapazitäten rechnen, OneLake speichert", 15, 500, C["muted"], "end"))

    # Domäne Zentrale
    zx, zy, zw, zh = cx + 20, TOP + 70, cw - 40, 420
    p.append(rect(zx, zy, zw, zh, C["purple_l"], "#c6b3f5", 18, 1.5))
    p.append(icon("domain", zx + 16, zy + 12, 40))
    p.append(text(zx + 64, zy + 40, "Domäne „Zentrale Datenplattform“", 20, 700, C["purple"]))
    wsw = (zw - 4 * 20) / 3
    wss = [("Bronze", "Rohdaten aus SAP", [("mirror", "Mirrored SAP"), ("pipeline", "Copy Job"), ("lakehouse", "Lakehouse")], "#cd7f32"),
           ("Silber + Gold", "bereinigt · fachlich", [("lakehouse", "Lakehouse"), ("warehouse", "Warehouse"), ("notebook", "Notebook")], "#8c9bb0"),
           ("Semantik + KI", "zertifizierte Modelle", [("model", "Direct Lake"), ("copilot", "Copilot"), ("report", "Berichte")], "#d4a017")]
    wpos = []
    for i, (t, sub, its, medal) in enumerate(wss):
        x = zx + 20 + i * (wsw + 20)
        y = zy + 64
        wpos.append((x, y))
        p.append(rect(x, y, wsw, 336, "#fff", C["line"], 16, 1.2, "shadow-s"))
        p.append(f'<circle cx="{x + 30}" cy="{y + 32}" r="13" fill="{medal}"/>')
        p.append(text(x + 52, y + 39, t, 19, 700))
        p.append(text(x + wsw - 16, y + 39, sub, 13.5, 500, C["muted"], "end"))
        tw = (wsw - 4 * 12) / 3
        for j, (ic, lab) in enumerate(its):
            p.append(item_tile(x + 12 + j * (tw + 12), y + 64, ic, lab, tw, 116, 56))
        p.append(text(x + 16, y + 222, "Umgebungen (Git + Pipeline):", 13, 600, C["muted"]))
        p.append(env_chips(x + 16, y + 236))
        p.append(text(x + 16, y + 296, ["Initial + Delta, unverändert", "SAP-Feldnamen → Fachbegriffe", "Beschreibungen für Copilot"][i], 13.5, 500, C["ink"]))
    for i in range(2):
        x, y = wpos[i]
        p.append(arrow([(x + wsw, y + 120), (x + wsw + 18, y + 120)], C["blue"], "arr-blue", 2.6))

    # Standorte
    sy = zy + zh + 30
    sw_ = (zw - 20) / 2
    for i in range(2):
        x = zx + i * (sw_ + 20)
        y = sy + 20
        p.append(rect(x, y, sw_, 270, C["purple_l"], "#c6b3f5", 16, 1.3))
        p.append(icon("domain", x + 12, y + 10, 32))
        p.append(text(x + 52, y + 34, f"Domäne Standort {i + 1}", 18, 700, C["purple"]))
        p.append(rect(x + 12, y + 54, sw_ - 24, 140, "#fff", C["line"], 12, 1))
        p.append(item_tile(x + 26, y + 66, "dataflow", "Standortdaten", 120, 112, 52))
        p.append(item_tile(x + sw_ / 2 - 60, y + 66, "lakehouse", "Silber Standort", 120, 112, 52))
        p.append(item_tile(x + sw_ - 146, y + 66, "shortcut", "Shortcut", 120, 112, 52))
        p.append(arrow([(x + 148, y + 122), (x + sw_ / 2 - 63, y + 122)], C["blue"], "arr-blue", 2))
        p.append(arrow([(x + sw_ - 148, y + 122), (x + sw_ / 2 + 63, y + 122)], C["teal"], "arr-teal", 2))
        p.append(text(x + 16, y + 222, "MES, Excel, lokale Systeme · optional Warehouse für Standortmodelle", 13.5, 500, C["ink"]))
        p.append(icon("capacity", x + 14, y + 232, 28) + text(x + 48, y + 252, "eigene Kapazität optional (Variante 2, z. B. F8)", 13, 500, C["muted"]))
    # Shortcut-Pfeile von Silber/Gold zu Standorten
    gx, gy = wpos[1]
    for i in range(2):
        x = zx + i * (sw_ + 20) + sw_ - 86
        p.append(f'<path d="M{gx + wsw / 2} {gy + 336} C {gx + wsw / 2} {sy}, {x} {sy - 20}, {x} {sy + 84}" fill="none" stroke="{C["teal"]}" stroke-width="2.4" stroke-dasharray="7 5" marker-end="url(#arr-teal)"/>')
    p.append(pill(gx + wsw / 2 + 14, gy + 344, 170, 26, "OneLake-Shortcuts", C["teal"], "#fff", 12.5))

    # Abteilungen
    dy = sy + 310
    p.append(rect(zx, dy, zw, 96, "#fff", "#f7d27a", 16, 1.5))
    p.append(icon("users", zx + 18, dy + 18, 60))
    p.append(text(zx + 92, dy + 40, "Abteilungs-Workspaces (Power BI Pro, ohne eigene Kapazität)", 18, 700))
    p.append(text(zx + 92, dy + 68, "Berichte per Live-Verbindung auf die zertifizierten Modelle – Abfragelast trägt die Kapazität des Modells", 14.5, 400, C["muted"]))
    p.append(icon("report", zx + zw - 70, dy + 22, 52))
    mx, my = wpos[2]
    p.append(arrow([(mx + wsw, my + 300), (zx + zw + 10, my + 300), (zx + zw + 10, dy + 48), (zx + zw + 2, dy + 48)], C["purple"], "arr-purple", 2.4))

    # OneLake + Kapazität
    oy = dy + 116
    p.append(rect(zx, oy, zw, 74, C["blue_l"], "#9fc3f5", 16, 1.5))
    p.append(icon("onelake", zx + 18, oy + 9, 56))
    p.append(text(zx + 88, oy + 34, "OneLake", 22, 700, C["blue"]))
    p.append(text(zx + 88, oy + 58, "ein Data Lake je Tenant · Delta Parquet · Speicher zahlt die Kapazität, in der die Daten liegen · 1 TB Mirroring-Speicher je CU frei", 14, 400, C["ink"]))
    p.append(euro(zx + zw - 54, oy + 18, "5", 38))
    ky = oy + 90
    p.append(rect(zx, ky, zw, 74, C["purple_l"], "#c6b3f5", 16, 1.5))
    p.append(icon("capacity", zx + 18, ky + 9, 56))
    p.append(text(zx + 88, ky + 34, "Fabric-Kapazität (F-SKU)", 22, 700, C["purple"]))
    p.append(text(zx + 88, ky + 58, "Start: eine reservierte Kapazität für alle (≈ −41 %) · Dev/Test Pay-as-you-go, nachts pausiert · Shortcut-Lesen zahlt der Leser", 14, 400, C["ink"]))
    p.append(euro(zx + zw - 54, ky + 18, "4", 38))
    # Integration -> Fabric
    bxw = bx + bw
    p.append(arrow([(bxw - 18, TOP + 275), (wpos[0][0] - 2, TOP + 275)], C["blue"], "arr-blue", 2.6))
    p.append(arrow([(bxw - 18, TOP + 575), (wpos[0][0] - 30, TOP + 575), (wpos[0][0] - 30, TOP + 330), (wpos[0][0] - 2, TOP + 330)], C["teal"], "arr-teal", 2.8))
    p.append(arrow([(bxw - 18, TOP + 765), (zx - 20, TOP + 765), (zx - 20, oy + 37), (zx - 2, oy + 37)], C["orange"], "arr-orange", 2.6, "7 5"))

    # ---- Spalte D ----
    dx, dw = 1950, 420
    p.append(rect(dx, TOP, dw, 360, "#fff", "#f7d27a", 22, 1.5, "shadow"))
    p.append(text(dx + 22, TOP + 44, "Nutzung", 22, 700))
    use = [("report", "Power BI", "Berichte, Dashboards, Apps"), ("copilot", "Copilot", "Fragen an semantische Modelle (ab F2)"),
           ("excel", "Excel", "Analysieren in Excel, Live-Verbindung")]
    for i, (ic, t, s) in enumerate(use):
        y = TOP + 70 + i * 92
        p.append(rect(dx + 18, y, dw - 36, 80, C["gray_l"], C["line"], 14, 1))
        p.append(icon(ic, dx + 30, y + 13, 54))
        p.append(text(dx + 98, y + 36, t, 18, 700))
        p.append(text(dx + 98, y + 60, s, 14, 400, C["muted"]))
    p.append(euro(dx + dw - 62, TOP + 74, "7", 34))
    p.append(euro(dx + dw - 62, TOP + 166, "8", 34))
    p.append(arrow([(cx + cw + 2, TOP + 300), (dx - 4, TOP + 300)], C["purple"], "arr-purple", 2.6))

    ly = TOP + 390
    p.append(rect(dx, ly, dw, 420, "#fff", C["line"], 22, 1.5, "shadow"))
    p.append(text(dx + 22, ly + 44, "Lebenszyklus", 22, 700))
    p.append(rect(dx + 18, ly + 66, dw - 36, 92, C["blue_l"], "#9fc3f5", 14, 1))
    p.append(icon("devops", dx + 30, ly + 80, 62))
    p.append(text(dx + 104, ly + 104, "Azure DevOps Repos", 18, 700))
    p.append(text(dx + 104, ly + 130, "Git-Integration je Workspace", 14, 400, C["muted"]))
    p.append(rect(dx + 18, ly + 172, dw - 36, 92, C["orange_l"], "#f6c4a1", 14, 1))
    p.append(icon("git", dx + 30, ly + 186, 62))
    p.append(text(dx + 104, ly + 210, "Feature-Branch → Pull Request", 18, 700))
    p.append(text(dx + 104, ly + 236, "Review, Build-Validierung", 14, 400, C["muted"]))
    p.append(text(dx + 22, ly + 300, "Deployment Pipeline", 17, 700))
    p.append(env_chips(dx + 22, ly + 316, 104, 22))
    p.append(arrow([(dx + 128, ly + 328), (dx + 148, ly + 328)], C["muted"], "arr-gray", 2))
    p.append(arrow([(dx + 254, ly + 328), (dx + 274, ly + 328)], C["muted"], "arr-gray", 2))
    p.append(lines(dx + 22, ly + 374, ["Git versioniert Definitionen, keine Daten.", "Massendaten: Shortcut oder Teilmenge in Dev."], 14, 20, C["ink"]))
    p.append(arrow([(dx - 4, ly + 200), (cx + cw + 4, ly + 200)], C["muted"], "arr-gray", 2.4, "6 5"))

    gy2 = ly + 450
    p.append(rect(dx, gy2, dw, TOP + 1150 - gy2, "#fff", C["line"], 22, 1.5, "shadow"))
    p.append(text(dx + 22, gy2 + 44, "Governance", 22, 700))
    gov = [("domain", "Domänen + Unterdomänen", "delegierte Einstellungen"), ("purview", "Microsoft Purview", "Labels, Datenherkunft"),
           ("model", "Zertifizierung", "verlässliche Modelle finden")]
    for i, (ic, t, s) in enumerate(gov):
        y = gy2 + 64 + i * 72
        p.append(icon(ic, dx + 24, y, 50))
        p.append(text(dx + 88, y + 22, t, 17, 700))
        p.append(text(dx + 88, y + 44, s, 14, 400, C["muted"]))

    # ---- Fußzeile: Kosten ----
    fy = TOP + 1180
    p.append(rect(30, fy, W - 60, 330, "#fff", "#f6c4a1", 22, 1.8, "shadow"))
    p.append(text(56, fy + 46, "Wo entstehen Kosten?", 26, 700, C["orange"]))
    costs = [("1", "SAP Datasphere Premium Outbound", "nach Volumen – nur nötige Felder, Delta"),
             ("2", "SAP Business Data Cloud", "Lizenz – im SAP-Vertrag verhandeln"),
             ("3", "ADLS Gen2 Landezone", "Speicher + Transaktionen, Lebenszyklusregeln"),
             ("4", "Fabric-Kapazität (CU)", "reservieren, Dev/Test pausieren"),
             ("5", "OneLake-Speicher", "Shortcuts statt Kopien, VACUUM"),
             ("6", "Gateway / Netzwerk", "gleiche Region, keine Egress-Kosten"),
             ("7", "Power BI Pro / PPU", "je Nutzer – ab vielen Lesern F64 prüfen"),
             ("8", "Copilot", "CU-Verbrauch, optional eigene Kapazität")]
    colw = (W - 120) / 4
    for i, (n, t, s) in enumerate(costs):
        x = 56 + (i % 4) * colw
        y = fy + 80 + (i // 4) * 96
        p.append(euro(x, y, n, 46))
        p.append(text(x + 62, y + 22, t, 18, 700))
        p.append(text(x + 62, y + 46, s, 14.5, 400, C["muted"]))
    p.append(text(56, fy + 300, "Shortcut-Regel: Rechenleistung zahlt die Kapazität des lesenden Workspace, Speicher die Kapazität, in der die Daten liegen.", 16, 600, C["ink"]))
    p.append(text(W - 56, fy + 300, "Quellen: Microsoft Learn, Microsoft Fabric Blog, SAP News, SAP Architecture Center – Stand Dez. 2026", 13.5, 400, C["muted"], "end"))
    p.append(text(W - 40, H - 14, "Zusatzmaterial zur DP-700-Schulung von Michael Lindner (MCT) · fiktives Musterunternehmen · eigene Darstellung, keine Original-Logos, Marken gehören ihren Inhabern", 12.5, 400, C["muted"], "end"))
    p.append(svg_close())
    save("architektur-poster.svg", p)


# ---------------------------------------------------------------------------
# 4) Kostenpunkte (Datenfluss)
# ---------------------------------------------------------------------------
def kosten():
    W, H = 1600, 560
    p = [svg_open(W, H, "Kostenpunkte entlang des Datenflusses", "Von SAP bis zum Bericht – eigene Darstellung")]
    p.append(rect(0, 0, W, H, "url(#g-bg)", rx=0))
    p.append(text(40, 52, "Kostenpunkte entlang des Datenflusses", 28, 700))
    steps = [("sap", "SAP-Quelle", ["S/4HANA, BW, HANA"], None, C["sap"]),
             ("datasphere", "Datasphere / BDC", ["Premium Outbound", "oder BDC-Lizenz"], "1·2", C["sap"]),
             ("adls", "ADLS Gen2", ["Landezone"], "3", C["blue"]),
             ("mirror", "Fabric Ingest", ["Mirroring frei,", "Copy Job kostet CU"], "4", C["teal"]),
             ("onelake", "OneLake", ["Speicher je GB,", "Mirroring 1 TB/CU frei"], "5", C["blue"]),
             ("model", "Modelle + Copilot", ["Abfragen kosten CU", "der Modell-Kapazität"], "4·8", C["purple"]),
             ("users", "Nutzer", ["Power BI Pro"], "7", C["amber"])]
    n = len(steps)
    bw, gap = 190, 26
    x0 = (W - (n * bw + (n - 1) * gap)) / 2
    for i, (ic, t, sub, eu, col) in enumerate(steps):
        x = x0 + i * (bw + gap)
        p.append(rect(x, 120, bw, 280, "#fff", col, 18, 2, "shadow"))
        p.append(icon(ic, x + bw / 2 - 40, 150, 80))
        p.append(text(x + bw / 2, 270, t, 18, 700, col, "middle"))
        p.append(lines(x + bw / 2, 302, sub, 14.5, 21, C["muted"], anchor="middle"))
        if eu:
            p.append(rect(x + bw / 2 - 46, 380, 92, 40, "#fff", "#f6c4a1", 20, 1.5, "shadow-s"))
            p.append(icon("euro", x + bw / 2 - 42, 384, 32) + text(x + bw / 2 + 12, 407, eu, 16, 700, C["orange"], "middle"))
        if i < n - 1:
            p.append(arrow([(x + bw + 3, 260), (x + bw + gap - 3, 260)], C["muted"], "arr-gray", 2.4))
    p.append(rect(40, 450, W - 80, 80, C["orange_l"], "#f6c4a1", 16, 1.2))
    p.append(icon("euro", 60, 466, 46))
    p.append(lines(122, 484, ["Querschnitt: Gateway-VM und Netzwerk (6) · Parallelbetrieb BW + Fabric · Regionen gleich halten, sonst Datenausgang.",
                              "Nummern wie im Poster und in Kapitel 4."], 15.5, 24))
    p.append(svg_close())
    save("kostenpunkte.svg", p)


# ---------------------------------------------------------------------------
# 5) Domänen
# ---------------------------------------------------------------------------
def domaenen():
    W, H = 1600, 900
    p = [svg_open(W, H, "Domänenarchitektur", "Domänen nach Standort mit Unterdomänen und Umgebungen – eigene Darstellung")]
    p.append(rect(0, 0, W, H, "url(#g-bg)", rx=0))
    p.append(text(40, 52, "Domänenarchitektur: Muster 1 – Domänen nach Standort", 28, 700))
    p.append(rect(600, 80, 400, 96, "#fff", C["teal"], 18, 2, "shadow"))
    p.append(icon("fabric", 624, 98, 60))
    p.append(text(700, 124, "Fabric-Tenant", 24, 700))
    p.append(text(700, 152, "Fabric-Admin legt Domänen an", 14.5, 400, C["muted"]))
    doms = [("Zentrale Datenplattform", ["Bronze", "Silber + Gold", "Semantik + KI"], C["teal"], C["teal_l"])] + \
           [(f"Standort {i}", ["Produktion", "Vertrieb", "Finanzen"], C["purple"], C["purple_l"]) for i in range(1, 3)]
    dw, gap = 420, 40
    x0 = (W - (3 * dw + 2 * gap)) / 2
    for i, (t, subs, col, bg) in enumerate(doms):
        x = x0 + i * (dw + gap)
        p.append(f'<path d="M800 176 C 800 210, {x + dw / 2} 200, {x + dw / 2} 236" fill="none" stroke="{col}" stroke-width="2.2" marker-end="url(#arr-{"teal" if i == 0 else "purple"})"/>')
        p.append(rect(x, 240, dw, 520, bg, col, 18, 1.8, "shadow"))
        p.append(icon("domain", x + 16, 256, 44))
        p.append(text(x + 70, 278, "Domäne", 13, 700, col, ls=1.2))
        p.append(text(x + 70, 300, t, 19, 700, C["ink"]))
        p.append(pill(x + 16, 316, dw - 32, 26, "Domänen-Admin", col, "#fff", 12.5))
        for j, s in enumerate(subs):
            y = 360 + j * 128
            p.append(rect(x + 14, y, dw - 28, 116, "#fff", C["line"], 14, 1, "shadow-s"))
            lbl = "Workspace" if i == 0 else "Unterdomäne"
            p.append(text(x + 28, y + 24, lbl, 12, 700, C["muted"], ls=1))
            p.append(text(x + 28, y + 48, s, 17, 700))
            p.append(env_chips(x + 28, y + 70, 70, 8))
    p.append(rect(40, 790, W - 80, 80, C["blue_l"], "#9fc3f5", 16, 1.2))
    p.append(f'<circle cx="80" cy="830" r="20" fill="{C["blue"]}"/>' + text(80, 838, "i", 24, 700, "#fff", "middle"))
    p.append(lines(118, 822, ["Domäne und Kapazität sind unabhängig: Zuständigkeit über die Domäne, Kostenverrechnung über die Kapazität.",
                              "Namensschema: <Bereich>-<Inhalt>-<Umgebung>, z. B. ST2-Produktion-PROD."], 16, 25))
    p.append(svg_close())
    save("domaenen.svg", p)


# ---------------------------------------------------------------------------
# 6) DevOps / Staging
# ---------------------------------------------------------------------------
def devops():
    W, H = 1600, 760
    p = [svg_open(W, H, "Lebenszyklus mit Azure DevOps", "Git-Integration und Deployment Pipelines – eigene Darstellung")]
    p.append(rect(0, 0, W, H, "url(#g-bg)", rx=0))
    p.append(text(40, 52, "Staging mit Git (Azure DevOps) und Deployment Pipelines", 28, 700))
    # Repo
    p.append(rect(40, 100, 520, 300, "#fff", "#9fc3f5", 20, 2, "shadow"))
    p.append(icon("devops", 64, 120, 70))
    p.append(text(150, 152, "Azure DevOps Repos", 22, 700, C["blue"]))
    p.append(text(150, 178, "ein Repo je Kern-Workspace", 14.5, 400, C["muted"]))
    # Branch-Grafik
    p.append(f'<path d="M80 290 H520" stroke="{C["blue"]}" stroke-width="5"/>')
    p.append(f'<path d="M150 290 C 190 290, 190 240, 230 240 H350 C 390 240, 390 290, 430 290" stroke="{C["orange"]}" stroke-width="4" fill="none"/>')
    for x in (110, 150, 430, 490):
        p.append(f'<circle cx="{x}" cy="290" r="10" fill="#fff" stroke="{C["blue"]}" stroke-width="4"/>')
    for x in (250, 300):
        p.append(f'<circle cx="{x}" cy="240" r="9" fill="#fff" stroke="{C["orange"]}" stroke-width="4"/>')
    p.append(text(80, 325, "main", 15, 700, C["blue"]))
    p.append(text(230, 222, "feature/neue-kennzahl", 14, 600, C["orange"]))
    p.append(pill(380, 330, 150, 28, "Pull Request", C["orange"], "#fff", 13))
    p.append(lines(64, 378, ["Feature-Workspace ↔ Feature-Branch"], 14, 20, C["muted"]))
    # Workspaces
    envs = [("Dev", "#7fb8ff", "mit main verbunden"), ("Test", "#9a7cf0", "Testdaten / Teilmenge"), ("Prod", "#1a5fd0", "Produktivdaten")]
    for i, (e, col, s) in enumerate(envs):
        x = 640 + i * 320
        p.append(rect(x, 100, 280, 300, "#fff", col, 20, 2, "shadow"))
        p.append(pill(x + 20, 120, 90, 30, e, col, "#fff", 15))
        p.append(text(x + 124, 141, "Workspace", 16, 700))
        p.append(item_tile(x + 20, 172, "lakehouse", "Lakehouse", 74, 96, 40))
        p.append(item_tile(x + 103, 172, "notebook", "Notebook", 74, 96, 40))
        p.append(item_tile(x + 186, 172, "model", "Modell", 74, 96, 40))
        p.append(text(x + 20, 300, s, 14.5, 500, C["muted"]))
        p.append(text(x + 20, 330, "Bereitstellungsregel:", 13, 700, C["ink"]))
        p.append(text(x + 20, 352, ["Quelle = Dev-Bronze", "Quelle = Test-Bronze", "Quelle = Prod-Bronze"][i], 13.5, 400, C["muted"]))
        if i < 2:
            p.append(arrow([(x + 282, 250), (x + 318, 250)], C["purple"], "arr-purple", 3))
    p.append(arrow([(562, 250), (638, 250)], C["blue"], "arr-blue", 3, both=True))
    p.append(text(600, 238, "Sync", 13, 700, C["blue"], "middle"))
    p.append(rect(960, 420, 600, 44, C["purple_l"], "#c6b3f5", 22, 1.2))
    p.append(text(1260, 448, "Deployment Pipeline oder Azure-DevOps-Release (fabric-cicd / REST)", 14.5, 600, C["purple"], "middle"))
    # Massendaten
    p.append(rect(40, 500, W - 80, 230, "#fff", C["line"], 20, 1.5, "shadow"))
    p.append(text(64, 540, "Massendaten in Dev und Test", 20, 700))
    blocks = [("shortcut", "Shortcut statt Kopie", ["Test liest Prod-Bronze per Shortcut,", "kein doppelter Speicher (Datenschutz!)"]),
              ("pipeline", "Teilmenge laden", ["Parameter: ein Monat, ein Werk,", "oder Stichprobe"]),
              ("pause", "Kleine Kapazität pausieren", ["Dev/Test Pay-as-you-go,", "nachts und am Wochenende aus"]),
              ("lakehouse", "Delta pflegen", ["Partitionierung, V-Order,", "OPTIMIZE und VACUUM"])]
    bw_ = (W - 80 - 5 * 24) / 4
    for i, (ic, t, s) in enumerate(blocks):
        x = 64 + i * (bw_ + 24)
        p.append(rect(x, 560, bw_, 150, C["gray_l"], C["line"], 14, 1))
        p.append(icon(ic, x + 16, 578, 54))
        p.append(text(x + 82, 610, t, 16.5, 700))
        p.append(lines(x + 18, 660, s, 14, 20, C["muted"]))
    p.append(svg_close())
    save("devops-staging.svg", p)


if __name__ == "__main__":
    fabric_hierarchie()
    sap_wege()
    poster()
    kosten()
    domaenen()
    devops()
