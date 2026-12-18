#!/usr/bin/env python3
"""meta_ads.py — cliente de la Marketing API de Meta (Graph v26.0) por la puerta
autorizada: token de usuario de sistema, nunca sesión de navegador.

POR QUE EXISTE
  Los Meta Ads AI Connectors (el MCP oficial en mcp.facebook.com/ads y su CLI,
  abiertos el 29/04/2026) gestionan campañas, conjuntos, anuncios, presupuestos
  y estados — pero NO suben archivos: leen URLs públicas, no el disco. Los mp4
  de los creativos nacen locales, en el Escritorio. Ese hueco lo tapa este
  archivo: subir el video y armar el anuncio. Todo lo demás conviene pedírselo
  al MCP oficial, que ya está mantenido por Meta.

  La otra razón: la política de Meta separa tajantemente automatizar POR LA API
  (permitido) de automatizar manejando el navegador logueado (prohibido, y es lo
  que hace que te marquen la cuenta). Acá no hay cookies ni CDP. Solo Graph API.

QUE NECESITA
  El token sale del LLAVERO de macOS; no hay que exportar nada en cada sesión.
  Se fabrica UNA sola vez:

      meta_ads.py conectar --app-id <ID>        # pide secreto y token por pantalla
      meta_ads.py conectar --app-id <ID> --negocio <ID>   # token que NO vence

  Qué hace `conectar`: canjea el token corto del Explorador de Graph por uno
  largo (60 días), comprueba que traiga ads_management + ads_read, lista las
  cuentas alcanzables y —si le pasás --negocio y el token trae
  business_management— crea el usuario de sistema, le instala la app y saca el
  token permanente. Guarda en el Llavero y RELEE para comprobar que sirve.

  Los secretos se piden por pantalla a propósito: por argumento quedarían en el
  historial del shell, y dictados a un chat quedarían en el transcript.

  Standard Access alcanza para las cuentas propias: no hace falta App Review ni
  verificación de negocio (doc de Meta).

  Opcionales, por entorno:
  META_TOKEN        pisa al del Llavero, si querés usar otro suelto
  META_AD_ACCOUNT   la cuenta publicitaria, con el act_ adelante  (act_TU_CUENTA)
  META_PAGE_ID      opcional, la página por defecto de los creativos

REGLA DE LA CASA
  Todo lo que se crea nace PAUSADO. Las operaciones que hacen gastar plata
  —prender algo, subir un presupuesto— exigen --confirmar de forma explícita.
  No hay atajo: es a propósito.

USO
  meta_ads.py cuentas
  meta_ads.py paginas
  meta_ads.py campanas [--estado ACTIVE]
  meta_ads.py conjuntos --campana <id>
  meta_ads.py anuncios [--conjunto <id>]

  meta_ads.py subir-video ~/Desktop/creativo.mp4 [--nombre "hook-01"]
  meta_ads.py miniaturas <video_id>
  meta_ads.py subir-imagen ~/Desktop/poster.jpg

  meta_ads.py crear-anuncio --conjunto <id> --video <video_id> \
      --link <URL> --titular "..." --texto "..." --cta SHOP_NOW \
      [--miniatura ~/Desktop/poster.jpg | --miniatura-url <URL>] \
      [--pagina <id>] [--nombre "..."] [--descripcion "..."]

  meta_ads.py presupuesto --conjunto <id> --diario 15000 --confirmar
  meta_ads.py pausar --anuncio <id> | --conjunto <id> | --campana <id>
  meta_ads.py prender --anuncio <id> --confirmar
  meta_ads.py limites

LIMITES QUE MUERDEN (medidos de la doc de Meta, no de un blog)
  Limited Access (el tier con el que arrancás): 60 puntos cada 300s.
  Lectura = 1 punto, escritura = 3. O sea ~20 escrituras cada 5 minutos.
  Presupuesto de un conjunto: 4 cambios por hora. Gasto: 10 cambios por día.
  Esos dos no los levanta ningún tier: son límites de la cuenta, no de la app.
"""
import argparse
import getpass
import hashlib
import hmac
import json
# Counter se usa en `ascenso` para desglosar los codigos de error. Faltaba el
# import y la funcion reventaba con NameError SOLO cuando habia fallidas — o
# sea, justo cuando el diagnostico servia. Un camino de error que nunca se
# ejecuta en la prueba feliz.
from collections import Counter
from datetime import datetime
import mimetypes
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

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

VERSION_API = "v26.0"
BASE = f"https://graph.facebook.com/{VERSION_API}"

# Panel de Impultienda > Meta / Tracking > UTMIFLOW. utm_id es el ID del anuncio.
UTM_IMPULTIENDA = ("utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}"
                   "&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}")

# Trozo de 4 MB para la subida resumible. Meta acepta más, pero con 4 MB una
# subida cortada se retoma barata y el offset que devuelve siempre cierra.
TROZO = 4 * 1024 * 1024


class ErrorMeta(Exception):
    """Un error que devolvió la Graph API, ya legible."""


# ─────────────────────────────────────────────────────────────────────────────
# Transporte
# ─────────────────────────────────────────────────────────────────────────────

CUENTA_LLAVERO = "cerebro"


