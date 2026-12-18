"""Firecrawl por API directa, rotando las 9 cuentas (sirve aunque el MCP del chat siga en una cuenta vacia).
Uso: py -3 firecrawl-api.py scrape <url> <salida.md>
     py -3 firecrawl-api.py map <dominio> <busqueda> <salida.txt>
Claves en secretos/firecrawl-claves.json (nunca en markdown)."""
import json, os, sys, urllib.request
H = os.path.expanduser("~")
CL = os.path.join(H, "herramientas", "secretos", "firecrawl-claves.json")
def creditos(k):
    try:
        r = urllib.request.Request("https://api.firecrawl.dev/v2/team/credit-usage", headers={"Authorization": "Bearer " + k})
        return json.load(urllib.request.urlopen(r, timeout=20))["data"]["remainingCredits"]
    except Exception:
        return -1
def clave():
    for c in json.load(open(CL, encoding="utf-8"))["orden"]:
        if creditos(c["clave"]) > 20:
            return c["cuenta"], c["clave"]
    sys.exit("LAS 9 CUENTAS SIN CREDITOS: pedirle cuentas a Franco")
def post(path, body, k):
    r = urllib.request.Request("https://api.firecrawl.dev/v2/" + path, data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + k, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=180))
cuenta, k = clave()
modo = sys.argv[1]
if modo == "scrape":
    j = post("scrape", {"url": sys.argv[2], "formats": ["markdown", "links"], "onlyMainContent": False}, k)
    d = j.get("data", {})
    open(sys.argv[3], "w", encoding="utf-8").write(d.get("markdown", "") + "\n\n## LINKS\n" + "\n".join(d.get("links", [])))
elif modo == "map":
    j = post("map", {"url": sys.argv[2], "search": sys.argv[3], "limit": 200}, k)
    open(sys.argv[4], "w", encoding="utf-8").write("\n".join(x["url"] if isinstance(x, dict) else x for x in j.get("links", [])))
print("OK con", cuenta, "->", sys.argv[-1])
