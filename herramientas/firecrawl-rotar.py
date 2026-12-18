"""Firecrawl: usa UNA cuenta a la vez; si se queda sin creditos pasa a la siguiente.
Uso:
  py -3 ~/herramientas/firecrawl-rotar.py            -> estado de las cuentas + pone en el MCP la primera con creditos
  py -3 ~/herramientas/firecrawl-rotar.py --clave    -> imprime solo la clave activa (para usar la API directo con curl)
  py -3 ~/herramientas/firecrawl-rotar.py --alerta 300 -> suma los creditos de las 9 cuentas; si el total < 300 manda
        "URGENTE" por Telegram (canal URGENTE de telegram.py). Lo corre la tarea de madrugada (Franco 2026-12-12, P6).
Sin creditos en ninguna cuenta NO se frena: la investigacion sigue con ads_library_search (conector Meta) + WebSearch +
Playwright (nunca Facebook por navegador). Nunca crear cuentas ni gastar plata. [[ficha-regla-investigacion]]
Claves: ~/herramientas/secretos/firecrawl-claves.json (NUNCA en markdown).
El MCP lee la clave al abrir el chat: tras un cambio, los chats abiertos usan la API directo (--clave) o /mcp reconectar.
"""
import json, os, sys, urllib.request
H = os.path.expanduser("~")
CL = os.path.join(H, "herramientas", "secretos", "firecrawl-claves.json")
CJ = os.path.join(H, ".claude.json")
MINIMO = 20

def creditos(k):
    try:
        r = urllib.request.Request("https://api.firecrawl.dev/v2/team/credit-usage", headers={"Authorization": "Bearer " + k})
        return json.load(urllib.request.urlopen(r, timeout=20))["data"]["remainingCredits"]
    except Exception:
        return -1

cuentas = json.load(open(CL, encoding="utf-8"))["orden"]
if "--alerta" in sys.argv:
    umbral = int(sys.argv[sys.argv.index("--alerta") + 1])
    total = sum(max(0, creditos(c["clave"])) for c in cuentas)
    print(f"Firecrawl: {total} creditos en total ({len(cuentas)} cuentas), umbral {umbral}")
    if total < umbral:
        import subprocess
        txt = (f"URGENTE Firecrawl: quedan {total} creditos en las {len(cuentas)} cuentas (umbral {umbral}). "
               "La investigacion sigue sola con ads_library_search + WebSearch + Playwright; no se crean cuentas ni se paga.")
        subprocess.run([sys.executable, os.path.join(H, "herramientas", "telegram.py"), txt, "--urgente"])
    sys.exit(0)
solo = "--clave" in sys.argv
activa = None
for c in cuentas:
    n = creditos(c["clave"])
    if not solo:
        print(f"{c['cuenta']}: {n} creditos")
    if activa is None and n >= MINIMO:
        activa = c
if not activa:
    sys.exit("SIN CREDITOS en ninguna cuenta: SEGUIR SIN FIRECRAWL (ads_library_search + WebSearch + Playwright, nunca "
             "Facebook por navegador). No frenar. El aviso a Franco lo manda la madrugada (--alerta).")
if solo:
    print(activa["clave"]); sys.exit(0)
d = json.load(open(CJ, encoding="utf-8"))
mcp = d["mcpServers"]["firecrawl"]
nuevo = "Bearer " + activa["clave"]
if mcp["headers"].get("Authorization") != nuevo:
    mcp["headers"]["Authorization"] = nuevo
    json.dump(d, open(CJ, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print(f"MCP cambiado a {activa['cuenta']}. Chats abiertos: /mcp reconectar firecrawl o usar --clave.")
else:
    print(f"MCP ya usa {activa['cuenta']}.")