def _del_llavero(servicio, obligatorio=True):
    """Lee un secreto del Llavero de macOS. Mismo patrón que el resto de las herramientas:
    ningún secreto vive en el código ni en un archivo de texto."""
    try:
        out = subprocess.run(
            ["security", "find-generic-password", "-a", CUENTA_LLAVERO,
             "-s", servicio, "-w"],
            capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        # FileNotFoundError: Windows no tiene `security` (Llavero de macOS)
        if not obligatorio:
            return None
        sys.exit(f"FALTA '{servicio}' en el Llavero. Corré: meta_ads.py conectar")


def _al_llavero(servicio, valor):
    subprocess.run(["security", "add-generic-password", "-a", CUENTA_LLAVERO,
                    "-s", servicio, "-w", valor, "-U"], check=True,
                   capture_output=True)


def _token():
    """El token sale del entorno o del Llavero, en ese orden.

    El Llavero es el camino bueno: sobrevive al reinicio, no queda en el
    historial del shell y no hay que exportar nada en cada sesión. Se llena solo
    con `meta_ads.py conectar`.
    """
    # ORDEN DE PREFERENCIA:
    #   1. META_TOKEN del entorno, para una corrida puntual con otra credencial
    #   2. `meta-token-sistema` — OPCIONAL: token de un usuario de sistema que NO
    #      VENCE, con ads_management + ads_read. Si lo compartís con otras
    #      herramientas propias, tenés una sola llave en vez de una por
    #      herramienta.
    #   3. `meta-token` — el que guarda `conectar` (de 60 días o permanente).
    t = (os.environ.get("META_TOKEN")
         or _del_llavero("meta-token-sistema", obligatorio=False)
         or _del_llavero("meta-token", obligatorio=False))
    if not t:
        sys.exit("No hay token de Meta.\n"
                 "  Fabricalo con:  python3 meta_ads.py conectar --help\n"
                 "  (o exportá META_TOKEN si ya tenés uno)")
    return t


def _cuenta(explicita=None):
    c = explicita or os.environ.get("META_AD_ACCOUNT")
    if not c:
        sys.exit("Falta META_AD_ACCOUNT (formato act_TU_CUENTA).")
    return c if c.startswith("act_") else f"act_{c}"


ULTIMOS_LIMITES = {}

LOGS = os.path.expanduser("~/herramientas/logs")
ENFRIAMIENTO = os.path.join(LOGS, "meta-ads-enfriamiento.json")
LIBRO = os.path.join(LOGS, "meta-ads-libro.jsonl")

# Ritmo. Nace de una operación real, donde una app
# terminó con `code 200 · API access blocked` por velocidad, no por hacer nada
# prohibido. Meta tiene además un segundo sistema de riesgo que vigila el PATRÓN
# de la cuenta publicitaria —ediciones masivas en minutos— y salta aunque la vía
# sea 100% oficial. Por eso las escrituras van más espaciadas que las lecturas.
# El ritmo NO es fijo: sale del presupuesto real del tier en que esta la app,
# que Meta informa en el header `ads_api_access_tier` de cada respuesta.
#
#   development_access · 60 puntos cada 300 s  (lectura 1 pto, escritura 3)
#        → 1 lectura cada 5 s, 1 escritura cada 15 s
#   standard_access    · 9000 puntos cada 300 s
#        → alcanza de sobra con 1 s y 6 s
#
# Verificado en la doc de Meta. Antes estaba clavado en 1 s y
# 6 s, que en development_access es ir 5x y 2,5x mas rapido de lo que el tier
# aguanta de forma sostenida: el freno del 75/90% atrapaba el pico, pero el
# ritmo base empujaba contra el techo todo el tiempo.
RITMO_POR_TIER = {
    "development_access": (5.0, 15.0),
    "standard_access":    (1.0, 6.0),
    "advanced_access":    (1.0, 6.0),
}
ARCHIVO_TIER = os.path.join(os.path.expanduser("~/herramientas/logs"),
                            "meta-ads-tier.txt")


def _tier_conocido():
    """El ultimo tier que Meta informo. Vive en disco para que lo comparta
    cualquier proceso nuevo. Sin dato, se asume el MAS restrictivo."""
    try:
        with open(ARCHIVO_TIER) as f:
            t = f.read().strip()
        return t if t in RITMO_POR_TIER else "development_access"
    except OSError:
        return "development_access"


def _guardar_tier(t):
    # Ojo: no alcanza con comparar contra _tier_conocido(), porque sin archivo
    # ese devuelve el valor por defecto y el guardado se saltea justo cuando
    # hacia falta. Se escribe salvo que el ARCHIVO ya diga lo mismo.
    if t not in RITMO_POR_TIER:
        return
    try:
        with open(ARCHIVO_TIER) as f:
            if f.read().strip() == t:
                return
    except OSError:
        pass
    try:
        os.makedirs(os.path.dirname(ARCHIVO_TIER), exist_ok=True)
        with open(ARCHIVO_TIER, "w") as f:
            f.write(t)
    except OSError:
        pass


def _pausa(metodo):
    lectura, escritura = RITMO_POR_TIER[_tier_conocido()]
    return lectura if metodo == "GET" else escritura


# Se conservan como referencia y para el modo mas restrictivo por defecto.
PAUSA_LECTURA, PAUSA_ESCRITURA = RITMO_POR_TIER["development_access"]

# Códigos de estrangulamiento. NUNCA se reintentan: la doc de Meta dice textual
# "If you reach the limit, stop making API calls. If you continue making calls,
# the call count won't stop increasing." Reintentar es lo que mata la app.
FRENOS = {4, 17, 32, 613, 80000, 80003, 80004, 80014}

RITMO = os.path.join(LOGS, "meta-ads-ritmo")
CERROJO = os.path.join(LOGS, "meta-ads.lock")

SIMULACRO = [False]     # con --simulacro no se escribe nada; se muestra qué haría
_CERROJO_VIVO = []      # hay que mantener el archivo abierto o se suelta el flock


def _tomar_cerrojo():
    """Un solo escritor. Si dos procesos llaman a la vez, ninguno sabe cuánto
    cupo queda de verdad — y es común trabajar con varias sesiones en simultáneo.
    """
    os.makedirs(LOGS, exist_ok=True)
    # Espera su turno hasta 25 min en vez de morir (13/12: el bot Luca de las 01:00 murio porque
    # el vigia de relanzamiento tenia el cerrojo, y el dia quedo sin decisiones).
    limite = time.time() + 25 * 60
    while True:
        f = open(CERROJO, "a")
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            break
        except OSError:
            f.close()
            if time.time() < limite:
                time.sleep(10)
                continue
        raise ErrorMeta(
            "hay OTRA corrida de meta_ads.py en curso. Dos escritores a la vez "
            "hacen que ninguno sepa cuánto cupo queda. Esperá a que termine.")
    f.write(f"{os.getpid()} {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.flush()
    _CERROJO_VIVO.append(f)


def _cuenta_de(ruta):
    """De qué cuenta publicitaria es esta llamada. `_global` si no aplica."""
    m = re.search(r"act_\d+", str(ruta))
    if m:
        return m.group(0)
    env = os.environ.get("META_AD_ACCOUNT", "")
    if env:
        return env if env.startswith("act_") else f"act_{env}"
    return "_global"


def _esperar_turno(minimo, cuenta="_global"):
    """El ritmo se comparte entre procesos: vive en un archivo, no en memoria.

    Un contador en memoria hace que dos procesos crean que están espaciando
    bien mientras golpean la API al mismo tiempo.

    LA COLA ES POR CUENTA PUBLICITARIA, no global. La doc de Meta es textual:
    "Rate limiting is at the ad account level" — cada cuenta tiene sus propios
    60 puntos cada 300 s. Una cola unica hacia esperar por la cuenta B lo que
    solo debia la cuenta A: mas lento sin proteger mas. Corregido despues de
    verificarlo en la doc.
    """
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
                # Formato viejo: un solo numero suelto. Se migra a _global.
                try:
                    colas = {"_global": float(crudo)}
                except ValueError:
                    colas = {}
            ultimo = float(colas.get(cuenta, 0) or 0)
            resto = minimo - (time.time() - ultimo)
            if resto > 0:
                time.sleep(resto)
            colas[cuenta] = time.time()
            # Se poda lo viejo para que el archivo no crezca sin fin.
            corte = time.time() - 3600
            colas = {k: v for k, v in colas.items() if float(v or 0) >= corte}
            f.seek(0)
            f.truncate()
            f.write(json.dumps(colas))
            f.flush()
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


class Enfriando(ErrorMeta):
    """Hay un enfriamiento activo en disco. Ni siquiera se intenta la llamada."""


class HastaIlegible(Exception):
    """El archivo de freno existe pero su `hasta` no se entiende."""


def _epoch_hasta(v):
    """Normaliza el `hasta` del freno a epoch en SEGUNDOS.

    POR QUE EXISTE (bug real, simetrico del nuestro): otro lector escrito en
    JavaScript leia nuestro `hasta` con `new Date(d.hasta)`. Nosotros escribimos
    `time.time()+segundos`, que son SEGUNDOS; JavaScript lo interpreta como
    MILISEGUNDOS -> 1970 -> freno siempre vencido -> el otro seguia llamando. Su
    prueba paso porque la escribio en ISO: probo su propio formato, no el nuestro.

    El nuestro tenia el mismo agujero al reves. El archivo es un contrato entre
    varios escritores (este script y cualquier herramienta propia que lo lea o
    lo escriba, en epoch s | ms | ISO), asi que el lector acepta las tres formas
    y lo que no entiende NO se toma como "sin freno".
    """
    if isinstance(v, bool) or v is None:
        raise HastaIlegible(repr(v))
    if isinstance(v, (int, float)):
        # epoch en segundos ~1.8e9; en milisegundos ~1.8e12. El corte en 1e11
        # separa limpio: 1e11 s es el año 5138 y 1e11 ms es 1973.
        return float(v) / 1000.0 if float(v) > 1e11 else float(v)
    if isinstance(v, str):
        t = v.strip()
        try:                          # numero venido como texto: "1786..."
            return _epoch_hasta(float(t))
        except ValueError:
            pass
        # ISO. `fromisoformat` respeta el huso cuando viene; si no viene, se
        # asume hora local (que es como lo escribe este script).
        # OJO PYTHON 3.9 (el que trae macOS): su `fromisoformat` NO acepta ni la
        # 'Z' ni el huso compacto '-0300' — solo '-03:00'. Y '-0300' es
        # justamente lo que produce `time.strftime('%z')`, que es como este
        # mismo archivo escribe las fechas del libro. Sin normalizar, un `hasta`
        # en nuestro propio formato de casa quedaba ILEGIBLE y el freno se
        # trababa encendido para siempre. Verificado en vivo.
        t = re.sub(r"([+-]\d{2})(\d{2})$", r"\1:\2", t.replace("Z", "+00:00"))
        try:
            d = datetime.fromisoformat(t)
        except ValueError:
            raise HastaIlegible(repr(v))
        if d.tzinfo is None:
            d = d.astimezone()
        return d.timestamp()
    raise HastaIlegible(repr(v))


def _mirar_enfriamiento():
    """Un proceso nuevo también respeta el freno: vive en disco, no en memoria.

    FALLA CERRADA. Si el archivo existe pero no se entiende, se asume que HAY
    freno: alguien lo escribió por algo. Perder un turno es barato; seguir
    llamando después de que Meta frenó es lo que dejó bloqueada una app en una
    operación real."""
    try:
        with open(ENFRIAMIENTO) as f:
            d = json.load(f)
    except OSError:
        return                        # no hay archivo = no hay freno
    except json.JSONDecodeError:
        raise Enfriando(
            f"el archivo de freno {ENFRIAMIENTO} existe pero está ilegible. "
            f"Se asume freno ACTIVO. Miralo a mano antes de seguir.")
    if not isinstance(d, dict):
        raise Enfriando(f"{ENFRIAMIENTO} no es un objeto. Se asume freno ACTIVO.")
    try:
        hasta = _epoch_hasta(d.get("hasta"))
    except HastaIlegible as e:
        raise Enfriando(
            f"el freno tiene un `hasta` que no se entiende ({e}). Se asume "
            f"ACTIVO. Formatos válidos: epoch en segundos, en milisegundos o ISO.")
    faltan = hasta - time.time()
    if faltan > 0:
        raise Enfriando(
            f"enfriamiento activo por {int(faltan//60)} min {int(faltan%60)} s "
            f"— motivo: {d.get('motivo', '?')}. No se llama a nada hasta que pase.")
    os.remove(ENFRIAMIENTO)


def _avisar_al_panel(segundos, motivo):
    """Propaga el freno a una herramienta propia desplegada en la nube (si la
    tenés), que no ve este disco.

    Sin esto, Meta nos frena, el script para, y un cron remoto que consulte la
    misma cuenta sigue llamando — justo el escenario que en una operación real
    costó una app. Es OPCIONAL y viene APAGADO: si no cargaste en el Llavero
    `meta-freno-remoto-url` (la base; se le agrega /api/freno) y
    `meta-freno-remoto-secret`, no hace nada. El freno local manda igual, así
    que un fallo acá nunca puede desfrenar nada."""
    url = _del_llavero("meta-freno-remoto-url", obligatorio=False)
    secreto = _del_llavero("meta-freno-remoto-secret", obligatorio=False)
    if not url or not secreto:
        return
    try:
        cuerpo = json.dumps({"segundos": int(segundos), "motivo": motivo}).encode()
        pedido = urllib.request.Request(
            url.rstrip("/") + "/api/freno", data=cuerpo, method="POST",
            headers={"Authorization": f"Bearer {secreto}",
                     "Content-Type": "application/json"})
        with urllib.request.urlopen(pedido, timeout=5) as r:
            print(f"  [freno] propagado a la herramienta remota ({r.status})")
    except Exception as e:
        print(f"  [aviso] no se pudo avisar a la herramienta remota ({type(e).__name__}). "
              f"El freno local SÍ está puesto. Avisale al dueño.")


def _frenar(segundos, motivo):
    os.makedirs(LOGS, exist_ok=True)
    with open(ENFRIAMIENTO, "w") as f:
        json.dump({"hasta": time.time() + segundos, "motivo": motivo,
                   "escrito": time.strftime("%Y-%m-%d %H:%M:%S")}, f)
    _avisar_al_panel(segundos, motivo)


def _anotar(metodo, ruta, ok, codigo=None):
    """El libro contable. Full Access pide ≥500 llamadas en 15 días con <15% de
    error: cada error de más retrasa el ascenso, así que conviene verlo."""
    try:
        os.makedirs(LOGS, exist_ok=True)
        with open(LIBRO, "a") as f:
            f.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                                "m": metodo, "ruta": ruta.split("?")[0],
                                "ok": ok, "code": codigo,
                                "q": os.path.basename(sys.argv[0] or "?")[:40]}) + "\n")  # quien llama (14/12, medir llamadas/hora)
    except OSError:
        pass


# Los porcentajes vienen con nombres distintos según el header. El de insights
# NO usa `call_count`: usa `app_id_util_pct` / `acc_id_util_pct`. Un parser que
# solo busque `call_count` queda ciego al cupo de insights, que es justo el que
# quema un reporte diario de métricas (su cupo es aparte: 600 + 400 × anuncios).
CAMPOS_PCT = ("call_count", "total_cputime", "total_time",
              "app_id_util_pct", "acc_id_util_pct")

HEADERS_USO = ("x-business-use-case-usage", "x-ad-account-usage",
               "x-app-usage", "x-fb-ads-insights-throttle")


def _leer_limites(headers):
    """Lee los headers de uso y frena ANTES que Meta, con umbrales propios.

    Son porcentajes de 0 a 100: al 100 te bloquean. El SDK oficial los esconde
    — por eso este cliente es de biblioteca estándar y no `facebook-business`.
    """
    pico = 0

    def _mirar(e):
        nonlocal pico
        if not isinstance(e, dict):
            return
        for k in CAMPOS_PCT:
            v = e.get(k)
            if isinstance(v, (int, float)):
                pico = max(pico, int(v))
        if e.get("ads_api_access_tier"):
            ULTIMOS_LIMITES["_tier"] = e["ads_api_access_tier"]
            _guardar_tier(e["ads_api_access_tier"])
        espera = int(e.get("estimated_time_to_regain_access") or 0)
        if espera:
            # ANTES esto solo escribia el archivo y la corrida SEGUIA llamando.
            # El proceso siguiente quedaba frenado, pero el que estaba en curso
            # no: exactamente lo que dejo una app bloqueada en una operación
            # real. Cuando Meta dice cuanto hay que esperar, ya te esta frenando
            # — se corta acá mismo. Bug encontrado probando el freno.
            _frenar(espera * 60, f"Meta pidió esperar {espera} min")
            raise Enfriando(
                f"Meta pidió esperar {espera} min (estimated_time_to_regain_access). "
                f"PARADA DURA anotada en disco. No reintentar, no rotar tokens, "
                f"no cambiar de cuenta.")

    for h in HEADERS_USO:
        crudo = headers.get(h)
        if not crudo:
            continue
        try:
            dato = json.loads(crudo)
        except json.JSONDecodeError:
            ULTIMOS_LIMITES[h] = crudo
            continue
        ULTIMOS_LIMITES[h] = dato
        _mirar(dato)                      # forma plana (insights throttle)
        if isinstance(dato, dict):        # forma anidada por cuenta (BUC)
            for v in dato.values():
                for e in (v if isinstance(v, list) else [v]):
                    _mirar(e)

    ULTIMOS_LIMITES["_pico"] = pico
    if pico >= 90:
        _frenar(30 * 60, f"uso al {pico}% — enfriamiento preventivo de 30 min")
        raise Enfriando(f"uso al {pico}%. Freno 30 min antes de que frene Meta.")
    if pico >= 75:
        print(f"  ⚠ uso al {pico}%; espacio 10 s entre llamadas", file=sys.stderr)
        time.sleep(10)



def _blindaje(metodo, ruta, cuerpo):  # BLINDAJE-MEJORAS-IA
    import blindaje_meta
    return blindaje_meta.blindar_pedido(metodo, ruta, cuerpo)

_PIXEL_REINTENTO = [False]


def _pixel_y_cuenta(ruta, cuerpo):
    """Para el error 1815045: de que pixel y que cuenta se trata (lee el conjunto si hace falta)."""
    txt = json.dumps(cuerpo or {})
    px = re.search(r'pixel_id\\?"?\s*[:=]\s*\\?"?(\d{8,})', txt)
    cuenta = re.search(r"act_(\d+)", str(ruta))
    obj = None
    if not px or not cuenta:
        m = re.match(r"/?(\d+)/ads$", str(ruta))
        adset = m.group(1) if m else (cuerpo or {}).get("adset_id")
        if adset:
            obj = _pedir("GET", f"/{adset}", params={"fields": "account_id,promoted_object"})
            px = px or (str((obj.get("promoted_object") or {}).get("pixel_id") or "") or None)
            cuenta = cuenta or obj.get("account_id")
    px = px.group(1) if hasattr(px, "group") else px
    cuenta = cuenta.group(1) if hasattr(cuenta, "group") else cuenta
    return px, cuenta


