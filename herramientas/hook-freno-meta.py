#!/usr/bin/env python3
"""hook-freno-meta.py — PreToolUse sobre el conector oficial de Meta Ads.

POR QUE EXISTE
  En una operación real se perdio una app con `code 200 · API access blocked`.
  No por hacer algo prohibido: por VELOCIDAD y por REINTENTAR despues de que Meta ya lo habia
  frenado. Y hay un SEGUNDO sistema de riesgo, separado del limite de la app, que
  vigila el PATRON DE LA CUENTA PUBLICITARIA — 30+ cambios de presupuesto en una
  hora, ediciones masivas en minutos. Ese salta AUNQUE la via sea 100% oficial,
  porque mira el comportamiento, no la legitimidad de la app.

  `meta_ads.py` se protege solo: enfriamiento en disco, espaciado, libro contable
  y parada dura. **El conector MCP oficial no tiene NADA de eso** — es un tool
  suelto que el modelo puede llamar en lazo. Sin este hook, todo el protocolo se
  esquiva simplemente usando la otra puerta.

  Una regla escrita en una skill depende de que el agente se acuerde. Esto lo
  ejecuta el harness, antes de cada llamada: una lección que se repite pide una
  compuerta, no otro recordatorio.

QUE HACE
  1. FRENO COMPARTIDO. Lee el MISMO archivo de enfriamiento que escribe
     meta_ads.py. Si Meta freno por una puerta, la otra tambien queda cerrada.
     Ahi BLOQUEA la llamada.
  2. ESPACIADO. Comparte el mismo archivo de ritmo: 1 s entre lecturas, 6 s entre
     escrituras, contando las dos vias juntas. Duerme lo que falte.
  3. TECHO DE ESCRITURAS. Cuenta las escrituras de la ultima hora en el libro. Si
     pasan de 25, bloquea: el umbral de Meta esta en 30+ cambios/hora y no
     conviene rozarlo.
  4. LIBRO. Anota cada llamada del conector en el mismo `meta-ads-libro.jsonl`,
     asi el conteo de Full Access y la auditoria ven las dos puertas.

FALLA CERRADA A PROPOSITO, PERO SOLO EN LO QUE IMPORTA
  Si no puede leer el enfriamiento, asume que HAY freno y bloquea: perder un turno
  es barato, perder el portafolio no. Lo que no reconoce como escritura lo trata
  como escritura.
"""
import json
import os
import re
import sys
import time
from datetime import datetime

# Windows: con la salida redirigida (así la lee Claude Code) Python escribe en
# cp1252: revienta al imprimir ✓ o →, y lee mal (o se cae) con el texto en UTF-8.
for _flujo in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _flujo.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


# fcntl solo existe en Mac y Linux. En Windows el mismo cerrojo se arma con
# msvcrt (bloquea el primer byte del archivo). Sin esto el script ni arranca
# en Windows, y el freno de escrituras queda apagado sin avisar.
try:
    import fcntl
except ImportError:
    import msvcrt

    class fcntl:  # noqa: N801 — imita solo lo que se usa en este archivo
        LOCK_EX, LOCK_NB, LOCK_UN = 2, 4, 8

        @staticmethod
        def flock(f, op):
            pos = f.tell()
            f.seek(0)
            try:
                if op & fcntl.LOCK_UN:
                    msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
                elif op & fcntl.LOCK_NB:
                    msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    # LK_LOCK reintenta ~10 s y se rinde; flock espera sin límite.
                    while True:
                        try:
                            msvcrt.locking(f.fileno(), msvcrt.LK_LOCK, 1)
                            break
                        except OSError:
                            time.sleep(0.2)
            finally:
                f.seek(pos)

LOGS = os.path.expanduser("~/herramientas/logs")
ENFRIAMIENTO = os.path.join(LOGS, "meta-ads-enfriamiento.json")
RITMO = os.path.join(LOGS, "meta-ads-ritmo")
LIBRO = os.path.join(LOGS, "meta-ads-libro.jsonl")

# El ritmo sale del tier real que Meta informa, igual que en meta_ads.py.
# development_access son 60 puntos cada 300 s (lectura 1, escritura 3), o sea
# 5 s y 15 s. Clavarlo en 1 y 6 era ir 5x mas rapido de lo que el tier aguanta.
RITMO_POR_TIER = {
    "development_access": (5.0, 15.0),
    "standard_access":    (1.0, 6.0),
    "advanced_access":    (1.0, 6.0),
}
ARCHIVO_TIER = os.path.join(LOGS, "meta-ads-tier.txt")


