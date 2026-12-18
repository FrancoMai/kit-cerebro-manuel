#!/usr/bin/env python3
"""Prueba el freno ROMPIENDOLO a proposito, en los tres formatos que ahora
puede escribir el contrato compartido (epoch s | epoch ms | ISO) mas la basura.

Lo que tiene que atrapar:
  · un `hasta` en ISO  -> ANTES el hook reventaba y salia SIN denegar (abierto)
  · un `hasta` en ms   -> ANTES se leia como segundos -> freno de 50.000 anios
  · basura / faltante  -> tiene que asumir freno ACTIVO, no ausente
  · un freno vencido   -> tiene que DEJAR PASAR (si no, bloquea para siempre)
"""
import importlib.util, json, os, subprocess, sys, time

AQUI = os.path.expanduser("~/herramientas")
ENF = os.path.join(AQUI, "logs/meta-ads-enfriamiento.json")
os.makedirs(os.path.dirname(ENF), exist_ok=True)   # en una instalación nueva logs/ todavía no existe
HOOK = os.path.join(AQUI, "hook-freno-meta.py")

s = importlib.util.spec_from_file_location("m", os.path.join(AQUI, "meta_ads.py"))
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)

ahora = time.time()
FUTURO, PASADO = ahora + 300, ahora - 300

# ── PRIMERO: que el valor se ENTIENDA, no solo que frene ──────────────────
# Un caso ilegible tambien frena (falla cerrada), asi que mirar solo el
# deny/allow no distingue "lo entendio" de "no lo entendio y se asusto".
# Esa ceguera dejo pasar un bug real: en Python 3.9 el huso compacto '-0300'
# —el que escribe strftime('%z')— era ILEGIBLE y trababa el freno encendido.
print("valores parseados (tolerancia 1 s):")
ref = int(FUTURO)
VALORES = [
    ("epoch s", FUTURO, FUTURO),
    ("epoch ms", int(FUTURO * 1000), FUTURO),
    ("ISO huso compacto -0300", time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(ref)), ref),
    ("ISO huso con dos puntos", time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(ref))
     + time.strftime("%z", time.localtime(ref))[:3] + ":"
     + time.strftime("%z", time.localtime(ref))[3:], ref),
    ("ISO sin huso", time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(ref)), ref),
    ("ISO con Z", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(ref)), ref),
]
malos = 0
for nombre, crudo, esperado in VALORES:
    try:
        got = m._epoch_hasta(crudo)
        ok = abs(got - esperado) <= 1
    except Exception as e:
        got, ok = f"ILEGIBLE({type(e).__name__})", False
    if not ok:
        malos += 1
    print(f"  {nombre:28} -> {str(got):>18}  {'ok' if ok else '<<< FALLA'}")
print()

CASOS = [
    ("epoch segundos (lo que escribimos)", FUTURO,                              True),
    ("epoch MILISEGUNDOS (formato del panel)", int(FUTURO * 1000),              True),
    ("ISO con huso", time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(FUTURO)), True),
    ("ISO sin huso", time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(FUTURO)),  True),
    ("ISO con Z (UTC)", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(FUTURO)), True),
    ("numero como texto", str(FUTURO),                                          True),
    ("basura", "cuando termine el partido",                                     True),
    ("nulo", None,                                                              True),
    ("booleano", True,                                                          True),
    ("VENCIDO en segundos", PASADO,                                             False),
    ("VENCIDO en milisegundos", int(PASADO * 1000),                             False),
]

EV = json.dumps({"tool_name": "mcp__claude_ai_Meta_Ads_MCP__ads_create_campaign",
                 "tool_input": {"ad_account_id": "act_999"}})

fallos = 0
print(f"{'caso':42} {'script':>10} {'hook':>10}   veredicto")
print("-" * 82)
for nombre, valor, debe_frenar in CASOS:
    with open(ENF, "w") as f:
        json.dump({"hasta": valor, "motivo": "PRUEBA"}, f)

    try:
        m._mirar_enfriamiento(); script = False
    except m.Enfriando:
        script = True
    except Exception as e:
        script = f"REVENTO:{type(e).__name__}"

    with open(ENF, "w") as f:                 # el script borra el archivo si vencio
        json.dump({"hasta": valor, "motivo": "PRUEBA"}, f)
    r = subprocess.run([sys.executable, HOOK], input=EV,
                       capture_output=True, text=True)
    hook = '"permissionDecision": "deny"' in r.stdout or '"deny"' in r.stdout

    ok = (script is debe_frenar) and (hook is debe_frenar)
    if not ok:
        fallos += 1
    print(f"{nombre:42} {str(script):>10} {str(hook):>10}   "
          f"{'ok' if ok else '<<< FALLA (esperaba ' + str(debe_frenar) + ')'}")

if os.path.exists(ENF):
    os.remove(ENF)

# Sin archivo, no hay freno: no debe bloquear nada.
try:
    m._mirar_enfriamiento(); sin_archivo_script = False
except m.Enfriando:
    sin_archivo_script = True
r = subprocess.run([sys.executable, HOOK], input=EV, capture_output=True, text=True)
sin_archivo_hook = '"deny"' in r.stdout
ok = not sin_archivo_script and not sin_archivo_hook
if not ok:
    fallos += 1
print(f"{'SIN archivo (debe dejar pasar)':42} {str(sin_archivo_script):>10} "
      f"{str(sin_archivo_hook):>10}   {'ok' if ok else '<<< FALLA'}")

# Entrada ilegible: el hook no puede concluir que sea inofensiva.
r = subprocess.run([sys.executable, HOOK], input="{esto no es json",
                   capture_output=True, text=True)
ok = '"deny"' in r.stdout
if not ok:
    fallos += 1
print(f"{'entrada ILEGIBLE (debe denegar)':42} {'-':>10} {str('deny' in r.stdout):>10}   "
      f"{'ok' if ok else '<<< FALLA'}")

if os.path.exists(ENF):
    os.remove(ENF)
print("-" * 82)
fallos += malos
print(f"{'TODO OK' if not fallos else str(fallos) + ' FALLA(S)'} · "
      f"{len(CASOS) + 2 + len(VALORES)} casos")
sys.exit(1 if fallos else 0)