def _compartir_pixel_y_reintentar(ruta, cuerpo):
    try:
        px, cuenta = _pixel_y_cuenta(ruta, cuerpo)
        if not (px and cuenta):
            return False
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "compartir-pixel.py"),
                            str(px), str(cuenta)], capture_output=True, text=True, timeout=120)
        print(f"  [PIXEL 1815045] compartir-pixel.py {px} {cuenta} -> rc {r.returncode}: {(r.stdout or r.stderr).strip()[-200:]}")
        return r.returncode == 0
    except Exception as e:
        print(f"  [PIXEL 1815045] no pude compartir el pixel: {e}")
        return False


def _regional(metodo, ruta, cuerpo):
    """Conjunto con SG o TW en el targeting: exige regional_regulated_categories y
    regional_regulation_identities (beneficiario y pagador). Completa con
    identidades-regionales.json; si no hay id verificado, frena con mensaje claro.
    Leccion 2026-12-14 (Idioma Japones S/O, aviso Lugares limitados en Singapur)."""
    if metodo == "GET" or not isinstance(cuerpo, dict) or "targeting" not in cuerpo:
        return cuerpo
    t = cuerpo["targeting"]
    try:
        t = json.loads(t) if isinstance(t, str) else (t or {})
    except ValueError:
        return cuerpo
    paises = set((t.get("geo_locations") or {}).get("countries") or [])
    reg = paises & {"SG", "TW"}
    if not reg:
        return cuerpo
    try:
        ids = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          "identidades-regionales.json"), encoding="utf-8"))
    except (OSError, ValueError):
        ids = {}
    def _l(v):
        if isinstance(v, str):
            try: return json.loads(v)
            except ValueError: return None
        return v
    cats = list(_l(cuerpo.get("regional_regulated_categories")) or [])
    idn = dict(_l(cuerpo.get("regional_regulation_identities")) or {})
    falta = []
    for p in sorted(reg):
        d = ids.get(p) or {}
        cat = d.get("categoria") or ("SINGAPORE_UNIVERSAL" if p == "SG" else "TAIWAN_UNIVERSAL")
        pre = cat.lower()
        if cat not in cats:
            cats.append(cat)
        for rol in ("beneficiary", "payer"):
            k = f"{pre}_{rol}"
            if not idn.get(k):
                if d.get(rol):
                    idn[k] = d[rol]
                else:
                    falta.append(k)
    if falta:
        raise RuntimeError(
            "REGULACION REGIONAL: el conjunto apunta a " + ",".join(sorted(reg)) +
            " sin identidad verificada (" + ", ".join(falta) + "). Meta lo deja con "
            "'lugares limitados'. Carga el id en herramientas/identidades-regionales.json "
            "o saca ese pais del targeting.")
    c = dict(cuerpo)
    c["regional_regulated_categories"] = json.dumps(cats)
    c["regional_regulation_identities"] = json.dumps(idn)
    return c


def _pedir(metodo, ruta, params=None, cuerpo=None, binario=None, token=None,
           sin_token=False):
    """Una llamada a la Graph API. `binario` es (campo, nombre, bytes).

    Sin reintentos ante un freno de Meta: parada dura y enfriamiento en disco.
    Los reintentos son exactamente lo que bloquea la app.

    ESTE ES EL ÚNICO CAMINO HTTP DEL ARCHIVO. No agregues otro: cualquier llamada
    que no pase por acá se saltea el enfriamiento, el espaciado y el libro. Si
    necesitás un token distinto al del Llavero (por ejemplo al fabricarlo),
    pasalo en `token` — no escribas un urlopen aparte.
    """
    _mirar_enfriamiento()
    cuerpo = _blindaje(metodo, ruta, cuerpo)  # BLINDAJE-MEJORAS-IA (reponer-blindaje.py)
    cuerpo = _regional(metodo, ruta, cuerpo)  # SG/TW: categoria + identidades (2026-12-14)

    # Simulacro: las lecturas pasan (son baratas y hacen falta para decidir);
    # ninguna escritura sale. Todo script se corre así antes que de verdad.
    if SIMULACRO[0] and metodo != "GET":
        campos = {k: v for k, v in (cuerpo or {}).items()}
        if binario:
            campos[binario[0]] = f"<{binario[1]}, {len(binario[2])} bytes>"
        print(f"  [SIMULACRO] {metodo} /{ruta.lstrip('/')}")
        for k, v in campos.items():
            print(f"      {k} = {str(v)[:120]}")
        return {"id": f"SIMULACRO_{abs(hash(ruta + str(campos))) % 10**15}",
                "video_id": "SIMULACRO_VIDEO", "upload_session_id": "SIM",
                "start_offset": "0", "end_offset": "0", "success": True,
                "images": {"x": {"hash": "SIMULACRO_HASH"}}}

    # Ritmo: nunca dos llamadas pegadas, ni siquiera desde procesos distintos.
    _esperar_turno(_pausa(metodo), _cuenta_de(ruta))

    params = dict(params or {})
    if not sin_token:
        params["access_token"] = token or _token()
    url = f"{BASE}/{ruta.lstrip('/')}"

    if metodo == "GET":
        url += "?" + urllib.parse.urlencode(params)
        datos, ctype = None, None
    elif binario:
        datos, ctype = _multipart({**params, **(cuerpo or {})}, binario)
    else:
        datos = urllib.parse.urlencode({**params, **(cuerpo or {})}).encode()
        ctype = "application/x-www-form-urlencoded"

    req = urllib.request.Request(url, data=datos, method=metodo)
    if ctype:
        req.add_header("Content-Type", ctype)

    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            cuerpo_r = json.loads(r.read().decode())
            _anotar(metodo, ruta, True)
            _leer_limites(r.headers)      # puede frenar para la PRÓXIMA llamada
            return cuerpo_r
    except urllib.error.HTTPError as e:
        texto = e.read().decode(errors="replace")
        try:
            err = json.loads(texto).get("error", {})
        except json.JSONDecodeError:
            err = {"message": texto}
        codigo = err.get("code")
        sub = err.get("error_subcode")
        _anotar(metodo, ruta, False, codigo)

        # PIXEL SIN COMPARTIR (Franco 2026-12-14, Ecografia RO 24 h sin anuncios): 1815045 = la cuenta no tiene
        # acceso al pixel -> compartir-pixel.py <pixel> <cuenta> y reintentar UNA vez. Fuente: ficha-regla-anuncios-meta.
        if (sub == 1815045 or "1815045" in texto) and metodo == "POST" and not _PIXEL_REINTENTO[0]:
            arreglo = _compartir_pixel_y_reintentar(ruta, cuerpo)
            if arreglo:
                _PIXEL_REINTENTO[0] = True
                try:
                    return _pedir(metodo, ruta, params=None if not params else {k: v for k, v in params.items() if k != "access_token"},
                                  cuerpo=cuerpo, binario=binario, token=token, sin_token=sin_token)
                finally:
                    _PIXEL_REINTENTO[0] = False

        if codigo in FRENOS:
            espera = 0
            for h in ("x-business-use-case-usage", "x-app-usage"):
                m = re.search(r'"estimated_time_to_regain_access":\s*(\d+)',
                              e.headers.get(h, "") or "")
                if m:
                    espera = max(espera, int(m.group(1)) * 60)
            espera = espera or 30 * 60
            _frenar(espera, f"code {codigo} — Meta frenó")
            raise ErrorMeta(
                f"[{codigo}] Meta frenó las llamadas. PARADA DURA de "
                f"{espera//60} min, anotada en disco. No reintentar ni rotar "
                f"tokens: seguir llamando hace que el contador no baje nunca.")

        if codigo == 200:
            # OJO: el 200 NO siempre es la app bloqueada. Meta lo usa para
            # "Permissions error" en general. En una operación real este mensaje
            # dio una falsa alarma de app bloqueada cuando en realidad al usuario de
            # sistema le faltaba MANAGE/ADVERTISE en ESA cuenta puntual — la app
            # estaba perfecta y leyendo con dos credenciales.
            #
            # Lo que distingue es el subcodigo y el texto de Meta, no el 200 solo.
            # Por eso ahora se muestra SIEMPRE el mensaje textual del proveedor y
            # el veredicto va como hipotesis, nunca como hecho.
            # 2026-12-08: 1487194 con la pagina ya asignada fue transitorio; antes de
            # pedirle permisos a Franco: /me/accounts tasks + repetir la llamada.
            falta_permiso = sub in (1815694,) or "permission" in str(
                err.get("message", "")).lower()
            if falta_permiso:
                raise ErrorMeta(
                    f"[200/{sub or '-'}] {err.get('message', texto)}"
                    f"{chr(10)}  Meta dice: {err.get('error_user_msg', '(sin detalle)')}"
                    f"{chr(10)}  CAUSA PROBABLE: el token tiene el permiso de la API "
                    f"(ads_management) pero al usuario le falta MANAGE o ADVERTISE en "
                    f"ESA cuenta. Son dos capas distintas."
                    f"{chr(10)}  Chequealo asi, y NO asumas que la app esta bloqueada:"
                    f"{chr(10)}    GET /{{system-user-id}}/assigned_ad_accounts?fields=tasks")
            raise ErrorMeta(
                f"[200/{sub or '-'}] {err.get('message', texto)}"
                f"{chr(10)}  Meta dice: {err.get('error_user_msg', '(sin detalle)')}"
                f"{chr(10)}  PUEDE ser la app bloqueada (asi se perdio una en una operación real). "
                f"VERIFICALO antes de asustarte: si otra credencial sigue leyendo, la "
                f"app esta viva y esto es otra cosa.")

        pista = f"\n  pista: {err['error_user_msg']}" if err.get("error_user_msg") else ""
        raise ErrorMeta(f"[{codigo}/{sub or '-'}] {err.get('message', texto)}{pista}")
    except urllib.error.URLError as e:
        _anotar(metodo, ruta, False, "red")
        raise ErrorMeta(f"red: {e}")


def _multipart(campos, binario):
    """Arma un cuerpo multipart/form-data sin dependencias externas."""
    borde = "----metaads" + os.urandom(12).hex()
    salida = bytearray()
    for k, v in campos.items():
        salida += f"--{borde}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
    campo, nombre, contenido = binario
    tipo = mimetypes.guess_type(nombre)[0] or "application/octet-stream"
    salida += (
        f"--{borde}\r\nContent-Disposition: form-data; name=\"{campo}\"; "
        f"filename=\"{nombre}\"\r\nContent-Type: {tipo}\r\n\r\n"
    ).encode()
    salida += contenido + b"\r\n"
    salida += f"--{borde}--\r\n".encode()
    return bytes(salida), f"multipart/form-data; boundary={borde}"


# ─────────────────────────────────────────────────────────────────────────────
# Lectura
# ─────────────────────────────────────────────────────────────────────────────

def cmd_cuentas(a):
    r = _pedir("GET", "me/adaccounts",
               {"fields": "id,name,account_status,currency,amount_spent", "limit": 100})
    for c in r.get("data", []):
        estado = "activa" if c.get("account_status") == 1 else f"estado {c.get('account_status')}"
        print(f"{c['id']:<22} {c.get('name', '-'):<40} {c.get('currency', '')} · {estado}")


def cmd_paginas(a):
    r = _pedir("GET", "me/accounts", {"fields": "id,name", "limit": 100})
    for p in r.get("data", []):
        print(f"{p['id']:<20} {p.get('name', '-')}")


def cmd_campanas(a):
    params = {"fields": "id,name,objective,status,effective_status,daily_budget,"
                        "lifetime_budget,bid_strategy", "limit": 200}
    if a.estado:
        params["effective_status"] = json.dumps([a.estado])
    r = _pedir("GET", f"{_cuenta(a.cuenta)}/campaigns", params)
    for c in r.get("data", []):
        pres = c.get("daily_budget") or c.get("lifetime_budget") or "-"
        print(f"{c['id']:<20} {c.get('effective_status', ''):<12} {pres:>10}  "
              f"{c.get('objective', ''):<22} {c.get('name', '')}")


def cmd_conjuntos(a):
    params = {"fields": "id,name,status,effective_status,daily_budget,lifetime_budget,"
                        "optimization_goal,billing_event,campaign_id", "limit": 200}
    ruta = f"{a.campana}/adsets" if a.campana else f"{_cuenta(a.cuenta)}/adsets"
    for s in _pedir("GET", ruta, params).get("data", []):
        pres = s.get("daily_budget") or s.get("lifetime_budget") or "(CBO)"
        print(f"{s['id']:<20} {s.get('effective_status', ''):<12} {pres:>10}  "
              f"{s.get('optimization_goal', ''):<22} {s.get('name', '')}")