def _ritmo():
    """Sin dato, el mas restrictivo: falla CERRADA."""
    try:
        with open(ARCHIVO_TIER) as f:
            t = f.read().strip()
    except OSError:
        t = "development_access"
    return RITMO_POR_TIER.get(t, RITMO_POR_TIER["development_access"])

# Techo propio, por debajo del umbral de Meta (30+/hora dispara el vigilante de
# patron de cuenta). 25 deja aire y sigue permitiendo una tanda entera.
TECHO_ESCRITURAS_HORA = 25

# Lo que SOLO lee. Todo lo demas se trata como escritura: falla cerrada.
RE_LECTURA = re.compile(
    r"__ads_(get|list|search|insights|library|preview)_|"
    r"__ads_get_|__ads_[a-z_]*_get_|__ads_[a-z_]*_search|"
    r"__ads_insights_|__ads_library_search|__ads_account_get_",
    re.I)


def deniega(motivo):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": motivo}}))
    sys.exit(0)


def _epoch_hasta(v):
    """Normaliza `hasta` a epoch en SEGUNDOS. Levanta si no lo entiende.

    DELIBERADAMENTE DUPLICADO de meta_ads.py y NO importado: el control no
    comparte codigo con lo controlado (CLAUDE.md 12). Si esta funcion importara
    la del script, heredaria su punto ciego y solo probaria que el script es
    consistente consigo mismo.

    El archivo lo pueden escribir varios procesos —meta_ads.py y cualquier
    herramienta propia que comparta el freno, en epoch s | ms | ISO— asi que las
    tres formas son validas. Leer segundos como milisegundos fue un bug REAL en
    una operación: daba 1970, freno siempre vencido, y seguia llamando."""
    if isinstance(v, bool) or v is None:
        raise ValueError(repr(v))
    if isinstance(v, (int, float)):
        return float(v) / 1000.0 if float(v) > 1e11 else float(v)
    if isinstance(v, str):
        t = v.strip()
        try:
            return _epoch_hasta(float(t))
        except ValueError:
            pass
        # Python 3.9 no acepta 'Z' ni el huso compacto '-0300', solo '-03:00'.
        # '-0300' es lo que escribe strftime('%z'), o sea nuestro propio formato.
        t = re.sub(r"([+-]\d{2})(\d{2})$", r"\1:\2", t.replace("Z", "+00:00"))
        d = datetime.fromisoformat(t)                          # levanta si no es ISO
        if d.tzinfo is None:
            d = d.astimezone()
        return d.timestamp()
    raise ValueError(repr(v))


