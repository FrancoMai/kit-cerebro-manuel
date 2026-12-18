"""Bloqueo de oferta ajena v3 (Franco 2026-11-29). PreToolUse.
v3 (auditoria 2026-11-29): el v2 no protegia la Biblia (DUENO.txt sin v=2), solo miraba Write/Edit
(los trabajadores escriben casi todo por Bash), vencia a las 24 h en ofertas de 2-3 dias, no cuidaba
las tiendas de Impultienda (alli una landing piso a la otra) y el chat dueno quedaba bloqueado si el
candado se tomo con un alias inventado.
Cubre:
  - Write/Edit/MultiEdit/NotebookEdit/Read: file_path dentro de _staging/oferta-X/ ajena.
  - Bash/PowerShell: comando que nombra _staging/oferta-X ajena.
  - mcp Impultienda que ESCRIBE (no listar/ver/leer/estadisticas/...): store_id de una tienda
    anotada en estado.md o DUENO.txt (tiendas=) de una oferta ajena.
Ajena = DUENO.txt (cualquier version) de otro chat, tocado hace < 72 h y sin 'liberada'.
Identidad = env CEREBRO_DUENO o session_id; vale si coincide con chat= o con sesion=.
Si el dueno trabaja en su carpeta, se refresca el candado. Error interno = deja pasar."""
import sys, json, os, re, time, glob

RAIZ = r"~\cerebro\_staging"
VENCE = 72 * 3600
LECTURA = re.compile(r"__impultienda_(listar|ver|leer|estadisticas|estado|metricas|campanas|carritos|"
                     r"conocimiento|faq|version|resumen|visitantes|exportar|novedades|transferencias)")
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I)


def leer(f):
    try:
        return dict(l.strip().split("=", 1) for l in open(f, encoding="utf8") if "=" in l)
    except Exception:
        return {}


def candados(yo):
    otras, mias = {}, []
    for f in glob.glob(os.path.join(RAIZ, "oferta-*", "DUENO.txt")):
        kv = leer(f)
        if kv.get("liberada") or time.time() - os.path.getmtime(f) > VENCE:
            continue
        nombre = os.path.basename(os.path.dirname(f))
        if yo and yo in {kv.get("chat"), kv.get("sesion")} | set(kv.get("ayudantes", "").split(",")) - {""}:
            mias.append(nombre)
        else:
            otras[nombre] = kv
    return otras, mias


def tiendas_de(carpeta, kv):
    ids = {i.lower() for i in UUID.findall(kv.get("tiendas", ""))}
    est = os.path.join(RAIZ, carpeta, "estado.md")
    if os.path.exists(est):
        txt = open(est, encoding="utf8", errors="ignore").read()
        ids |= {m.lower() for m in re.findall(r"store_id\W{0,4}(" + UUID.pattern + ")", txt, re.I)}
    return ids


def nombra(texto, carpeta):
    return re.search(r"_staging[\\/]+" + re.escape(carpeta) + r"(?![\w-])", texto)


def bloquear(carpeta, kv, que):
    print(f"BLOQUEADO ({que}): {carpeta} es de otro chat (pedido: {kv.get('link','')[:100]}). "
          f"No es tu oferta: volve a la carpeta de TU pedido (candado-oferta.py mia). "
          f"Si Franco te la asigno: candado-oferta.py tomar primero.", file=sys.stderr)
    sys.exit(2)


try:
    d = json.load(sys.stdin)
    tool = d.get("tool_name", "")
    ti = d.get("tool_input") or {}
    yo = os.environ.get("CEREBRO_DUENO") or d.get("session_id", "")
    otras, mias = candados(yo)

    if "impultienda" in tool:
        if otras and not LECTURA.search(tool):
            ids = {i.lower() for i in UUID.findall(json.dumps(ti))}
            for c, kv in otras.items():
                if ids & tiendas_de(c, kv):
                    bloquear(c, kv, "tienda de Impultienda")
        sys.exit(0)

    texto = str(ti.get("file_path") or ti.get("notebook_path") or ti.get("command") or "")
    orquestador = bool(mias or os.environ.get("CEREBRO_DUENO"))
    if tool in ("Read", "Bash", "PowerShell") and not orquestador:  # chat sin oferta propia: lee
        sys.exit(0)
    for c, kv in otras.items():
        if nombra(texto, c):
            bloquear(c, kv, tool)
    for c in mias:  # dueno trabajando: que no venza en ofertas de varios dias
        if nombra(texto, c):
            os.utime(os.path.join(RAIZ, c, "DUENO.txt"), None)
    sys.exit(0)
except SystemExit:
    raise
except Exception:
    sys.exit(0)