def cmd_anuncios(a):
    params = {"fields": "id,name,status,effective_status,adset_id,creative{id}", "limit": 200}
    ruta = f"{a.conjunto}/ads" if a.conjunto else f"{_cuenta(a.cuenta)}/ads"
    for d in _pedir("GET", ruta, params).get("data", []):
        print(f"{d['id']:<20} {d.get('effective_status', ''):<14} {d.get('name', '')}")


# ─────────────────────────────────────────────────────────────────────────────
# Conectar — fabricar la llave sin hacer los 10 pasos a mano
# ─────────────────────────────────────────────────────────────────────────────
def _prueba_proof(token, secreto):
    return hmac.new(secreto.encode(), token.encode(), hashlib.sha256).hexdigest()


def _sin_token(metodo, ruta, params):
    """Llamada a Graph con un token explícito, PERO por el camino guardado.

    Durante `conectar` todavía no hay token en el Llavero, así que no se puede
    usar _token(). Lo único que cambia es de dónde sale la credencial: el
    enfriamiento en disco, el espaciado entre procesos, el libro contable y la
    parada dura ante un freno son exactamente los mismos.

    Escrito así a propósito: la primera versión de esta función llamaba a
    urlopen por su cuenta y se saltaba las cuatro guardas. Un camino sin guardas
    no es un atajo: es el que un día alguien reusa para otra cosa y termina en
    `code 200 · API access blocked`, que es como se pierde una app.

    El canje del token corto NO lleva `access_token`: sus credenciales son
    client_id + client_secret + fb_exchange_token, que van en los params. Por eso
    el pop es opcional y se avisa con `sin_token` — dar por hecho que toda llamada
    trae token reventó este comando la primera vez que se corrió.
    """
    p = dict(params)
    token = p.pop("access_token", None)
    return _pedir(metodo, ruta, params=p, token=token, sin_token=(token is None))


def cmd_conectar(a):
    print("\n  Fabricando la llave para que los anuncios salgan de TU disco.\n")

    # Los secretos NO se pasan por argumento: quedarían en el historial del shell
    # y, si se los dicta a un chat, en el transcript. Se piden acá y no se
    # imprimen nunca.
    if not a.app_secret:
        a.app_secret = getpass.getpass("  Clave secreta de la app: ").strip()
    if not a.token_corto:
        a.token_corto = getpass.getpass("  Token del Explorador de Graph: ").strip()
    if not a.app_secret or not a.token_corto:
        sys.exit("  [error] Faltó uno de los dos. Nada que hacer.")

    # Guarda local, ANTES de gastar una llamada. Los dos valores se distinguen a
    # simple vista: la clave de la app son 32 caracteres hexadecimales; el token
    # de usuario empieza con "EAA". Cuando se piden a ciegas es facilísimo
    # pegarlos al revés, y Meta devuelve un 190 críptico que no lo dice.
    parece_secreto = lambda s: bool(re.fullmatch(r"[0-9a-f]{32}", s))
    parece_token = lambda s: s.startswith("EAA") and len(s) > 50
    if parece_token(a.app_secret) and parece_secreto(a.token_corto):
        sys.exit("\n  [error] Están al revés: pegaste el TOKEN donde va la clave\n"
                 "          secreta, y la clave donde va el token. Corré de nuevo\n"
                 "          y prestá atención al orden (primero la clave).")
    if not parece_secreto(a.app_secret):
        print("\n  [aviso] La clave secreta no tiene la forma esperada (32 caracteres\n"
              "          hexadecimales). Si el paso 1 falla, es por acá.")
    if not parece_token(a.token_corto):
        sys.exit("\n  [error] Eso no parece un token de usuario: los de Meta empiezan\n"
                 "          con 'EAA' y son largos. Lo que pegaste "
                 f"{'empieza con ' + a.token_corto[:6] + '…' if a.token_corto else 'está vacío'}"
                 f" ({len(a.token_corto)} caracteres).\n"
                 "          Sacá uno nuevo en el Explorador de la API Graph y copialo\n"
                 "          con el botón de copiar, no seleccionando con el mouse.")
    print()

    # ── 1 · el token corto se cambia por uno largo (60 dias) ──────────────
    print("  1/5 · canjeando el token corto por uno de 60 días…")
    try:
        r = _sin_token("GET", "oauth/access_token", {
            "grant_type": "fb_exchange_token",
            "client_id": a.app_id,
            "client_secret": a.app_secret,
            "fb_exchange_token": a.token_corto,
        })
    except ErrorMeta as e:
        sys.exit(f"      [error] {e}\n"
                 "      Revisá que el app-id y el app-secret sean de la MISMA app\n"
                 "      y que el token corto no tenga más de una hora.")
    token = r["access_token"]
    print(f"      [ok] token largo obtenido")

    # ── 2 · que diga quien es y que permisos trae ─────────────────────────
    print("  2/5 · comprobando permisos…")
    d = _sin_token("GET", "debug_token",
                   {"input_token": token, "access_token": token})["data"]
    scopes = set(d.get("scopes", []))
    vence = d.get("expires_at", 0)
    faltan = {"ads_management", "ads_read"} - scopes
    if faltan:
        sys.exit(f"      [error] Al token le faltan permisos: {', '.join(sorted(faltan))}\n"
                 "      Volvé al Explorador de la API de Graph, agregalos y sacá otro token.")
    cuando = "no vence" if not vence else time.strftime("%d/%m/%Y", time.localtime(vence))
    # Se imprimen TODOS los permisos que trae el token, no una lista fija. La
    # version anterior filtraba por tres nombres quemados y ocultaba los de
    # Pagina: el dueño creyo que el token habia salido mal cuando estaba
    # perfecto. Un chequeo que no muestra lo que midio no sirve de chequeo.
    utiles = sorted(s for s in scopes if s != "public_profile")
    print(f"      [ok] {len(utiles)} permiso(s) · vence: {cuando}")
    for s in utiles:
        print(f"           · {s}")

    # ── 3 · a que cuentas llega ────────────────────────────────────────────
    print("  3/5 · buscando tus cuentas publicitarias…")
    r = _sin_token("GET", "me/adaccounts",
                   {"access_token": token, "limit": 200,
                    "fields": "account_id,name,currency,business"})
    cuentas = r.get("data", [])
    print(f"      [ok] {len(cuentas)} cuenta(s) alcanzable(s)")

    # ── 4 · permanente, si se puede ────────────────────────────────────────
    permanente = False
    if a.negocio:
        if "business_management" not in scopes:
            print("  4/5 · [skip] para el token permanente hace falta el permiso\n"
                  "        business_management, y este token no lo trae.")
        else:
            print(f"  4/5 · usuario de sistema en el negocio {a.negocio}…")
            try:
                # IDEMPOTENTE: si ya existe uno con este nombre, se REUSA.
                # Meta permite UN solo usuario de sistema administrador por
                # negocio en acceso limitado; un segundo intento choca contra
                # `3965/1690142 · maximum number of admin system user limit`
                # y deja el trabajo a medias.
                previos = _sin_token("GET", f"{a.negocio}/system_users", {
                    "access_token": token, "fields": "id,name,role", "limit": 50})
                mio = next((u for u in previos.get("data", [])
                            if u.get("name") == a.nombre_sistema), None)
                if mio:
                    su_id = mio["id"]
                    print(f"      ya existía «{a.nombre_sistema}» ({su_id}, "
                          f"{mio.get('role')}): se reusa")
                    if mio.get("role") == "ADMIN":
                        print("      ⚠ OJO: este usuario es ADMIN, o sea que llega a "
                              "TODO el negocio,\n"
                              "        no solo a lo que se le asigne. El rol NO se "
                              "puede cambiar después:\n"
                              "        se elige al crear. Si te importa el radio, "
                              "creá otro con otro\n"
                              "        nombre y dejá este sin token.")
                else:
                    # EMPLOYEE, no ADMIN. Doc oficial: un admin de sistema "puede
                    # acceder a todos los activos pertenecientes al negocio", y Meta
                    # agrega que "no recomendamos administrar los activos del negocio
                    # a través de un usuario administrador del sistema".
                    #
                    # Esto decía ADMIN en una versión anterior y creó un usuario con
                    # radio de negocio entero. La nota ya decía EMPLEADO — la
                    # lección estaba escrita y el código seguía haciendo lo
                    # contrario. Y el rol NO se puede corregir después:
                    # `POST /{business-id}/system_users` es solo de creación
                    # ("Updating: You can't perform this operation on this endpoint").
                    # Nacer mal acá significa borrar y rehacer.
                    su = _sin_token("POST", f"{a.negocio}/system_users", {
                        "access_token": token, "name": a.nombre_sistema,
                        "role": "EMPLOYEE"})
                    su_id = su["id"]
                    print(f"      creado {su_id} con rol EMPLOYEE")
                    print("      ⚠ FALTA UN PASO A MANO: un EMPLEADO no llega a nada "
                          "hasta que le\n"
                          "        asignes los activos. En business.facebook.com/settings "
                          "→ Usuarios del\n"
                          "        sistema → Asignar activos, cuenta por cuenta.")
                print(f"      instalando la app…")
                # La ruta lleva SOLO el id del usuario de sistema. Con el negocio
                # adelante Graph responde `2500 · Unknown path components`.
                # El curl de la doc es literal:
                #   POST graph.facebook.com/<VERSION>/SYSTEM-USER-ID/applications
                try:
                    _sin_token("POST", f"{su_id}/applications",
                               {"access_token": token, "business_app": a.app_id})
                    print("      app instalada en el usuario de sistema")
                except ErrorMeta as e:
                    # Si ya estaba instalada, esto falla y no importa: lo que
                    # decide es si el token sale. Se sigue y se prueba.
                    print(f"      [aviso] instalar la app: {str(e)[:70]}")
                    print("              se intenta el token igual, por si ya estaba")
                r = _sin_token("POST", f"{su_id}/access_tokens", {
                    "access_token": token,
                    "business_app": a.app_id,
                    "scope": "ads_management,ads_read,business_management,"
                             "pages_show_list,pages_manage_ads,pages_read_engagement",
                    "appsecret_proof": _prueba_proof(token, a.app_secret)})
                token_su = r["access_token"]

                # Un usuario de sistema nace SIN activos. El token sale bien y
                # despues no puede tocar nada: hay que asignarle las cuentas y
                # las paginas una por una. Sin esto el permanente es inutil
                # (aprendido en una operación real).
                cuentas_neg = _sin_token(
                    "GET", f"{a.negocio}/owned_ad_accounts",
                    {"access_token": token, "fields": "id,name", "limit": 100}
                ).get("data", [])
                pags_neg = _sin_token(
                    "GET", f"{a.negocio}/owned_pages",
                    {"access_token": token, "fields": "id,name", "limit": 100}
                ).get("data", [])
                print(f"      asignándole {len(cuentas_neg)} cuenta(s) y "
                      f"{len(pags_neg)} página(s) del negocio…")

                asignadas = falladas = 0
                for c in cuentas_neg:
                    try:
                        _sin_token("POST", f"{c['id']}/assigned_users", {
                            "access_token": token, "user": su_id,
                            "tasks": json.dumps(["MANAGE", "ADVERTISE", "ANALYZE"])})
                        asignadas += 1
                    except ErrorMeta as e:
                        falladas += 1
                        print(f"         [no] {c.get('name', c['id'])}: {str(e)[:60]}")
                for p in pags_neg:
                    try:
                        _sin_token("POST", f"{p['id']}/assigned_users", {
                            "access_token": token, "user": su_id,
                            "business": a.negocio,
                            "tasks": json.dumps(["ADVERTISE", "ANALYZE",
                                                 "CREATE_CONTENT"])})
                        asignadas += 1
                    except ErrorMeta as e:
                        falladas += 1
                        print(f"         [no] {p.get('name', p['id'])}: {str(e)[:60]}")
                print(f"      [ok] {asignadas} activo(s) asignado(s)"
                      + (f" · {falladas} sin asignar" if falladas else ""))

                # Comprobar el token nuevo ANTES de reemplazar el que funciona.
                prueba = _sin_token("GET", "me/adaccounts",
                                    {"access_token": token_su, "limit": 3,
                                     "fields": "account_id"})
                if not prueba.get("data"):
                    print("      [aviso] el token permanente NO ve ninguna cuenta.")
                    print("              Se conserva el de 60 días, que sí funciona.")
                else:
                    token = token_su
                    permanente = True
                    print(f"      [ok] token de usuario de sistema — NO VENCE · "
                          f"ve {len(prueba['data'])} cuenta(s)")
            except ErrorMeta as e:
                print(f"      [skip] no se pudo ({e}).")
                print("      Seguimos con el token de 60 días, que sirve igual.")
    else:
        print("  4/5 · [skip] sin --negocio: queda el token de 60 días.")

    # ── 5 · guardar y COMPROBAR que sirve ──────────────────────────────────
    print("  5/5 · guardando en el Llavero y probándolo…")
    _al_llavero("meta-token", token)
    _al_llavero("meta-app-secret", a.app_secret)
    guardado = _del_llavero("meta-token", obligatorio=False)
    if guardado != token:
        sys.exit("      [error] El Llavero no devolvió lo mismo que se guardó.")
    try:
        prueba = _sin_token("GET", "me/adaccounts",
                            {"access_token": guardado, "limit": 1, "fields": "account_id"})
    except ErrorMeta as e:
        sys.exit(f"      [error] El token guardado no responde: {e}")
    if not prueba.get("data") and cuentas:
        sys.exit("      [error] El token guardado no ve ninguna cuenta. No lo uses.")
    print("      [ok] guardado y respondiendo desde el Llavero\n")

    print(f"  LISTO. Token {'PERMANENTE' if permanente else 'de 60 días'} en el Llavero.")
    print("  Ya no hace falta exportar META_TOKEN: los comandos lo leen solos.\n")
    print("  Tus cuentas:")
    for c in cuentas[:12]:
        neg = (c.get("business") or {}).get("name", "—")
        print(f"    act_{c['account_id']:<18} {c.get('currency','?'):<4} {c.get('name','(sin nombre)')[:32]:<34} {neg}")
    if len(cuentas) > 12:
        print(f"    … y {len(cuentas)-12} más (meta_ads.py cuentas)")
    if not permanente:
        print(f"\n  El token vence en 60 días. Para uno que no venza, repetí con:")
        print(f"    --negocio <ID del negocio>   (y el permiso business_management)")
    print()