def freno_activo():
    """(bloqueado, minutos_restantes). CUALQUIER duda = bloqueado.

    Antes esto hacia `float(d.get("hasta"))` fuera del try: un `hasta` en ISO
    reventaba con ValueError, la excepcion subia hasta el `except: pass` del
    final y el hook salia 0 SIN denegar. O sea, la compuerta cuyo unico trabajo
    es fallar cerrada, fallaba ABIERTA. Encontrado a partir de un bug simetrico
    en otro lector del mismo archivo."""
    if not os.path.exists(ENFRIAMIENTO):
        return False, 0
    try:
        with open(ENFRIAMIENTO) as f:
            d = json.load(f)
        hasta = _epoch_hasta(d.get("hasta") if isinstance(d, dict) else None)
    except Exception:
        return True, 0          # ilegible o incomprensible = se asume lo peor
    if time.time() < hasta:
        return True, int((hasta - time.time()) // 60) + 1
    return False, 0


def _epoch(t):
    """El libro guarda la fecha como ISO con huso ('2030-01-15T15:30:00-0300'),
    NO como numero. Leerlo como numero fue un bug real de este archivo:
    rompia el conteo y el hook bloqueaba TODO. Se acepta cualquiera
    de las dos formas, y lo que no se entiende se ignora (no cuenta de mas)."""
    if isinstance(t, (int, float)):
        return float(t)
    if not isinstance(t, str):
        return None
    # Los primeros 19 caracteres YA son 'YYYY-MM-DDTHH:MM:SS'; el huso viene
    # despues y no hace falta. Cortar por el signo del huso es un error: la
    # propia fecha lleva guiones ('2030-01-15'.split('-0')[0] == '2030').
    try:
        return time.mktime(time.strptime(t[:19], "%Y-%m-%dT%H:%M:%S"))
    except Exception:
        return None


def escrituras_ultima_hora():
    """Cuenta las escrituras de la ultima hora en el libro COMPARTIDO: las del
    script y las del conector. El vigilante de patron de Meta mira la cuenta, no
    la puerta, asi que el conteo tambien tiene que mirar las dos."""
    if not os.path.exists(LIBRO):
        return 0
    corte, n = time.time() - 3600, 0
    try:
        with open(LIBRO) as f:
            lineas = f.readlines()[-4000:]
    except OSError:
        return TECHO_ESCRITURAS_HORA    # ilegible = se asume el techo
    for linea in lineas:
        try:
            r = json.loads(linea)
        except Exception:
            continue
        # `m` es la clave de meta_ads.py; `metodo` la que escribia este hook
        # antes de alinearse. Se aceptan las dos para no perder historial.
        metodo = r.get("m") or r.get("metodo") or "GET"
        cuando = _epoch(r.get("t"))
        if cuando is not None and cuando >= corte and metodo != "GET":
            n += 1
    return n


def esperar_turno(minimo, cuenta="_global"):
    """Mismo archivo de ritmo que meta_ads.py, y con el MISMO esquema: un JSON
    con una cola POR CUENTA PUBLICITARIA. La doc de Meta: "Rate limiting is at
    the ad account level" — cada cuenta tiene sus propios 60 puntos/300 s.
    Si las dos puertas no comparten esquema, la cola deja de servir."""
    os.makedirs(LOGS, exist_ok=True)
    with open(RITMO, "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            f.seek(0)
            crudo = f.read().strip()
            try:
                colas = json.loads(crudo) if crudo else {}
                if not isinstance(colas, dict):
                    raise ValueError
            except ValueError:
                try:
                    colas = {"_global": float(crudo)}
                except ValueError:
                    colas = {}
            ultimo = float(colas.get(cuenta, 0) or 0)
            resto = minimo - (time.time() - ultimo)
            if resto > 0:
                time.sleep(min(resto, 30))
            colas[cuenta] = time.time()
            corte = time.time() - 3600
            colas = {k: v for k, v in colas.items() if float(v or 0) >= corte}
            f.seek(0); f.truncate(); f.write(json.dumps(colas)); f.flush()
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def anotar(herramienta, escritura):
    """MISMO esquema que _anotar() de meta_ads.py: t (ISO), m, ruta, ok, code.
    Si los esquemas divergen, el conteo compartido deja de contar y el freno se
    vuelve decorativo."""
    try:
        os.makedirs(LOGS, exist_ok=True)
        with open(LIBRO, "a") as f:
            f.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                                "m": "POST" if escritura else "GET",
                                "ruta": herramienta, "ok": None,
                                "code": None, "via": "mcp"}) + "\n")
    except OSError:
        pass


def main():
    try:
        ev = json.load(sys.stdin)
        tool = ev.get("tool_name", "")
    except Exception:
        # El matcher ya acotó esto a herramientas de Meta: si no se entiende la
        # entrada, NO se puede concluir que sea inofensiva. Falla CERRADA.
        deniega("El hook del freno no pudo leer la entrada del evento. Se "
                "bloquea por precaución. Revisá ~/herramientas/hook-freno-meta.py")
        return
    if "Meta_Ads_MCP" not in tool:
        return

    escritura = not RE_LECTURA.search(tool)

    try:
        bloqueado, minutos = freno_activo()
    except Exception:
        bloqueado, minutos = True, 0    # nunca dejar pasar por un error propio
    if bloqueado:
        deniega(
            f"FRENO DE META ACTIVO — quedan ~{minutos} min.\n"
            f"Meta ya frenó las llamadas por la otra puerta y el enfriamiento está "
            f"anotado en disco. Su documentación es textual: «If you reach the "
            f"limit, stop making API calls. If you continue making calls, the call "
            f"count won't stop increasing.»\n"
            f"NO reintentes, no rotes tokens, no cambies de cuenta: eso es "
            f"exactamente lo que deja una app bloqueada. Avisale al dueño "
            f"y esperá. Archivo: {ENFRIAMIENTO}")

    if escritura:
        n = escrituras_ultima_hora()
        if n >= TECHO_ESCRITURAS_HORA:
            deniega(
                f"TECHO DE ESCRITURAS — {n} en la última hora (tope propio "
                f"{TECHO_ESCRITURAS_HORA}).\n"
                f"Meta tiene un segundo sistema de riesgo que vigila el PATRÓN de la "
                f"cuenta publicitaria —ediciones masivas en minutos— y salta aunque "
                f"la vía sea 100% oficial. Escalonar el resto en otra sesión no es "
                f"prolijidad: es lo que evita que revisen el portafolio entero.\n"
                f"Decíselo al dueño y frená.")

    lec, esc = _ritmo()
    ti = ev.get("tool_input") or {}
    cta = str(ti.get("ad_account_id") or "")
    cta = (cta if cta.startswith("act_") else f"act_{cta}") if cta else "_global"
    esperar_turno(esc if escritura else lec, cta)
    anotar(tool, escritura)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass    # un hook que rompe la sesión es peor que un hook que no avisa
    sys.exit(0)
