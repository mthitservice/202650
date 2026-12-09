"""Prüft alle externen Links der Lernunterlage auf HTTP-Status und Weiterleitungen.

Aufruf im Repository-Wurzelverzeichnis:  python tools/linkcheck.py
Optional: python tools/linkcheck.py --json ergebnis.json

Für Microsoft-Learn-Seiten wird zusätzlich das angezeigte Datum
„Last updated on“ ausgelesen (Dokumentationsstand).
Hinweis: Die Fabric-Community-Blogs blockieren automatisierte Abrufe (HTTP 403),
sind im Browser aber erreichbar (zuletzt manuell geprüft am 09.12.2026).
Einige Blog- und SAP-Seiten blockieren automatisierte Abrufe (HTTP 403),
sind im Browser aber erreichbar. Solche Fälle manuell prüfen.
"""
import glob
import json
import re
import sys
import urllib.error
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Lernunterlage-Linkcheck)"}


def sammeln():
    urls = set()
    for f in glob.glob("docs/*.md") + ["README.md"]:
        text = open(f, encoding="utf-8").read()
        for u in re.findall(r"\]\((https?://[^)\s]+)\)", text):
            urls.add(u.split("#")[0])
    return sorted(urls)


def pruefen(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25)
        body = r.read().decode("utf-8", "ignore")
        code, final = r.status, r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, u, None
    except Exception as e:  # Netzwerkfehler
        return f"Fehler: {e}"[:60], u, None
    m = re.search(r"Last updated on\s*<local-time[^>]*datetime=\"(\d{4}-\d\d-\d\d)", body)
    return code, final, (m.group(1) if m else None)


def main():
    ergebnis, fehler = {}, 0
    for u in sammeln():
        code, final, datum = pruefen(u)
        # reine Sprachumleitungen (z. B. /en-us/) nicht als Weiterleitung melden
        norm = re.sub(r"/[a-z]{2}-[a-z]{2}/", "/", final).rstrip("/")
        weiter = norm != u.rstrip("/")
        ergebnis[u] = {"status": code, "ziel": final, "stand": datum}
        if code != 200:
            fehler += 1
        print(f"{code}\t{datum or '-'}\t{u}" + (f"\n\t\t-> {final}" if weiter else ""), flush=True)
    if "--json" in sys.argv:
        json.dump(ergebnis, open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), indent=1)
    print(f"\n{len(ergebnis)} Links geprüft, {fehler} ohne HTTP 200.")


if __name__ == "__main__":
    main()