def cmd_ascenso(a):
    """Cuánto falta para Full Access, medido del libro contable.

    Requisitos de Meta para pasar de Limited Access a Full Access (doc oficial):
      · >= 500 llamadas a la Marketing API en los ULTIMOS 15 DIAS
      · < 15% de error en las ULTIMAS 500 llamadas
    El ascenso se pide a mano con "+Upgrade" en el panel de la app.

    OJO: 500 en 15 dias son ~34 por dia. Ir despacio NO retrasa el ascenso —
    apurarse SI lo rompe, porque cada error cuenta contra el 15%.
    """
    if not os.path.exists(LIBRO):
        print("\n  El libro está vacío: todavía no se hizo ninguna llamada.")
        print("  Se llena solo con cada comando. Empezá por: meta_ads.py cuentas\n")
        return

    registros = []
    with open(LIBRO) as f:
        for linea in f:
            try:
                r = json.loads(linea)
            except json.JSONDecodeError:
                continue
            registros.append(r)

    ahora = time.time()
    def cuando(r):
        t = r.get("t")
        if isinstance(t, (int, float)):
            return float(t)
        try:
            return time.mktime(time.strptime(str(t)[:19], "%Y-%m-%dT%H:%M:%S"))
        except Exception:
            return None

    quince = [r for r in registros
              if (c := cuando(r)) is not None and ahora - c <= 15 * 86400]
    n15 = len(quince)

    # El error se mide sobre las ULTIMAS 500, no sobre los 15 días.
    ultimas = registros[-500:]
    # ok=None son las del conector MCP: no sabemos si fallaron, así que NO se
    # cuentan como error (sería inventar) pero SÍ se declaran aparte.
    con_veredicto = [r for r in ultimas if r.get("ok") is not None]
    fallidas = [r for r in con_veredicto if not r.get("ok")]
    sin_veredicto = len(ultimas) - len(con_veredicto)
    tasa = (len(fallidas) / len(con_veredicto) * 100) if con_veredicto else 0.0

    barra = lambda p: "█" * int(min(p, 100) / 5) + "·" * (20 - int(min(p, 100) / 5))
    pct = n15 / 500 * 100

    print(f"\n  CAMINO A FULL ACCESS  (Limited → Full)\n")
    print(f"  Llamadas, últimos 15 días   {barra(pct)}  {n15}/500")
    estado_n = "[ok] alcanzado" if n15 >= 500 else f"faltan {500 - n15}"
    print(f"                              {estado_n}")
    print(f"\n  Error, últimas 500          {tasa:.1f}%   (tope 15%)")
    print(f"                              {'[ok]' if tasa < 15 else '[error] PASADO'}"
          f"  {len(fallidas)} fallida(s) de {len(con_veredicto)} con veredicto")
    if sin_veredicto:
        print(f"                              {sin_veredicto} sin veredicto "
              f"(del conector MCP: no informa si falló)")

    if n15 < 500:
        dias = (500 - n15) / 34
        print(f"\n  A 34 llamadas por día —que es un ritmo TRANQUILO— faltan "
              f"~{dias:.0f} día(s).")
        print("  No hace falta apurarse: apurarse rompe el 15% de error y ahí sí")
        print("  se retrasa todo. Meta pide 500 en 15 días, no 500 en una tarde.")
    else:
        print("\n  Ya se cumple el volumen. Si el error está por debajo de 15%,")
        print("  pedí el ascenso a mano: panel de la app → Marketing API →")
        print("  Access Tier → '+Upgrade'.")

    if fallidas:
        cods = Counter(r.get("code") for r in fallidas)
        detalle = ", ".join("{}x{}".format(c if c is not None else "?", n)
                            for c, n in cods.most_common(5))
        print("\n  Códigos de error que más pesan: " + detalle)
        print("  Cada error cuenta contra el 15%: conviene una llamada pensada")
        print("  antes que tres tanteos.")
    print()


def cmd_salud(a):
    """Chequeo de salud. Va SIEMPRE antes de cualquier operación."""
    problemas = []
    inactivas = []

    try:
        _mirar_enfriamiento()
        print("enfriamiento    · sin freno activo")
    except Enfriando as e:
        print(f"enfriamiento    · ✗ {e}")
        problemas.append("hay un enfriamiento activo: no operar")

    # El token sale del entorno O del Llavero — igual que _token(). Mirar solo
    # el entorno hacía que `salud` dijera "ausente" con el token ya guardado,
    # y bloqueara operaciones que sí se podían hacer.
    if not (os.environ.get("META_TOKEN") or _del_llavero("meta-token", obligatorio=False)):
        problemas.append("no hay token: corré `meta_ads.py conectar`")
        print("token           · ✗ ausente (ni entorno ni Llavero)")
    else:
        try:
            cuentas = _pedir("GET", "me/adaccounts",
                             {"fields": "id,name,account_status", "limit": 50})
            data = cuentas.get("data", [])
            print(f"token           · válido, {len(data)} cuenta(s) accesible(s)")
            for c in data:
                marca = "activa" if c.get("account_status") == 1 else \
                    f"⚠ estado {c.get('account_status')}"
                print(f"                  {c['id']}  {c.get('name','-')[:34]:<34} {marca}")
                # Solo bloquea si la cuenta INACTIVA es aquella sobre la que se
                # va a operar. Un token puede ver muchas cuentas (de terceros
                # incluidas), con el cobro al día o no; que una ajena esté
                # suspendida no es motivo para frenar la operación en la propia.
                if c.get("account_status") != 1:
                    inactivas.append(c["id"])
        except ErrorMeta as e:
            print(f"token           · ✗ {e}")
            problemas.append("el token no responde")

    # Tasa de error de las últimas 500 llamadas: es la métrica que mira Meta
    # para dar Full Access (≥500 llamadas en 15 días con <15% de error).
    try:
        with open(LIBRO) as f:
            lineas = [json.loads(x) for x in f.read().splitlines() if x.strip()]
    except (OSError, json.JSONDecodeError):
        lineas = []
    if lineas:
        ult = lineas[-500:]
        # `ok` puede ser None: son las llamadas del conector MCP, que no informa
        # si fallaron. Contarlas como error era un bug — inflaba la tasa con
        # llamadas que probablemente salieron bien.
        con_veredicto = [x for x in ult if x.get("ok") is not None]
        errores = sum(1 for x in con_veredicto if not x["ok"])
        tasa = 100 * errores / len(con_veredicto) if con_veredicto else 0.0
        corte = time.time() - 15 * 86400
        recientes = sum(1 for x in ult if (_epoch(x.get("t")) or 0) > corte)
        sin_ver = len(ult) - len(con_veredicto)
        extra = f" (+{sin_ver} sin veredicto, del MCP)" if sin_ver else ""
        print(f"libro contable  · {len(lineas)} llamadas anotadas · "
              f"{tasa:.1f}% de error en {len(con_veredicto)} con veredicto{extra}")
        print(f"camino a Full   · {recientes}/500 llamadas en 15 días · "
              f"error {tasa:.1f}% (techo 15%)")
        # Con pocas llamadas la tasa no significa nada: 1 error de 3 da 33% y
        # bloquearía toda la operación. Meta la mide sobre las últimas 500.
        MUESTRA_MINIMA = 30
        if tasa >= 15 and len(con_veredicto) >= MUESTRA_MINIMA:
            problemas.append(f"tasa de error {tasa:.1f}% ≥ 15%: bloquea Full Access")
        elif tasa >= 15:
            print(f"                  (no bloquea: {len(con_veredicto)} llamadas es "
                  f"muestra chica, hacen falta {MUESTRA_MINIMA})")
    else:
        print("libro contable  · vacío todavía")

    # Las cuentas inactivas se informan siempre; solo bloquean si la cuenta
    # destino es una de ellas.
    if inactivas:
        destino = os.environ.get("META_AD_ACCOUNT", "")
        destino = destino if destino.startswith("act_") else (f"act_{destino}" if destino else "")
        print(f"cuentas         · {len(inactivas)} inactiva(s) de {len(data)}: "
              f"{', '.join(x.replace('act_','') for x in inactivas[:6])}"
              f"{'…' if len(inactivas) > 6 else ''}")
        if destino and destino in inactivas:
            problemas.append(f"la cuenta destino {destino} NO está activa")
        elif destino:
            print(f"                  la destino ({destino}) está activa · el resto "
                  f"son de terceros, no frenan nada")
        else:
            print("                  ninguna es la destino (META_AD_ACCOUNT sin definir)")

    print()
    if problemas:
        print("NO OPERAR:")
        for p in problemas:
            print(f"  ✗ {p}")
        sys.exit(1)
    print("todo en orden.")


def _epoch(iso):
    try:
        return time.mktime(time.strptime((iso or "")[:19], "%Y-%m-%dT%H:%M:%S"))
    except (ValueError, TypeError):
        return 0


def cmd_diagnostico(a):
    """Chequea los 7 pasos del montaje y dice cuál quedó mal.

    Prueba la CAPACIDAD real, no la lista de permisos: que un scope figure en el
    token no garantiza que el activo esté asignado. Lo que importa es si la
    llamada que vamos a hacer de verdad funciona.
    """
    pasos = []          # (paso, título, ok, detalle)

    def prueba(paso, titulo, fn):
        try:
            pasos.append((paso, titulo, True, fn()))
        except ErrorMeta as e:
            pasos.append((paso, titulo, False, str(e)))

    # ── token ────────────────────────────────────────────────────────────
    if not os.environ.get("META_TOKEN"):
        print("Falta META_TOKEN en el entorno.")
        print("  set -a; source ~/herramientas/.env; set +a")
        sys.exit(1)

    def _token_vivo():
        yo = _pedir("GET", "me", {"fields": "id,name"})
        return f"{yo.get('name') or 'usuario de sistema'} · id {yo['id']}"
    prueba(7, "El token responde", _token_vivo)

    def _scopes():
        t = _token()
        d = _pedir("GET", "debug_token",
                   {"input_token": t, "access_token": t}).get("data", {})
        tiene = set(d.get("scopes") or [])
        vence = d.get("expires_at")
        falta = {"ads_management", "ads_read", "business_management",
                 "read_insights"} - tiene
        extra = " · ".join(sorted(tiene & {"pages_show_list", "pages_manage_ads"}))
        estado = "no vence ✓" if not vence else f"⚠ VENCE el {time.strftime('%Y-%m-%d', time.localtime(vence))}"
        if falta:
            raise ErrorMeta(f"faltan permisos: {', '.join(sorted(falta))} — regenerar el token")
        if vence:
            raise ErrorMeta(f"{estado} — es un token de usuario, no de usuario de sistema")
        return f"permisos completos · {estado}" + (f" · páginas: {extra}" if extra else
                                                   " · ⚠ sin permisos de página: los creativos de video van a fallar")
    prueba(7, "Permisos del token", _scopes)

    # ── activos ──────────────────────────────────────────────────────────
    def _cuentas():
        d = _pedir("GET", "me/adaccounts",
                   {"fields": "id,name,account_status,currency", "limit": 50}).get("data", [])
        if not d:
            raise ErrorMeta("el token no ve ninguna cuenta publicitaria")
        return " · ".join(f"{c['id']} ({c.get('currency','?')})" for c in d[:4])
    prueba(5, "El usuario de sistema ve cuentas publicitarias", _cuentas)

    cuenta = os.environ.get("META_AD_ACCOUNT") or (a.cuenta or "")
    if cuenta and cuenta != "act_":
        def _la_cuenta():
            c = _pedir("GET", _cuenta(cuenta),
                       {"fields": "name,account_status,currency,timezone_name"})
            if c.get("account_status") != 1:
                raise ErrorMeta(f"la cuenta no está activa (estado {c.get('account_status')})")
            return (f"«{c.get('name')}» · {c.get('currency')} · "
                    f"huso {c.get('timezone_name')}")
        prueba(5, "La cuenta de META_AD_ACCOUNT responde", _la_cuenta)

        def _puede_leer():
            n = len(_pedir("GET", f"{_cuenta(cuenta)}/campaigns",
                           {"fields": "id", "limit": 5}).get("data", []))
            return f"lectura de campañas OK ({n} visible(s))"
        prueba(6, "Permiso real de lectura sobre la cuenta", _puede_leer)

        def _pixeles():
            d = _pedir("GET", f"{_cuenta(cuenta)}/adspixels",
                       {"fields": "id,name", "limit": 10}).get("data", [])
            if not d:
                raise ErrorMeta("sin píxel visible — hace falta para conjuntos de conversión")
            return " · ".join(f"{p['id']} {p.get('name','')}" for p in d[:3])
        prueba(5, "Píxeles visibles", _pixeles)

    def _paginas():
        d = _pedir("GET", "me/accounts", {"fields": "id,name", "limit": 25}).get("data", [])
        if not d:
            raise ErrorMeta("el usuario de sistema no tiene ninguna página asignada")
        return " · ".join(f"{p['id']} {p.get('name','')}" for p in d[:3])
    prueba(5, "Páginas asignadas", _paginas)

    # ── informe ──────────────────────────────────────────────────────────
    print()
    for paso, titulo, ok, detalle in pasos:
        marca = "✓" if ok else "✗"
        print(f"  {marca} paso {paso} · {titulo}")
        print(f"      {detalle}")
    fallados = [p for p in pasos if not p[2]]
    print()
    if not fallados:
        print("Los 7 pasos del montaje están bien. Se puede operar.")
        return
    print(f"{len(fallados)} chequeo(s) fallaron. Volvé a estos pasos del instructivo:")
    for paso, titulo, _, detalle in fallados:
        print(f"  → PASO {paso}: {titulo}")
    print("\n  190/465 = la app no está conectada al negocio (paso 3)")
    print("  190/464 = checkpoint de tu Facebook personal (confirmá la cuenta)")
    print("  botón de token gris = falta el rol en la app (paso 6)")
    sys.exit(1)


def cmd_limites(a):
    _pedir("GET", f"{_cuenta(a.cuenta)}", {"fields": "id"})
    if not ULTIMOS_LIMITES:
        print("Meta no devolvió headers de uso en esta llamada.")
        return
    print(json.dumps(ULTIMOS_LIMITES, indent=2, ensure_ascii=False))


# ─────────────────────────────────────────────────────────────────────────────
# Subida de creativos — el hueco que ni el MCP ni el CLI oficial tapan
# ─────────────────────────────────────────────────────────────────────────────

def subir_video(ruta, cuenta, nombre=None, esperar=True):
    """Subida resumible en tres fases: start → transfer(N) → finish.

    Devuelve el video_id ya listo para usarse en un creativo. Meta transcodifica
    después de recibir el archivo: sin esperar a `ready`, el creativo falla.
    """
    ruta = os.path.expanduser(ruta)
    if not os.path.isfile(ruta):
        sys.exit(f"No existe el archivo: {ruta}")
    tam = os.path.getsize(ruta)
    if tam > 4 * 1024**3:
        sys.exit(f"El archivo pesa {tam/1024**3:.1f} GB; el techo de Meta es 4 GB.")
    cuenta = _cuenta(cuenta)

    inicio = _pedir("POST", f"{cuenta}/advideos",
                    cuerpo={"upload_phase": "start", "file_size": tam})
    sesion = inicio["upload_session_id"]
    video_id = inicio["video_id"]
    desde, hasta = int(inicio["start_offset"]), int(inicio["end_offset"])
    print(f"  sesión {sesion} · video {video_id} · {tam/1024**2:.1f} MB")

    with open(ruta, "rb") as f:
        while desde < tam:
            f.seek(desde)
            trozo = f.read(min(hasta - desde or TROZO, TROZO))
            if not trozo:
                break
            r = _pedir("POST", f"{cuenta}/advideos",
                       cuerpo={"upload_phase": "transfer",
                               "upload_session_id": sesion,
                               "start_offset": desde},
                       binario=("video_file_chunk", os.path.basename(ruta), trozo))
            if SIMULACRO[0]:
                # El simulacro no recibe offsets reales; un trozo simbólico y listo.
                desde = hasta = tam
                break
            desde, hasta = int(r["start_offset"]), int(r["end_offset"])
            print(f"\r  subido {min(desde, tam)/1024**2:.1f}/{tam/1024**2:.1f} MB",
                  end="", flush=True)
    print()

    cuerpo = {"upload_phase": "finish", "upload_session_id": sesion}
    if nombre:
        cuerpo["title"] = nombre
    _pedir("POST", f"{cuenta}/advideos", cuerpo=cuerpo)

    if esperar:
        esperar_video(video_id)
    return video_id


def esperar_video(video_id, techo=900):
    """Sondea hasta que Meta termina de transcodificar."""
    if SIMULACRO[0]:
        print(f"  [SIMULACRO] esperaría a que el video {video_id} quede listo")
        return True
    arranque = time.time()
    while time.time() - arranque < techo:
        st = _pedir("GET", str(video_id), {"fields": "status"}).get("status", {})
        estado = st.get("video_status", "?")
        if estado == "ready":
            print(f"  video {video_id}: listo")
            return True
        if estado == "error":
            raise ErrorMeta(f"Meta rechazó el video {video_id}: {st}")
        print(f"\r  procesando… ({estado}, {int(time.time()-arranque)}s)", end="", flush=True)
        time.sleep(10)
    raise ErrorMeta(f"El video {video_id} no quedó listo en {techo}s.")


def cmd_subir_video(a):
    vid = subir_video(a.archivo, a.cuenta, a.nombre, esperar=not a.sin_esperar)
    print(vid)


def cmd_miniaturas(a):
    r = _pedir("GET", f"{a.video_id}/thumbnails", {"fields": "id,uri,is_preferred"})
    for t in r.get("data", []):
        marca = " ← preferida" if t.get("is_preferred") else ""
        print(f"{t['id']:<22} {t['uri']}{marca}")


def subir_imagen(ruta, cuenta):
    ruta = os.path.expanduser(ruta)
    if not os.path.isfile(ruta):
        sys.exit(f"No existe el archivo: {ruta}")
    with open(ruta, "rb") as f:
        contenido = f.read()
    r = _pedir("POST", f"{_cuenta(cuenta)}/adimages",
               binario=("filename", os.path.basename(ruta), contenido))
    imagenes = r.get("images", {})
    if not imagenes:
        raise ErrorMeta(f"Respuesta inesperada al subir la imagen: {r}")
    return list(imagenes.values())[0]["hash"]


def cmd_subir_imagen(a):
    print(subir_imagen(a.archivo, a.cuenta))


# ─────────────────────────────────────────────────────────────────────────────
# Creación — siempre pausada
# ─────────────────────────────────────────────────────────────────────────────

CTAS = ["SHOP_NOW", "LEARN_MORE", "SIGN_UP", "SUBSCRIBE", "BOOK_TRAVEL",
        "DOWNLOAD", "GET_OFFER", "CONTACT_US", "APPLY_NOW", "ORDER_NOW",
        "WHATSAPP_MESSAGE", "SEND_MESSAGE", "GET_QUOTE", "SEE_MENU", "NO_BUTTON"]

# Las tandas de creativos de la casa son .jpg (4x5 y 9x16); las de video, .mp4.
# El camino se elige por la extensión del archivo, no por una bandera: el que
# carga una carpeta no debería tener que declarar de qué tipo es cada pieza.
VIDEOS = (".mp4", ".mov")
IMAGENES = (".jpg", ".jpeg", ".png")


def _es_imagen(ruta):
    return os.path.splitext(ruta)[1].lower() in IMAGENES


def cmd_crear_anuncio(a):
    cuenta = _cuenta(a.cuenta)
    pagina = a.pagina or os.environ.get("META_PAGE_ID")
    if not pagina:
        sys.exit("Falta la página: pasá --pagina o exportá META_PAGE_ID.")

    # Imagen estática: `link_data`, no `video_data`. Y ojo con los nombres, que
    # NO son los mismos que en video: acá el titular es `name` y la bajada es
    # `description`; en video_data son `title` y `link_description`. Confundirlos
    # no da error de campo desconocido, da un anuncio sin titular.
    # Doc: developers.facebook.com/docs/marketing-api/reference/ad-creative-link-data/
    if a.archivo and _es_imagen(a.archivo):
        return _crear_anuncio_imagen(a, cuenta, pagina)

    video_id = a.video
    if a.archivo:
        print("· subiendo el video")
        video_id = subir_video(a.archivo, cuenta, a.nombre)
    if not video_id:
        sys.exit("Pasá --video <id> o --archivo <mp4/jpg>.")

    video_data = {
        "video_id": str(video_id),
        "message": a.texto,
        "call_to_action": {"type": a.cta, "value": {"link": a.link}},
    }
    if a.titular:
        video_data["title"] = a.titular
    if a.descripcion:
        video_data["link_description"] = a.descripcion

    # Meta exige miniatura. Si no le damos una, tomamos la que él eligió.
    if a.miniatura:
        print("· subiendo la miniatura")
        video_data["image_hash"] = subir_imagen(a.miniatura, cuenta)
    elif a.miniatura_url:
        video_data["image_url"] = a.miniatura_url
    elif SIMULACRO[0]:
        video_data["image_url"] = "<URL>"
        print("· [SIMULACRO] usaría la miniatura preferida que genere Meta")
    else:
        thumbs = _pedir("GET", f"{video_id}/thumbnails",
                        {"fields": "uri,is_preferred"}).get("data", [])
        if not thumbs:
            sys.exit("El video no tiene miniaturas todavía; pasá --miniatura.")
        elegida = next((t for t in thumbs if t.get("is_preferred")), thumbs[0])
        video_data["image_url"] = elegida["uri"]
        print("· miniatura: la preferida que generó Meta")

    _publicar_creativo(cuenta, pagina, "video_data", video_data, a,
                       f"anuncio {video_id}")


def _crear_anuncio_imagen(a, cuenta, pagina):
    """Anuncio de imagen estática. Mismo destino que el de video, otra caja."""
    print("· subiendo la imagen")
    image_hash = subir_imagen(a.archivo, cuenta)

    link_data = {
        "image_hash": str(image_hash),
        "link": a.link,
        "message": a.texto,
        "call_to_action": {"type": a.cta, "value": {"link": a.link}},
    }
    if a.titular:
        link_data["name"] = a.titular            # el titular; NO es `title`
    if a.descripcion:
        link_data["description"] = a.descripcion  # NO es `link_description`

    _publicar_creativo(cuenta, pagina, "link_data", link_data, a,
                       f"anuncio {image_hash[:12]}")


def _publicar_creativo(cuenta, pagina, clave, datos, a, nombre_por_defecto):
    """Cola común de las dos ramas: creativo → anuncio PAUSADO.

    Una sola cola a propósito. Cuando el creativo y el anuncio estaban escritos
    dentro de cada rama, un arreglo entraba en una y no en la otra — que es el
    mismo bug que el freno tuvo tres veces, una por implementación.
    """
    story = {"page_id": str(pagina), clave: datos}
    if a.instagram:
        story["instagram_user_id"] = str(a.instagram)

    creativo = {
        "name": (a.nombre or "creativo") + " · creativo",
        "object_story_spec": json.dumps(story),
        # UTM de Impultienda en todo anuncio (dueño, 2026-10-18). url_tags se fija
        # al crear el creativo y no se edita después.
        "url_tags": UTM_IMPULTIENDA,
        # Franco 2026-12-02: multianunciante PROHIBIDO; 2026-12-05: solo inline_comment, enhance_cta OPT_OUT; 2026-12-10: enhance_cta OPT_IN (app publica, de cero)
        "contextual_multi_ads": json.dumps({"enroll_status": "OPT_OUT"}),
        "creative_sourcing_spec": json.dumps({"destination_screenshot_spec": {"enroll_status": "OPT_OUT"}}),
        "format_transformation_spec": json.dumps([{"data_source": ["none"], "format": "carousel"}, {"data_source": ["none"], "format": "sa_collection"}, {"data_source": ["none"], "format": "video_slideshow"}]),
        "degrees_of_freedom_spec": json.dumps({"creative_features_spec": {
            "enhance_cta": {"enroll_status": "OPT_IN"}, "inline_comment": {"enroll_status": "OPT_IN"},
            "site_extensions": {"enroll_status": "OPT_OUT"}, "carousel_to_video": {"enroll_status": "OPT_OUT"},
            "video_filtering": {"enroll_status": "OPT_OUT"}, "translate_voiceover": {"enroll_status": "OPT_OUT"},
            "image_animation": {"enroll_status": "OPT_OUT"}, "profile_card": {"enroll_status": "OPT_OUT"}}}),
    }

    r = _pedir("POST", f"{cuenta}/adcreatives", cuerpo=creativo)
    creative_id = r["id"]
    print(f"· creativo {creative_id}")

    anuncio = _pedir("POST", f"{cuenta}/ads", cuerpo={
        "name": a.nombre or nombre_por_defecto,
        "adset_id": a.conjunto,
        "creative": json.dumps({"creative_id": creative_id}),
        "status": "PAUSED",
    })
    print(f"· anuncio {anuncio['id']} creado en PAUSADO")
    print(anuncio["id"])


# ─────────────────────────────────────────────────────────────────────────────
# Gestión — lo que hace gastar plata pide --confirmar
# ─────────────────────────────────────────────────────────────────────────────

def _un_objetivo(a):
    elegidos = [(n, v) for n, v in
                (("anuncio", a.anuncio), ("conjunto", a.conjunto), ("campana", a.campana)) if v]
    if len(elegidos) != 1:
        sys.exit("Elegí exactamente uno: --anuncio, --conjunto o --campana.")
    return elegidos[0]


def cmd_pausar(a):
    tipo, ident = _un_objetivo(a)
    _pedir("POST", str(ident), cuerpo={"status": "PAUSED"})
    print(f"{tipo} {ident}: PAUSADO")


def cmd_prender(a):
    tipo, ident = _un_objetivo(a)
    if not a.confirmar:
        sys.exit(f"Prender el {tipo} {ident} hace gastar plata. Repetí con --confirmar.")
    _pedir("POST", str(ident), cuerpo={"status": "ACTIVE"})
    print(f"{tipo} {ident}: ACTIVO")


def cmd_presupuesto(a):
    objetivo = a.conjunto or a.campana
    if not objetivo:
        sys.exit("Pasá --conjunto <id> o --campana <id>.")
    campo = "daily_budget" if a.diario is not None else "lifetime_budget"
    monto = a.diario if a.diario is not None else a.total
    if monto is None:
        sys.exit("Pasá --diario <monto> o --total <monto>, en la moneda de la cuenta.")

    actual = _pedir("GET", str(objetivo),
                    {"fields": "name,daily_budget,lifetime_budget,effective_status"})
    previo = actual.get(campo)
    centavos = int(round(float(monto) * 100))
    print(f"«{actual.get('name', '')}» · {campo}: {previo or '-'} → {centavos} (centavos)")

    if previo and not a.confirmar:
        subida = centavos > int(previo)
        if subida:
            sys.exit("Subir el presupuesto hace gastar más. Repetí con --confirmar.")
    if not a.confirmar:
        sys.exit("Repetí con --confirmar para aplicarlo.")

    _pedir("POST", str(objetivo), cuerpo={campo: centavos})
    print("aplicado")
    print("  ojo: Meta permite 4 cambios de presupuesto por hora en un conjunto, "
          "y 10 cambios de gasto por día en la cuenta.")


# ─────────────────────────────────────────────────────────────────────────────
# Estructura: campaña y conjunto. También nacen pausados.
# ─────────────────────────────────────────────────────────────────────────────

OBJETIVOS = ["OUTCOME_SALES", "OUTCOME_LEADS", "OUTCOME_TRAFFIC",
             "OUTCOME_ENGAGEMENT", "OUTCOME_AWARENESS", "OUTCOME_APP_PROMOTION"]

# Los objetivos viejos (CONVERSIONS, LINK_CLICKS…) ya no se aceptan al crear.
PUJAS = ["LOWEST_COST_WITHOUT_CAP", "COST_CAP",
         "LOWEST_COST_WITH_BID_CAP", "LOWEST_COST_WITH_MIN_ROAS"]


def cmd_crear_campana(a):
    cuerpo = {
        "name": a.nombre,
        "objective": a.objetivo,
        "status": "PAUSED",
        "special_ad_categories": json.dumps(a.categoria_especial or []),
        "bid_strategy": a.puja,
    }
    if a.diario is not None:                      # presupuesto a nivel campaña
        cuerpo["daily_budget"] = int(round(a.diario * 100))
    # CUENTAS (Franco 2026-12-18): CP CEREBRO y CP CEREBRO 2 deshabilitadas por Meta = nunca se crea ahi.
    # Nuevas: TESTEOS GLOBAL (testeos, max 10/dia), ESCALA Winners (escalas), ESCALA GLOBAL S/O (solo S/O). Fuente: cuentas_meta.py
    if any(x in _cuenta(a.cuenta) for x in ("<ID>", "<ID>", "<ID>")):
        sys.exit("FRENADO (Franco 2026-12-18): cuenta vieja deshabilitada. Crear en TESTEOS GLOBAL act_<CUENTA_META>, "
                 "ESCALA Winners act_<CUENTA_META> o ESCALA GLOBAL S/O act_<CUENTA_META>.")
    r = _pedir("POST", f"{_cuenta(a.cuenta)}/campaigns", cuerpo=cuerpo)
    print(f"campaña {r['id']} creada en PAUSADO · {a.objetivo}")
    print(r["id"])


def cmd_crear_conjunto(a):
    seg = {"geo_locations": {"countries": [p.strip().upper()
                                           for p in a.paises.split(",")]}}
    if a.edad_min:
        seg["age_min"] = a.edad_min
    if a.edad_max:
        seg["age_max"] = a.edad_max
    if a.advantage:
        # La palanca de audiencia de Advantage+: solo geo, Meta expande.
        seg["targeting_automation"] = {"advantage_audience": 1}

    cuerpo = {
        "name": a.nombre,
        "campaign_id": a.campana,
        "optimization_goal": a.optimizacion,
        "billing_event": a.facturacion,
        "targeting": json.dumps(seg),
        "status": "PAUSED",
    }
    if a.diario is not None:
        cuerpo["daily_budget"] = int(round(a.diario * 100))
    if a.pixel:
        cuerpo["promoted_object"] = json.dumps(
            {"pixel_id": str(a.pixel), "custom_event_type": a.evento})
    if a.desde:
        cuerpo["start_time"] = a.desde

    # ── estrategia de puja ────────────────────────────────────────────────
    # Cada una pide cosas distintas y Meta rechaza la combinacion mal armada
    # con un 100 generico. Se valida ACA, antes de gastar la llamada.
    # Requisitos verificados en la doc de Meta.
    if a.puja:
        cuerpo["bid_strategy"] = a.puja
        if a.puja in ("LOWEST_COST_WITH_BID_CAP", "COST_CAP"):
            if a.tope is None:
                sys.exit(f"[error] {a.puja} exige --tope (el importe, en la moneda "
                         f"de la cuenta).\n"
                         f"        LOWEST_COST_WITH_BID_CAP = lo maximo que pagas por "
                         f"resultado en la subasta.\n"
                         f"        COST_CAP = el costo por resultado que Meta intenta "
                         f"promediar.")
            cuerpo["bid_amount"] = int(round(a.tope * 100))
        elif a.tope is not None:
            sys.exit(f"[error] --tope no se usa con {a.puja}. Sacalo, o cambia la "
                     f"estrategia a COST_CAP o LOWEST_COST_WITH_BID_CAP.")

        if a.puja == "LOWEST_COST_WITH_MIN_ROAS":
            if a.roas_min is None:
                sys.exit("[error] LOWEST_COST_WITH_MIN_ROAS exige --roas-min "
                         "(p. ej. 1.8 para un ROAS minimo de 1,8).")
            # Meta lo pide como entero escalado 10000x, entre 100 y 10000000.
            escalado = int(round(a.roas_min * 10000))
            if not 100 <= escalado <= 10_000_000:
                sys.exit(f"[error] --roas-min {a.roas_min} queda fuera del rango que "
                         f"acepta Meta (0.01 a 1000).")
            cuerpo["bid_constraints"] = json.dumps({"roas_average_floor": escalado})
            print(f"  ROAS minimo {a.roas_min} → roas_average_floor {escalado}")
        elif a.roas_min is not None:
            sys.exit(f"[error] --roas-min solo se usa con LOWEST_COST_WITH_MIN_ROAS, "
                     f"no con {a.puja}.")
    elif a.tope is not None or a.roas_min is not None:
        sys.exit("[error] pusiste --tope o --roas-min sin --puja. Elegi primero la "
                 "estrategia.")

    r = _pedir("POST", f"{_cuenta(a.cuenta)}/adsets", cuerpo=cuerpo)
    print(f"conjunto {r['id']} creado en PAUSADO")
    print(r["id"])


# ─────────────────────────────────────────────────────────────────────────────
# Métricas — sin esto, cualquier criterio automático es a ciegas
# ─────────────────────────────────────────────────────────────────────────────

CAMPOS = ("spend,impressions,reach,frequency,clicks,ctr,cpc,cpm,"
          "actions,action_values,purchase_roas,objective")


def _accion(acciones, *tipos):
    for t in tipos:
        for a in acciones or []:
            if a.get("action_type") == t:
                return float(a["value"])
    return 0.0


def cmd_metricas(a):
    nivel = a.nivel
    ruta = f"{a.objeto}/insights" if a.objeto else f"{_cuenta(a.cuenta)}/insights"
    params = {"fields": CAMPOS, "level": nivel, "limit": 200,
              "date_preset": a.periodo}
    if a.desglose:
        params["breakdowns"] = a.desglose
    filas = _pedir("GET", ruta, params).get("data", [])
    if not filas:
        print("sin datos en ese período.")
        return

    print(f"{'nombre':<38} {'gasto':>9} {'impr':>9} {'CTR':>6} {'CPM':>7} "
          f"{'compras':>8} {'CPA':>9} {'ROAS':>6}")
    print("─" * 100)
    for f in filas:
        gasto = float(f.get("spend", 0))
        compras = _accion(f.get("actions"), "purchase",
                          "offsite_conversion.fb_pixel_purchase",
                          "onsite_web_purchase")
        roas = 0.0
        for r in f.get("purchase_roas") or []:
            roas = float(r.get("value", 0)); break
        cpa = gasto / compras if compras else 0
        nombre = f.get(f"{nivel}_name") or f.get("campaign_name") or "(cuenta)"
        if a.desglose:  # 2026-12-15 reparador: mostrar el valor del desglose (ej. pais)
            nombre = "|".join(str(f.get(k, "")) for k in a.desglose.split(",")) + " " + nombre
        print(f"{nombre[:38]:<38} {gasto:>9,.0f} {float(f.get('impressions',0)):>9,.0f} "
              f"{float(f.get('ctr',0)):>5.2f}% {float(f.get('cpm',0)):>7,.0f} "
              f"{compras:>8,.0f} {cpa:>9,.0f} {roas:>6.2f}")


# ─────────────────────────────────────────────────────────────────────────────
# Tanda — una carpeta de piezas entra, N anuncios pausados salen
# ─────────────────────────────────────────────────────────────────────────────

def cmd_cargar_tanda(a):
    carpeta = os.path.expanduser(a.carpeta)
    if not os.path.isdir(carpeta):
        sys.exit(f"No existe la carpeta: {carpeta}")
    piezas = sorted(f for f in os.listdir(carpeta)
                    if f.lower().endswith(VIDEOS + IMAGENES))
    if not piezas:
        sys.exit(f"No hay {'/'.join(VIDEOS + IMAGENES)} en {carpeta}")

    cuantas = len(piezas)
    imgs = sum(1 for f in piezas if _es_imagen(f))
    detalle = f"{imgs} imagen(es), {cuantas - imgs} video(s)" if imgs and imgs != cuantas \
        else ("imagen(es)" if imgs else "video(s)")
    print(f"{cuantas} pieza(s) para el conjunto {a.conjunto} · {detalle}:")
    for v in piezas:
        print(f"  · {v}")
    if not a.confirmar:
        sys.exit("Repetí con --confirmar para cargarlos (quedan todos PAUSADOS).")

    hechos, fallados = [], []
    seguidos = 0
    cortado = None
    for i, v in enumerate(piezas, 1):
        base = os.path.splitext(v)[0]
        print(f"\n[{i}/{cuantas}] {base}")
        try:
            args = argparse.Namespace(
                cuenta=a.cuenta, conjunto=a.conjunto, video=None,
                archivo=os.path.join(carpeta, v), link=a.link, texto=a.texto,
                titular=a.titular, descripcion=a.descripcion, cta=a.cta,
                miniatura=None, miniatura_url=None, pagina=a.pagina,
                instagram=a.instagram, nombre=base, sin_mejoras=a.sin_mejoras)
            cmd_crear_anuncio(args)
            hechos.append(base)
            seguidos = 0
        except Enfriando as e:
            cortado = f"freno de Meta: {e}"
            break
        except (ErrorMeta, SystemExit) as e:
            print(f"  ✗ {e}")
            fallados.append((base, str(e)))
            seguidos += 1
            # Los errores no vienen de a uno: un campo mal escrito sobre 40
            # creativos son 40 errores en tres segundos, y la tasa se mide
            # sobre las últimas 500 llamadas. Tres seguidos = es la receta,
            # no el archivo. Se corta antes de quemar el cupo de error.
            if seguidos >= 3:
                cortado = ("3 fallos seguidos: el problema es la receta, no los "
                           "archivos. Corto para no gastar el cupo de error, que "
                           "se mide sobre las últimas 500 llamadas.")
                break

    print(f"\n── {len(hechos)} cargado(s) en pausado, {len(fallados)} con error")
    for base, e in fallados:
        print(f"  ✗ {base}: {e}")
    if cortado:
        restantes = cuantas - len(hechos) - len(fallados)
        print(f"\n⛔ TANDA CORTADA · {cortado}")
        if restantes > 0:
            print(f"   Quedaron {restantes} pieza(s) sin intentar.")
        sys.exit(1)


# ─────────────────────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(
        description="Marketing API de Meta por la puerta autorizada (v26.0).")
    p.add_argument("--cuenta", help="act_TU_CUENTA; por defecto, META_AD_ACCOUNT")
    p.add_argument("--simulacro", action="store_true",
                   help="no escribe nada: muestra qué haría. Correr SIEMPRE así primero.")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("conectar",
                       help="fabrica el token y lo guarda en el Llavero (una sola vez)")
    s.add_argument("--app-id", required=True, dest="app_id",
                   help="ID de la app (developers.facebook.com)")
    s.add_argument("--app-secret", dest="app_secret",
                   help="(no lo uses: se pide por pantalla para que no quede en el historial)")
    s.add_argument("--token-corto", dest="token_corto",
                   help="(idem: se pide por pantalla)")
    s.add_argument("--negocio", help="ID del negocio, para un token que NO venza")
    s.add_argument("--nombre-sistema", default="claude-code", dest="nombre_sistema",
                   help="nombre del usuario de sistema (por defecto: claude-code)")
    s.set_defaults(fn=cmd_conectar)

    sub.add_parser("salud").set_defaults(fn=cmd_salud)
    sub.add_parser("diagnostico").set_defaults(fn=cmd_diagnostico)
    sub.add_parser("cuentas").set_defaults(fn=cmd_cuentas)
    sub.add_parser("paginas").set_defaults(fn=cmd_paginas)
    sub.add_parser("limites").set_defaults(fn=cmd_limites)
    sub.add_parser("ascenso",
                   # El % va DOBLE: argparse formatea los help con `% params`, y
                   # "% e" es un formato float valido -> TypeError y `--help`
                   # entero reventaba.
                   help="cuanto falta para Full Access (500 llamadas/15 dias, <15%% error)"
                   ).set_defaults(fn=cmd_ascenso)

    s = sub.add_parser("campanas"); s.add_argument("--estado"); s.set_defaults(fn=cmd_campanas)
    s = sub.add_parser("conjuntos"); s.add_argument("--campana"); s.set_defaults(fn=cmd_conjuntos)
    s = sub.add_parser("anuncios"); s.add_argument("--conjunto"); s.set_defaults(fn=cmd_anuncios)

    s = sub.add_parser("subir-video")
    s.add_argument("archivo")
    s.add_argument("--nombre")
    s.add_argument("--sin-esperar", action="store_true",
                   help="no sondear hasta que Meta termine de transcodificar")
    s.set_defaults(fn=cmd_subir_video)

    s = sub.add_parser("miniaturas"); s.add_argument("video_id"); s.set_defaults(fn=cmd_miniaturas)
    s = sub.add_parser("subir-imagen"); s.add_argument("archivo"); s.set_defaults(fn=cmd_subir_imagen)

    s = sub.add_parser("crear-anuncio")
    s.add_argument("--conjunto", required=True, help="adset_id donde cuelga el anuncio")
    s.add_argument("--video", help="video_id ya subido")
    s.add_argument("--archivo",
                   help="pieza local: mp4/mov o jpg/png. Se sube y se usa; "
                        "el camino se elige por la extensión")
    s.add_argument("--link", required=True)
    s.add_argument("--texto", required=True, help="el cuerpo del anuncio")
    s.add_argument("--titular")
    s.add_argument("--descripcion")
    s.add_argument("--cta", default="SHOP_NOW", choices=CTAS)
    s.add_argument("--miniatura", help="jpg local para el poster")
    s.add_argument("--miniatura-url")
    s.add_argument("--pagina")
    s.add_argument("--instagram", help="instagram_user_id de la cuenta profesional")
    s.add_argument("--nombre")
    s.add_argument("--sin-mejoras", action="store_true",
                   help="desactiva las mejoras automáticas de Meta en el creativo")
    s.set_defaults(fn=cmd_crear_anuncio)

    for nombre, fn in (("pausar", cmd_pausar), ("prender", cmd_prender)):
        s = sub.add_parser(nombre)
        s.add_argument("--anuncio"); s.add_argument("--conjunto"); s.add_argument("--campana")
        s.add_argument("--confirmar", action="store_true")
        s.set_defaults(fn=fn)

    s = sub.add_parser("presupuesto")
    s.add_argument("--conjunto"); s.add_argument("--campana")
    s.add_argument("--diario", type=float); s.add_argument("--total", type=float)
    s.add_argument("--confirmar", action="store_true")
    s.set_defaults(fn=cmd_presupuesto)

    s = sub.add_parser("crear-campana")
    s.add_argument("--nombre", required=True)
    s.add_argument("--objetivo", default="OUTCOME_SALES", choices=OBJETIVOS)
    s.add_argument("--puja", default="LOWEST_COST_WITHOUT_CAP", choices=PUJAS)
    s.add_argument("--diario", type=float, help="presupuesto de campaña (CBO)")
    s.add_argument("--categoria-especial", nargs="*",
                   choices=["HOUSING", "EMPLOYMENT", "CREDIT",
                            "ISSUES_ELECTIONS_POLITICS", "ONLINE_GAMBLING_AND_GAMING"],
                   help="vacío si el anuncio no cae en categoría especial")
    s.set_defaults(fn=cmd_crear_campana)

    s = sub.add_parser("crear-conjunto")
    s.add_argument("--nombre", required=True)
    s.add_argument("--campana", required=True)
    s.add_argument("--paises", default="AR", help="códigos ISO separados por coma")
    s.add_argument("--diario", type=float)
    s.add_argument("--optimizacion", default="OFFSITE_CONVERSIONS")
    s.add_argument("--facturacion", default="IMPRESSIONS")
    s.add_argument("--pixel"); s.add_argument("--evento", default="PURCHASE")
    s.add_argument("--edad-min", type=int); s.add_argument("--edad-max", type=int)
    s.add_argument("--desde", help="ISO 8601, p. ej. 2030-01-15T09:00:00-0300")
    s.add_argument("--advantage", action="store_true",
                   help="palanca de audiencia de Advantage+")
    s.add_argument("--puja", choices=["LOWEST_COST_WITHOUT_CAP",
                                      "LOWEST_COST_WITH_BID_CAP",
                                      "COST_CAP",
                                      "LOWEST_COST_WITH_MIN_ROAS"],
                   help="estrategia de puja. Sin esto, Meta usa costo mas bajo")
    s.add_argument("--tope", type=float,
                   help="importe para COST_CAP (costo por resultado objetivo) o "
                        "LOWEST_COST_WITH_BID_CAP (puja maxima), en la moneda de la cuenta")
    s.add_argument("--roas-min", type=float, dest="roas_min",
                   help="ROAS minimo para LOWEST_COST_WITH_MIN_ROAS, p. ej. 1.8")
    s.set_defaults(fn=cmd_crear_conjunto)

    s = sub.add_parser("metricas")
    s.add_argument("--objeto", help="id de campaña, conjunto o anuncio")
    s.add_argument("--nivel", default="campaign",
                   choices=["account", "campaign", "adset", "ad"])
    s.add_argument("--periodo", default="last_7d",
                   help="today, yesterday, last_7d, last_14d, last_30d, this_month…")
    s.add_argument("--desglose", help="p. ej. publisher_platform, age, gender")
    s.set_defaults(fn=cmd_metricas)

    s = sub.add_parser("cargar-tanda")
    s.add_argument("carpeta")
    s.add_argument("--conjunto", required=True)
    s.add_argument("--link", required=True)
    s.add_argument("--texto", required=True)
    s.add_argument("--titular"); s.add_argument("--descripcion")
    s.add_argument("--cta", default="SHOP_NOW", choices=CTAS)
    s.add_argument("--pagina"); s.add_argument("--instagram")
    s.add_argument("--sin-mejoras", action="store_true")
    s.add_argument("--confirmar", action="store_true")
    s.set_defaults(fn=cmd_cargar_tanda)

    a = p.parse_args()
    SIMULACRO[0] = a.simulacro
    if a.simulacro:
        print("── SIMULACRO: no se escribe nada en Meta ──")
    try:
        _tomar_cerrojo()
    except ErrorMeta as e:
        sys.exit(f"CERROJO: {e}")
    try:
        a.fn(a)
    except Enfriando as e:
        sys.exit(f"FRENO: {e}")
    except ErrorMeta as e:
        sys.exit(f"Meta dijo: {e}")
    except KeyboardInterrupt:
        sys.exit("\ncortado")


if __name__ == "__main__":
    main()
