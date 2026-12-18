#!/usr/bin/env python3
"""globo.py — EL GLOBO: todas tus tiendas de Impultienda en vivo sobre un mundo 3D, con lo
invertido en Meta y la ganancia real del rango de fechas que elijas.

QUÉ MUESTRA (todo sigue las fechas de arriba: Hoy, Ayer, 7 días, 30 días, Este mes o las que elijas)
  - En vivo: quién está ahora en tus landings y en tus checkouts, punto por punto y por país.
  - Compras y upsells, facturación, invertido en Meta, ganancia y ROAS, por país y por tienda.
  - Horarios: la hora de cada país donde tenés tienda, comparada con la tuya.

DE DÓNDE SALE CADA NÚMERO (solo LEE: no cambia nada en Impultienda ni en Meta)
  - En vivo: tabla `live_sessions` de Impultienda, la misma del panel. Alguien está "en vivo" si
    su página dio señales en los últimos 120 s (el mismo corte que usa el panel). La landing y el
    checkout son sesiones separadas. La tabla guarda ~15 min: por eso se lee cada 5 s (20 s si
    nadie mira el globo) y el reparto de las visitas por país se acumula en datos/vivo/<día>.json.
  - Visitas y checkouts por tienda: la función `visit_counts_by_page` del panel (los de Analytics).
  - Compras: tabla `orders` (aprobadas). Un upsell post-compra suma plata pero no compradores.
    Ciudad y coordenadas del comprador: `order_geo_counts`.
  - Inversión: la API de Meta, lo gastado por país y por día en cada cuenta publicitaria.
  - Ganancia = facturación - comisiones (Impultienda + pasarela, en config.json) - inversión.
    Un reembolso no devuelve la comisión; un contracargo además cobra su multa.
  - Todo se muestra en dólares: pesos argentinos al dólar blue (u oficial) promedio del día; el
    resto de las monedas, al cambio del día (frankfurter.dev, del Banco Central Europeo).

"LO QUE NO VI, NO VI"
  Lo que se lee al arrancar o después de un corte va al historial, sin animación ni caja
  registradora. Solo se anima lo que aparece entre dos lecturas seguidas.

SEGURIDAD
  - El servidor escucha solo en 127.0.0.1 (tu compu). Con --red lo ven también los aparatos de tu
    WiFi, siempre solo para mirar: no hay nada que se pueda cambiar desde la página.
  - La sesión de Impultienda se lee del Chrome del globo (perfil aparte, ver chrome.py).
  - El token de Meta (solo lectura) vive en el Llavero de macOS (servicio `globo-meta-token`), en
    la variable GLOBO_META_TOKEN o en ~/.globo/meta-token (permisos 600). Nunca se imprime.

USO
  python3 globo.py probar                          # prueba las conexiones y dice qué falta
  python3 globo.py chrome                          # abre el Chrome del globo (entrás a Impultienda 1 vez)
  python3 globo.py servir [--puerto 8765] [--red]  # http://127.0.0.1:8765
  python3 globo.py foto [--desde AAAA-MM-DD] [--hasta AAAA-MM-DD]   # los números del globo en JSON
"""
import argparse
import collections
import concurrent.futures
import datetime as dt
import html
import http.server
import json
import os
import platform
import socket
import socketserver
import subprocess
import sys
import threading
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import chrome  # noqa: E402

DATOS = AQUI / "datos"
CONFIG = AQUI / "config.json"
GRAPH = "https://graph.facebook.com/v26.0/"
# Cuentas de Meta que gastan: 1 activa, 3 con pago pendiente, 7 en revisión, 8 cobrando, 9 en período de gracia.
# Una cuenta con pago pendiente sigue gastando: si se deja afuera, la ganancia sale inflada.
CUENTAS_QUE_GASTAN = (1, 3, 7, 8, 9)
ESTADOS_PLATA = ("approved", "refunded", "chargeback")
VENTANA = 120          # s: igual que el panel de Impultienda
RECIENTES = 15 * 60    # s: puntos tenues de los que pasaron hace poco
PASO_MIRANDO = 5       # s entre lecturas con alguien mirando el globo
PASO_SOLO = 20         # s sin nadie mirando (la tabla guarda ~15 min: no se pierde nadie)

CONFIG_BASE = {
    "nombre": "EL GLOBO",
    "zona": "America/Argentina/Buenos_Aires",   # tu huso horario: define qué es "hoy"
    "pais_casa": "AR",                          # tu país: la pestaña Horarios compara contra él
    "inicio": None,                             # primer día que se puede elegir (None = hace un año)
    "impultienda_pct": 2.0,
    "contracargo_usd": 15.0,
    "impuesto_inversion_pct": 0.0,              # IVA o percepciones que tu tarjeta paga sobre Meta
    "pesos_argentinos": "blue",                 # "blue" u "oficial"
    "cuentas_meta": [],                         # vacío = todas las que ve el token; o ["act_123", ...]
    "chrome_puerto": 9222,
    "abrir_chrome_solo": True,                  # si el Chrome del globo está cerrado, lo abre en segundo plano
    "pasarelas": {
        "stripe": {"nombre": "Stripe", "pct": 2.9, "fijo_usd": 0.30, "internacional_pct": 1.5,
                   "conversion_pct": 1.0, "pais_local": "US"},
        "whop": {"nombre": "Whop", "pct": 2.7, "fijo_usd": 0.30, "internacional_pct": 1.5,
                 "conversion_pct": 1.0, "pais_local": "US"},
        "mercadopago": {"nombre": "Mercado Pago", "pct": 6.64, "fijo_usd": 0.0, "internacional_pct": 0.0,
                        "conversion_pct": 0.0, "pais_local": "AR"},
        "paypal": {"nombre": "PayPal", "pct": 3.49, "fijo_usd": 0.49, "internacional_pct": 1.5,
                   "conversion_pct": 3.0, "pais_local": "US"},
        "otra": {"nombre": "Otra", "pct": 0.0, "fijo_usd": 0.0, "internacional_pct": 0.0,
                 "conversion_pct": 0.0, "pais_local": "AR"},
    },
}
# `card` es la tarjeta directa del checkout argentino de Impultienda: cobra en pesos, como Mercado Pago.
PASARELA_DE = {"stripe": "stripe", "whop": "whop", "mercadopago": "mercadopago", "card": "mercadopago",
               "paypal": "paypal"}


# ------------------------------------------------------------------- útiles --
def leer_json(ruta, defecto):
    try:
        return json.loads(Path(ruta).read_text())
    except Exception:
        return defecto


def escribir_json(ruta, dato):
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    tmp = ruta.with_suffix(ruta.suffix + ".tmp")
    tmp.write_text(json.dumps(dato, ensure_ascii=False))
    tmp.replace(ruta)


def http_json(url, headers=None, timeout=60, cuerpo=None):
    # sin User-Agent, algunas APIs de cotizaciones devuelven 403
    h = {"User-Agent": "el-globo/1.0", **(headers or {})}
    datos = None
    if cuerpo is not None:
        datos, h["Content-Type"] = json.dumps(cuerpo).encode(), "application/json"
    req = urllib.request.Request(url, data=datos, headers=h, method="POST" if datos else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read() or b"null")


def config():
    c = json.loads(json.dumps(CONFIG_BASE))
    for k, v in leer_json(CONFIG, {}).items():
        if k == "pasarelas":
            for p, vals in v.items():
                c["pasarelas"].setdefault(p, {}).update(vals)
        elif not k.startswith("_"):
            c[k] = v
    return c


TZ = ZoneInfo(config()["zona"])


def hoy():
    return dt.datetime.now(TZ).date()


def fecha(s):
    return dt.date.fromisoformat(s)


def inicio():
    i = config().get("inicio")
    return fecha(i) if i else hoy() - dt.timedelta(days=365)


def utc_de(dia):
    """00:00 de tu huso de ese día, en UTC."""
    return dt.datetime.combine(dia, dt.time(), TZ).astimezone(dt.timezone.utc)


def _ts(s):
    """'2026-10-10T21:46:08.170111+00:00' -> epoch (tolera fracciones de cualquier largo)."""
    s = s.replace("Z", "+00:00")
    if "." in s:
        a, b = s.split(".", 1)
        frac = b[:len(b) - len(b.lstrip("0123456789"))]
        s = f"{a}.{frac[:6].ljust(6, '0')}{b[len(frac):]}"
    return dt.datetime.fromisoformat(s).timestamp()


def _cc(x):
    x = (x or "").strip().upper()
    return x if len(x) == 2 and x.isalpha() and x != "XX" else "??"


def comision(o, cfg):
    """(ingreso, comisión) de una orden en dólares. Una devolución no devuelve la comisión."""
    g = cfg["pasarelas"].get(o["pasarela"]) or cfg["pasarelas"]["otra"]
    pct = g["pct"]
    if o["pais"] != g.get("pais_local"):
        pct += g["internacional_pct"]
    if o["pasarela"] in ("stripe", "whop", "paypal") and o["moneda"] not in (None, "", "USD"):
        pct += g["conversion_pct"]
    com = o["usd"] * pct / 100 + g["fijo_usd"] + o["usd"] * cfg["impultienda_pct"] / 100
    if o["estado"] == "approved":
        return o["usd"], com
    if o["estado"] == "chargeback":
        return 0.0, com + cfg["contracargo_usd"]
    return 0.0, com


# ------------------------------------------------------------------ cambio --
class Cambio:
    """Cuántas unidades de cada moneda vale 1 dólar, día por día (se guarda en datos/cambio.json).
    Pesos argentinos: promedio compra/venta del blue (u oficial) de ese día. Lo demás: frankfurter."""

    def __init__(self):
        self.ruta = DATOS / "cambio.json"
        self.d = leer_json(self.ruta, {})
        self.lock = threading.Lock()

    def a_usd(self, monto, moneda, dia):
        return float(monto or 0) / self.por_dolar(moneda, dia)

    def por_dolar(self, moneda, dia):
        moneda = (moneda or "USD").upper()
        if moneda == "USD":
            return 1.0
        clave = dia.isoformat()
        with self.lock:
            if moneda == "ARS":
                tipo = config().get("pesos_argentinos", "blue")
                m = self.d.setdefault(f"ARS-{tipo}", {"dias": {}, "t": 0, "hoy_t": 0})
                cambio = self._pesos(m, tipo)
            else:
                m = self.d.setdefault(moneda, {"dias": {}, "hoy_t": 0})
                cambio = self._otra(moneda, m, clave)
            if cambio:
                escribir_json(self.ruta, self.d)
            dias = m["dias"]
            if clave in dias:
                return dias[clave]
            previas = [k for k in dias if k <= clave]
            if previas:
                return dias[max(previas)]
            if dias:
                return dias[min(dias)]
        raise RuntimeError(f"no tengo el cambio de {moneda} a dólares (¿sin internet?)")

    def _pesos(self, m, tipo):
        ahora, cambio = time.time(), False
        if ahora - m.get("t", 0) > 6 * 3600:
            try:
                for h in http_json(f"<URL>", timeout=20):
                    if h.get("compra") and h.get("venta"):
                        m["dias"][h["fecha"]] = (h["compra"] + h["venta"]) / 2
                m["t"], cambio = ahora, True
            except Exception as e:
                print("[aviso] historia del dólar:", e, file=sys.stderr)
        if ahora - m.get("hoy_t", 0) > 30 * 60:
            try:
                d = http_json(f"<URL>", timeout=15)
                m["dias"][hoy().isoformat()] = (d["compra"] + d["venta"]) / 2
                m["hoy_t"], cambio = ahora, True
            except Exception as e:
                print("[aviso] dólar de hoy:", e, file=sys.stderr)
        return cambio

    def _otra(self, moneda, m, clave):
        h = hoy().isoformat()
        if clave >= h:  # hoy: el último cambio publicado, renovado cada 6 h
            if h in m["dias"] and time.time() - m.get("hoy_t", 0) < 6 * 3600:
                return False
            url = f"<URL>"
        else:  # días pasados: todo el tramo en una sola llamada (fines de semana = el viernes)
            a, b = m.get("rango") or [None, None]
            if a and a <= clave <= b:
                return False
            ini, fin = min(clave, a or inicio().isoformat()), (hoy() - dt.timedelta(days=1)).isoformat()
            url = f"<URL>"
        try:
            r = http_json(url, timeout=20)
            if clave >= h:
                m["dias"][h], m["hoy_t"] = float(r["rates"][moneda]), time.time()
            else:
                for dia, v in r["rates"].items():
                    m["dias"][dia] = float(v[moneda])
                m["rango"] = [ini, fin]
            return True
        except Exception:
            pass
        try:  # monedas que el Banco Central Europeo no publica: el cambio de hoy de open.er-api.com
            r = http_json("<URL>", timeout=15)
            m["dias"].setdefault(clave, float(r["rates"][moneda]))
            m["dias"][h], m["hoy_t"] = float(r["rates"][moneda]), time.time()
            return True
        except Exception as e:
            print(f"[aviso] cambio de {moneda}:", e, file=sys.stderr)
            return False


# ------------------------------------------------------------- Impultienda --
class Impultienda:
    """Lee la base del panel con TU sesión, la del Chrome del globo. El token vive en el
    localStorage del panel y el panel lo renueva solo; si venció, se recarga la pestaña."""

    def __init__(self):
        self.puerto = int(config().get("chrome_puerto", 9222))
        self.ruta_apikey = DATOS / "impultienda-apikey.txt"
        self._ses, self._lock, self._abierto = None, threading.Lock(), 0.0

    def _chrome(self):
        if chrome.vivo(self.puerto):
            return True
        if config().get("abrir_chrome_solo", True) and time.time() - self._abierto > 300:
            self._abierto = time.time()
            if chrome.abrir(self.puerto):
                time.sleep(6)  # que el panel cargue y deje el token
                return True
        return False

    @staticmethod
    def _pestania(cdp):
        tg = [t for t in cdp.cmd("Target.getTargets")["targetInfos"]
              if t["type"] == "page" and "impultienda.ar" in t.get("url", "")]
        if tg:
            return tg[0]["targetId"]
        nuevo = cdp.cmd("Target.createTarget", {"url": "https://impultienda.ar/dashboard", "background": True})
        time.sleep(6)
        return nuevo["targetId"]

    def _clave_publica(self, cdp, ses):
        """La clave publicable del panel (pública por diseño de Supabase): se toma una vez del
        tráfico del propio panel y se guarda. No es un secreto; la que importa es tu sesión."""
        cdp.cmd("Network.enable", sesion=ses)
        cdp.cmd("Page.reload", sesion=ses)
        cdp.ws.s.settimeout(3)
        fin = time.time() + 25
        try:
            while time.time() < fin:
                try:
                    ev = json.loads(cdp.ws.recibir())
                except Exception:
                    continue
                if ev.get("method") in ("Network.requestWillBeSent", "Network.requestWillBeSentExtraInfo"):
                    p = ev.get("params") or {}
                    hd = (p.get("request") or {}).get("headers") or p.get("headers") or {}
                    low = {k.lower(): v for k, v in hd.items()}
                    if low.get("apikey"):
                        return low["apikey"]
        finally:
            cdp.ws.s.settimeout(30)
            try:
                cdp.cmd("Network.disable", sesion=ses)
            except Exception:
                pass
        raise RuntimeError("no pude leer la clave del panel de Impultienda: recargá el panel y probá de nuevo")

    def _leer_sesion(self):
        if not self._chrome():
            raise RuntimeError("el Chrome del globo está cerrado: abrilo con «python3 globo.py chrome»")
        cdp = chrome.conectar(self.puerto)
        try:
            ses = cdp.cmd("Target.attachToTarget", {"targetId": self._pestania(cdp), "flatten": True})["sessionId"]
            apikey = <SECRETO>().strip() if self.ruta_apikey.exists() else ""
            expr = ("(()=>{const k=Object.keys(localStorage).find(k=>/^sb-.*-auth-token$/.test(k));"
                    "if(!k)return null;try{const v=JSON.parse(localStorage.getItem(k));"
                    "return {k:k,t:v.access_token,e:v.expires_at}}catch(e){return null}})()")
            for _ in range(3):
                v = cdp.cmd("Runtime.evaluate", {"expression": expr, "returnByValue": True},
                            sesion=ses)["result"].get("value")
                if v and v.get("t") and v.get("e", 0) - time.time() > 90:
                    if not apikey:
                        apikey = <SECRETO>(cdp, ses)
                        self.ruta_apikey.parent.mkdir(parents=True, exist_ok=True)
                        self.ruta_apikey.write_text(apikey)
                        continue  # la recarga pudo renovar el token: se vuelve a leer
                    ref = v["k"][len("sb-"):-len("-auth-token")]
                    # Impultienda 2026-11: el proyecto solo acepta pedidos por su gateway (PT401 gateway_required)
                    return {"base": "https://<tienda>.impultienda.ar/rest/v1/", "apikey": apikey,
                            "token": v["t"], "exp": v["e"]}
                # vencido o sin sesión: recargar el panel le hace renovar el token
                cdp.cmd("Page.reload", sesion=ses)
                time.sleep(8)
            raise RuntimeError("en el Chrome del globo no está iniciada la sesión de Impultienda: entrá al panel una vez")
        finally:
            cdp.cerrar()

    def sesion(self):
        # el globo lee cada 5 s: la sesión se guarda en memoria hasta 90 s antes de vencer
        with self._lock:
            if not self._ses or self._ses["exp"] - time.time() <= 90:
                self._ses = self._leer_sesion()
            return self._ses

    def _cabeceras(self):
        s = self.sesion()
        return s["base"], {"apikey": s["apikey"], "Authorization": "Bearer " + s["token"]}

    def get(self, consulta):
        base, H = self._cabeceras()
        filas, desde = [], 0
        while True:
            lote = http_json(f"{base}{consulta}&limit=1000&offset={desde}", H, timeout=30)
            filas += lote
            if len(lote) < 1000:
                return filas
            desde += 1000

    def rpc(self, fn, cuerpo):
        base, H = self._cabeceras()
        return http_json(f"{base}rpc/{fn}", H, timeout=30, cuerpo=cuerpo)


# -------------------------------------------------------------------- Meta --
def token_meta():
    t = os.environ.get("GLOBO_META_TOKEN", "").strip()
    if not t and platform.system() == "Darwin":
        try:
            t = subprocess.run(["security", "find-generic-password", "-s", "globo-meta-token", "-w"],
                               capture_output=True, text=True, timeout=10).stdout.strip()
        except Exception:
            t = ""
    archivo = Path.home() / ".globo" / "meta-token"
    if not t and archivo.exists():
        t = archivo.read_text().strip()
    if not t:   # 14/12: arrancado por la torre (sin META_TOKEN en el entorno): el mismo token que usa meta_ads.py (llavero)
        try:
            sys.path.insert(0, str(AQUI.parent)); import meta_ads; t = (meta_ads._token() or "").strip()
        except Exception:
            t = ""
    if not t:
        raise RuntimeError("falta el token de Meta (ver «python3 globo.py probar»)")
    return t


class Meta:
    """Lo gastado por país y por día en cada cuenta publicitaria (solo lectura)."""

    def __init__(self):
        self.token = token_meta()
        self.carpeta = DATOS / "meta"
        self._locks = collections.defaultdict(threading.Lock)

    def _get(self, ruta, params):
        url = GRAPH + ruta + "?" + urllib.parse.urlencode(dict(params, access_token=self.token))
        filas = []
        while url:
            try:
                d = http_json(url, timeout=90)
            except urllib.error.HTTPError as e:
                try:
                    msg = json.loads(e.read())["error"]["message"]
                except Exception:
                    msg = f"HTTP {e.code}"
                raise RuntimeError(f"Meta: {msg}") from None
            if not isinstance(d.get("data"), list):  # un objeto suelto (me, debug_token)
                return d
            filas += d.get("data", [])
            url = (d.get("paging") or {}).get("next")
        return filas

    def cuentas(self):
        ruta = self.carpeta / "cuentas.json"
        d = leer_json(ruta, None)
        if not d or time.time() - d["t"] > 3600:
            filas = self._get("me/adaccounts", {"fields": "id,name,currency,timezone_name,account_status", "limit": 200})
            d = {"t": time.time(), "filas": filas}
            escribir_json(ruta, d)
        elegidas = set(config().get("cuentas_meta") or [])
        return [c for c in d["filas"] if c.get("account_status") in CUENTAS_QUE_GASTAN
                and (not elegidas or c["id"] in elegidas)]

    @staticmethod
    def _vigente(dia, guardado_t):
        """¿Sirve lo guardado de ese día? Hoy: 5 min. Últimos 3 días: 2 h (Meta sigue
        atribuyendo). Más viejo: sirve si se bajó con el día ya cerrado + 3."""
        edad, h = time.time() - guardado_t, hoy()
        if dia >= h:
            return edad < 5 * 60
        if dia >= h - dt.timedelta(days=3):
            return edad < 2 * 3600
        cerrado = dt.datetime.combine(dia + dt.timedelta(days=4), dt.time(), TZ).timestamp()
        return guardado_t >= cerrado or edad < 24 * 3600

    def _dias(self, cuenta, d0, d1):
        """{día: {país: gasto en la moneda de la cuenta}}; baja de Meta solo lo que falta."""
        carpeta = self.carpeta / cuenta
        with self._locks[cuenta]:
            dias, faltan, d = {}, [], d0
            while d <= d1:
                g = leer_json(carpeta / f"{d.isoformat()}.json", None)
                if d >= hoy():   # 14/12: hoy sale de la fuente unica compartida (herramientas/gasto_hoy.py), sin llamada propia
                    gh = _gasto_hoy_cuenta(cuenta)
                    if gh is not None:
                        dias[d] = gh
                        escribir_json(carpeta / f"{d.isoformat()}.json", {"t": time.time(), "paises": gh})
                        d += dt.timedelta(days=1)
                        continue
                    if g:   # Meta frenada: la ultima cifra buena, nunca error
                        dias[d] = g["paises"]
                        d += dt.timedelta(days=1)
                        continue
                if g and self._vigente(d, g["t"]):
                    dias[d] = g["paises"]
                else:
                    faltan.append(d)
                d += dt.timedelta(days=1)
            tramos = []  # días seguidos que faltan = una sola llamada
            for d in faltan:
                if tramos and d - tramos[-1][1] == dt.timedelta(days=1):
                    tramos[-1][1] = d
                else:
                    tramos.append([d, d])
            for a, b in tramos:
                filas = self._get(f"{cuenta}/insights", {
                    "level": "account", "breakdowns": "country", "time_increment": "1", "fields": "spend",
                    "time_range": json.dumps({"since": a.isoformat(), "until": b.isoformat()}), "limit": 500})
                por_dia = collections.defaultdict(dict)
                for f in filas:
                    cc = _cc(f.get("country"))
                    por_dia[f["date_start"]][cc] = por_dia[f["date_start"]].get(cc, 0) + float(f.get("spend") or 0)
                d = a
                while d <= b:
                    dias[d] = por_dia.get(d.isoformat(), {})
                    escribir_json(carpeta / f"{d.isoformat()}.json", {"t": time.time(), "paises": dias[d]})
                    d += dt.timedelta(days=1)
            return dias

    def gasto(self, d0, d1, cambio):
        """(Counter país -> dólares, hora de la última lectura de hoy)."""
        por_pais, cuando = collections.Counter(), None
        for c in self.cuentas():
            for d, paises in self._dias(c["id"], d0, d1).items():
                tasa = cambio.por_dolar(c.get("currency"), d)
                for cc, v in paises.items():
                    por_pais[cc] += v / tasa
            if d1 >= hoy():
                g = leer_json(self.carpeta / c["id"] / f"{hoy().isoformat()}.json", None)
                if g:
                    cuando = max(cuando or 0, g["t"])
        return por_pais, cuando


# -------------------------------------------------------------------- vivo --
class Vivo:
    def __init__(self):
        self.impul, self.cambio = Impultienda(), Cambio()
        try:
            self.meta, self.meta_error = Meta(), None
        except Exception as e:
            self.meta, self.meta_error = None, str(e)
        self.carpeta = DATOS / "vivo"
        self.carpeta.mkdir(parents=True, exist_ok=True)
        self.lock = threading.RLock()
        self.mirado = 0.0
        self.sesiones = {}                      # session_id -> fila de live_sessions
        self.eventos = collections.deque(maxlen=150)
        self.geo = leer_json(self.carpeta / "geo.json", {})
        self.visitas = {}                       # tienda -> {"landing": n, "checkout": n} de hoy
        self.tiendas = {}
        self.estado = {"impultienda": "arrancando", "leido": None}
        self._t = {"visitas": 0, "tiendas": 0, "guardar": 0}
        # "lo que no vi, no vi": lo que se lee al arrancar o después de un corte va al historial
        # marcado `viejo`: el globo no lo anima ni suena la caja.
        self._ultimo_ok, self._ponerse_al_dia = 0.0, True
        # país de cada tienda (para repartir sus visitas mientras no mostró sesiones ni ventas)
        self.pais_tienda = leer_json(self.carpeta / "pais-tienda.json", {})
        self._cache, self._cache_locks = {}, collections.defaultdict(threading.Lock)
        self._acum_dias = {}
        self._pool = concurrent.futures.ThreadPoolExecutor(max_workers=6)
        self._abrir_dia(hoy())

    # ------------------------------------------------------------ día --
    def _abrir_dia(self, dia):
        self.dia = dia
        g = leer_json(self.carpeta / f"{dia.isoformat()}.json", None) or {}
        # acum[tienda][país][página] = ids de sesión vistos hoy
        self.acum = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(set)))
        for tid, paises in (g.get("acum") or {}).items():
            for cc, pags in paises.items():
                for pag, ids in pags.items():
                    self.acum[tid][cc][pag].update(ids)
        self.ordenes = {}      # id -> último estado visto (para los eventos)
        self.compras = {}      # id -> compra aprobada de hoy (para el globo)
        self.ord_hoy = {}      # id -> orden de hoy con plata en juego (para las métricas)

    def _guardar(self):
        for tid, paises in self.acum.items():
            cnt = collections.Counter({cc: sum(len(i) for i in pags.values()) for cc, pags in paises.items() if cc != "??"})
            if cnt:
                cc, n = cnt.most_common(1)[0]
                if n >= 3 or tid not in self.pais_tienda:  # un visitante suelto de otro país no le cambia el país
                    self.pais_tienda[tid] = cc
        escribir_json(self.carpeta / "pais-tienda.json", self.pais_tienda)
        acum = {tid: {cc: {p: sorted(ids) for p, ids in pags.items()} for cc, pags in paises.items()}
                for tid, paises in self.acum.items()}
        escribir_json(self.carpeta / f"{self.dia.isoformat()}.json", {"acum": acum})
        escribir_json(self.carpeta / "geo.json", self.geo)

    # ------------------------------------------------------- lecturas --
    def _leer_tiendas(self):
        filas = self.impul.get("stores?select=id,name,subdomain,custom_domain,currency&deleted_at=is.null")
        self.tiendas = {f["id"]: f for f in filas}

    def _leer_sesiones(self):
        ahora = time.time()
        for f in self.impul.get("live_sessions?select=session_id,store_id,page,country,first_seen,last_seen"):
            sid, pag, cc = f["session_id"], (f.get("page") or "landing"), _cc(f.get("country"))
            ini, ult = _ts(f["first_seen"]), _ts(f["last_seen"])
            if ini < utc_de(self.dia).timestamp():
                continue
            previa = self.sesiones.get(sid)
            if not previa or previa["pagina"] != pag:
                # `sid` = el mismo id del punto en vivo: el globo viaja exacto a ese punto
                self.eventos.append({"id": f"s-{sid[:12]}-{pag}", "t": ini if not previa else ult, "tipo": pag,
                                     "pais": cc, "tienda": f["store_id"], "sid": sid[:10],
                                     "viejo": self._ponerse_al_dia})
            self.sesiones[sid] = {"id": sid[:10], "tienda": f["store_id"], "pagina": pag, "pais": cc,
                                  "ini": ini, "ult": ult}
            self.acum[f["store_id"]][cc][pag].add(sid[:12])
        for sid in [s for s, v in self.sesiones.items() if ahora - v["ult"] > RECIENTES]:
            del self.sesiones[sid]

    CAMPOS_ORDEN = ("id,store_id,created_at,total,payment_status,payment_method,buyer_country,buyer_currency,"
                    "seller_currency,is_post_purchase,ciudad:meta_tracking_data->>city,pais_meta:meta_tracking_data->>country")

    def _normal(self, o):
        """Una orden en dólares, con lo que hace falta para la comisión."""
        t = _ts(o["created_at"])
        dia = dt.datetime.fromtimestamp(t, TZ).date()
        # `total` está en la moneda del vendedor; sin ese dato: Mercado Pago = pesos, si no la de la tienda
        mon = (o.get("seller_currency") or ("ARS" if o["payment_method"] in ("mercadopago", "card") else None)
               or (self.tiendas.get(o["store_id"]) or {}).get("currency") or "USD").upper()
        return {"id": o["id"], "tienda": o["store_id"], "t": t, "dia": dia.isoformat(),
                "estado": o["payment_status"], "post": bool(o.get("is_post_purchase")),
                "usd": round(self.cambio.a_usd(o["total"], mon, dia), 2),
                "pais": _cc(o.get("buyer_country") or o.get("pais_meta") or ("AR" if mon == "ARS" else "")),
                "ciudad": o.get("ciudad") or "",
                "pasarela": PASARELA_DE.get(o["payment_method"], "otra"),
                "moneda": (o.get("buyer_currency") or mon).upper()}

    def _leer_ordenes(self):
        ini = utc_de(self.dia).strftime("%Y-%m-%dT%H:%M:%SZ")
        for o in self.impul.get(f"orders?select={self.CAMPOS_ORDEN}&created_at=gte.{ini}&order=created_at.asc"):
            est = o["payment_status"]
            n = self._normal(o)
            if self.ordenes.get(o["id"]) != est:
                tipo = {"approved": "upsell" if n["post"] else "compra", "pending": "pago", "rejected": "rechazado",
                        "refunded": "reembolso", "chargeback": "contracargo"}.get(est)
                # un reembolso solo es noticia si la compra era de hoy y ya estaba cobrada
                if tipo in ("reembolso", "contracargo") and self.ordenes.get(o["id"]) is None:
                    tipo = None
                # un upsell rechazado o pendiente no es noticia: el comprador ya compró
                if tipo and not (n["post"] and est in ("pending", "rejected")):
                    # en vivo, la hora es la de cuando se vio el cambio (una compra se aprueba minutos
                    # después de crear la orden); en el historial, la de la orden
                    self.eventos.append({"id": f"o-{o['id'][:12]}-{est}",
                                         "t": n["t"] if self._ponerse_al_dia else time.time(), "tipo": tipo,
                                         "pais": n["pais"], "tienda": o["store_id"], "usd": n["usd"],
                                         "ciudad": n["ciudad"], "orden": o["id"][:12], "viejo": self._ponerse_al_dia})
                self.ordenes[o["id"]] = est
            if est in ESTADOS_PLATA:
                self.ord_hoy[o["id"]] = n
            else:
                self.ord_hoy.pop(o["id"], None)
            if est != "approved":
                self.compras.pop(o["id"], None)
            else:
                self.compras[o["id"]] = {"id": o["id"][:12], "t": n["t"], "pais": n["pais"], "ciudad": n["ciudad"],
                                         "usd": n["usd"], "tienda": o["store_id"], "post": n["post"], "_oid": o["id"]}

    def _ubicar_compras(self, maximo=6):
        """Coordenadas de la ciudad de cada compra de hoy (una consulta por compra, se guardan)."""
        hechas = 0
        for c in list(self.compras.values()):
            if c["_oid"] in self.geo or hechas >= maximo:
                continue
            hechas += 1
            t0 = dt.datetime.fromtimestamp(c["t"] - 1, dt.timezone.utc).isoformat()
            t1 = dt.datetime.fromtimestamp(c["t"] + 1, dt.timezone.utc).isoformat()
            try:
                filas = self.impul.rpc("order_geo_counts", {"p_store_id": c["tienda"], "p_from": t0, "p_to": t1})
            except Exception:
                continue
            ok = [f for f in filas if f.get("lat") is not None and f.get("lng") is not None
                  and not (f["lat"] == 0 and f["lng"] == 0)]
            self.geo[c["_oid"]] = [ok[0]["lat"], ok[0]["lng"], ok[0].get("city") or ""] if len(ok) == 1 else None

    def _visitas_por_tienda(self, ini, fin):
        """{tienda: {"landing": n, "checkout": n}} entre dos instantes UTC (las tiendas en paralelo)."""
        def una(tid):
            try:
                filas = self.impul.rpc("visit_counts_by_page", {"p_store_id": tid, "p_from": ini.isoformat(),
                                                                "p_to": fin.isoformat()})
                return tid, {f["page"]: int(f["count"]) for f in filas}
            except Exception:
                return tid, None
        return {tid: v for tid, v in self._pool.map(una, list(self.tiendas)) if v is not None}

    def _leer_visitas(self):
        self.visitas = self._visitas_por_tienda(utc_de(self.dia), dt.datetime.now(dt.timezone.utc))

    # --------------------------------------------------------- bucles --
    def bucle(self):
        while True:
            t0 = time.time()
            try:
                self.tick()
            except Exception as e:
                traceback.print_exc()
                with self.lock:
                    self.estado["impultienda"] = str(e)
            mirando = time.time() - self.mirado < 90
            time.sleep(max(1.0, (PASO_MIRANDO if mirando else PASO_SOLO) - (time.time() - t0)))

    def tick(self):
        ahora = time.time()
        with self.lock:
            # más de 60 s sin leer (arranque o corte): lo que aparezca ahora ya pasó, es historia
            self._ponerse_al_dia = ahora - self._ultimo_ok > 60
            h = hoy()
            if h != self.dia:
                self._guardar()
                self._abrir_dia(h)
                self._cache.clear()
            if not self.tiendas or ahora - self._t["tiendas"] > 3600:
                self._leer_tiendas()
                self._t["tiendas"] = ahora
            self._leer_sesiones()
            self._leer_ordenes()
            self._ubicar_compras()
            if ahora - self._t["visitas"] > (45 if ahora - self.mirado < 90 else 300):
                self._leer_visitas()
                self._t["visitas"] = ahora
            if ahora - self._t["guardar"] > 60:
                self._guardar()
                self._t["guardar"] = ahora
            self.estado = {"impultienda": "ok", "leido": ahora}
            self._ultimo_ok = ahora

    def bucle_meta(self):
        """Lo invertido hoy se relee cada 4 min en segundo plano: la página nunca espera a Meta."""
        while True:
            self._gasto(self.dia, self.dia)
            time.sleep(240)

    def precalentar(self):
        """Deja listos los rangos de los botones (Ayer, 7 días, 30 días, Este mes): el primer
        cálculo de un rango tarda unos segundos y así el botón responde al instante."""
        time.sleep(30)
        while True:
            h = self.dia
            for d0, d1 in ((h - dt.timedelta(days=1), h - dt.timedelta(days=1)), (h - dt.timedelta(days=6), h),
                           (h - dt.timedelta(days=29), h), (h.replace(day=1), h)):
                try:
                    self.foto(d0, d1, mirar=False)
                except Exception as e:
                    print("[aviso] precalentar:", e, flush=True)
            time.sleep(540)

    # ------------------------------------------- días pasados (con caché) --
    def _cacheado(self, clave, ttl, fn):
        hit = self._cache.get(clave)
        if hit and time.time() - hit[0] < ttl:
            return hit[1]
        with self._cache_locks[clave]:  # dos pedidos a la vez: el segundo espera al primero
            hit = self._cache.get(clave)
            if hit and time.time() - hit[0] < ttl:
                return hit[1]
            v = fn()
            self._cache[clave] = (time.time(), v)
            return v

    def _ordenes_pasado(self, d0, d1):
        """Órdenes con plata en juego entre dos días pasados: una consulta por día, en paralelo y
        guardadas (una sola consulta de muchos días se puede colgar)."""
        def un_dia(d):
            def leer():
                ini = utc_de(d).strftime("%Y-%m-%dT%H:%M:%SZ")
                fin = utc_de(d + dt.timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
                q = (f"orders?select={self.CAMPOS_ORDEN}&payment_status=in.({','.join(ESTADOS_PLATA)})"
                     f"&created_at=gte.{ini}&created_at=lt.{fin}&order=created_at.asc")
                return [self._normal(o) for o in self.impul.get(q)]
            # los días recientes todavía cambian (reembolsos, contracargos): se releen más seguido
            return self._cacheado(("ord", d), 600 if (self.dia - d).days <= 3 else 6 * 3600, leer)
        dias = [d0 + dt.timedelta(days=i) for i in range((d1 - d0).days + 1)]
        return [o for lote in self._pool.map(un_dia, dias) for o in lote]

    def _visitas_pasado(self, d0, d1):
        return self._cacheado(("vis", d0, d1), 600,
                              lambda: self._visitas_por_tienda(utc_de(d0), utc_de(d1 + dt.timedelta(days=1))))

    def _geo_pasado(self, d0, d1):
        """Ciudades de los compradores por tienda (puntos verdes del globo)."""
        def leer():
            ini, fin = utc_de(d0).isoformat(), utc_de(d1 + dt.timedelta(days=1)).isoformat()

            def una(tid):
                try:
                    return self.impul.rpc("order_geo_counts", {"p_store_id": tid, "p_from": ini, "p_to": fin})
                except Exception:
                    return []
            return [f for lote in self._pool.map(una, list(self.tiendas)) for f in lote]
        return self._cacheado(("geo", d0, d1), 600, leer)

    def _acum_de(self, dia):
        """{tienda: Counter(país -> sesiones)} de un día (el registro que guarda este motor)."""
        if dia == self.dia:
            return {tid: collections.Counter({cc: sum(len(i) for i in pags.values()) for cc, pags in paises.items()})
                    for tid, paises in list(self.acum.items())}
        if dia not in self._acum_dias:
            g = leer_json(self.carpeta / f"{dia.isoformat()}.json", None) or {}
            self._acum_dias[dia] = {tid: collections.Counter({cc: sum(len(i) for i in pags.values())
                                                              for cc, pags in paises.items()})
                                    for tid, paises in (g.get("acum") or {}).items()}
        return self._acum_dias[dia]

    def _gasto(self, d0, d1):
        if not self.meta:
            return collections.Counter(), None
        try:
            r = self.meta.gasto(d0, d1, self.cambio)
            self.meta_error = None
            return r
        except Exception as e:
            self.meta_error = str(e)
            print("[aviso] Meta:", e, file=sys.stderr, flush=True)
            return collections.Counter(), None

    # ------------------------------------------------------- la foto --
    def foto(self, desde=None, hasta=None, mirar=True):
        if mirar:
            self.mirado = time.time()
        h = self.dia
        hasta = min(hasta or h, h)
        desde = max(min(desde or h, hasta), inicio())
        ahora = time.time()
        with self.lock:
            vivo = {
                "vivos": [dict(s) for s in self.sesiones.values() if ahora - s["ult"] <= VENTANA],
                "recientes": [dict(s) for s in self.sesiones.values() if ahora - s["ult"] > VENTANA],
                "eventos": [dict(e) for e in sorted(self.eventos, key=lambda e: e["t"])[-60:]],
                "compras_hoy": [dict(c) for c in self.compras.values()],
                "visitas_hoy": dict(self.visitas), "ord_hoy": list(self.ord_hoy.values()),
                "estado": dict(self.estado),
            }
        return self._armar(desde, hasta, h, vivo)

    def _armar(self, desde, hasta, h, vivo):
        ahora = time.time()
        nombre = {tid: t["name"] for tid, t in self.tiendas.items()}
        incluye_hoy = hasta >= h
        pasado = (desde, min(hasta, h - dt.timedelta(days=1))) if desde < h else None
        cfg = config()
        imp = 1 + cfg.get("impuesto_inversion_pct", 0) / 100

        # ---- órdenes, visitas y reparto de las visitas por país en el rango
        ordenes = (self._ordenes_pasado(*pasado) if pasado else []) + (vivo["ord_hoy"] if incluye_hoy else [])
        visitas = collections.defaultdict(collections.Counter)
        if pasado:
            for tid, v in self._visitas_pasado(*pasado).items():
                visitas[tid].update(v)
        if incluye_hoy:
            for tid, v in vivo["visitas_hoy"].items():
                visitas[tid].update(v)
        sesiones_pais = collections.defaultdict(collections.Counter)
        d = desde
        while d <= hasta:
            for tid, cnt in self._acum_de(d).items():
                sesiones_pais[tid].update(cnt)
            d += dt.timedelta(days=1)
        compradores_pais = collections.defaultdict(collections.Counter)
        for o in ordenes:
            if o["estado"] == "approved" and not o["post"] and o["pais"] != "??":
                compradores_pais[o["tienda"]][o["pais"]] += 1
        # las visitas de cada tienda se reparten por país según las sesiones vistas; si no hay,
        # según sus compradores; si tampoco, al país de la tienda
        reparto = {}
        for tid in set(visitas) | set(self.tiendas):
            cnt = sesiones_pais.get(tid) or compradores_pais.get(tid)
            if not cnt and self.pais_tienda.get(tid):
                cnt = collections.Counter({self.pais_tienda[tid]: 1})
            reparto[tid] = cnt or collections.Counter({"??": 1})
        gasto, gasto_t = self._gasto(desde, hasta)

        paises = collections.defaultdict(lambda: collections.defaultdict(float))
        tiendas = collections.defaultdict(lambda: collections.defaultdict(float))
        for s in vivo["vivos"]:
            k = "vivo_checkout" if s["pagina"] == "checkout" else "vivo"
            paises[s["pais"]][k] += 1
            tiendas[s["tienda"]][k] += 1
        for tid, v in visitas.items():
            tiendas[tid]["visitas"] += v.get("landing", 0)
            tiendas[tid]["checkouts"] += v.get("checkout", 0)
            cnt = reparto.get(tid) or collections.Counter({"??": 1})
            n_tot = sum(cnt.values())
            for cc, n in cnt.items():
                paises[cc]["visitas"] += v.get("landing", 0) * n / n_tot
                paises[cc]["checkouts"] += v.get("checkout", 0) * n / n_tot
        tot = collections.defaultdict(float)
        for o in ordenes:
            ingreso, com = comision(o, cfg)
            for fila in (paises[o["pais"]], tiendas[o["tienda"]], tot):
                fila["facturacion"] += ingreso
                fila["comisiones"] += com
                if o["estado"] == "approved":
                    fila["upsells" if o["post"] else "compras"] += 1
                    if o["post"]:
                        fila["fact_upsells"] += ingreso
                else:
                    fila["devoluciones"] += 1
        for cc, usd in gasto.items():
            paises[cc]["gasto"] += usd * imp
            tot["gasto"] += usd * imp

        def cerrar(f, extra):
            r = {k: round(f.get(k, 0), 2) for k in ("facturacion", "comisiones", "gasto", "fact_upsells")}
            r.update({k: int(round(f.get(k, 0))) for k in ("vivo", "vivo_checkout", "visitas", "checkouts", "compras",
                                                           "upsells", "devoluciones")})
            r["ganancia"] = round(r["facturacion"] - r["comisiones"] - r["gasto"], 2)
            return {**extra, **r}

        # solo los países y tiendas que reciben gente: visitas, alguien ahora o una compra
        def recibe(f):
            return f["visitas"] or f["vivo"] or f["vivo_checkout"] or f["compras"]

        filas_p = [f for f in (cerrar(p, {"cc": cc}) for cc, p in paises.items()) if recibe(f)]
        filas_p.sort(key=lambda p: (p["cc"] == "??", -(p["vivo"] + p["vivo_checkout"]), -p["facturacion"], -p["visitas"]))
        filas_t = []
        for tid, v in tiendas.items():
            if tid not in nombre:
                continue
            f = cerrar(v, {"id": tid, "nombre": nombre[tid], "pais": reparto[tid].most_common(1)[0][0] if tid in reparto else "??"})
            if recibe(f):
                del f["gasto"], f["ganancia"]  # el gasto de Meta va por país, no por tienda
                filas_t.append(f)
        filas_t.sort(key=lambda t: (-(t["vivo"] + t["vivo_checkout"]), -t["facturacion"], -t["visitas"]))

        totales = cerrar(tot, {})
        totales.update({"vivo": sum(1 for s in vivo["vivos"] if s["pagina"] != "checkout"),
                        "vivo_checkout": sum(1 for s in vivo["vivos"] if s["pagina"] == "checkout"),
                        "visitas": sum(v.get("landing", 0) for v in visitas.values()),
                        "checkouts": sum(v.get("checkout", 0) for v in visitas.values()),
                        "roas": round(totales["facturacion"] / totales["gasto"], 2) if totales["gasto"] else None})

        # ---- puntos verdes: las ciudades de los compradores del rango
        puntos = collections.defaultdict(lambda: {"n": 0})
        if pasado:
            for f in self._geo_pasado(*pasado):
                if f.get("lat") is None or f.get("lng") is None or (f["lat"] == 0 and f["lng"] == 0):
                    continue
                p = puntos[(round(f["lat"], 2), round(f["lng"], 2))]
                p.update({"lat": f["lat"], "lng": f["lng"], "ciudad": f.get("city") or "", "pais": _cc(f.get("country"))})
                p["n"] += int(f.get("orders") or 0)
        compras_hoy = []
        for c in sorted(vivo["compras_hoy"], key=lambda c: c["t"]):
            g = self.geo.get(c["_oid"])
            c = {k: v for k, v in c.items() if not k.startswith("_")}
            c["tienda"] = nombre.get(c["tienda"], "")
            if g:
                c.update({"lat": g[0], "lng": g[1], "ciudad": c["ciudad"] or g[2]})
            compras_hoy.append(c)
            if incluye_hoy and g and not c["post"]:
                p = puntos[(round(g[0], 2), round(g[1], 2))]
                p.update({"lat": g[0], "lng": g[1], "ciudad": c["ciudad"], "pais": c["pais"]})
                p["n"] += 1

        # ---- las ventas del rango (el panel de la derecha cuando el rango no incluye hoy)
        ventas = []
        for o in sorted(ordenes, key=lambda o: -o["t"])[:80]:
            tipo = {"approved": "upsell" if o["post"] else "compra", "refunded": "reembolso",
                    "chargeback": "contracargo"}[o["estado"]]
            ventas.append({"id": "v-" + o["id"][:12], "t": o["t"], "tipo": tipo, "pais": o["pais"], "ciudad": o["ciudad"],
                           "usd": o["usd"], "tienda": nombre.get(o["tienda"], "")})

        return {
            "ahora": ahora, "hoy": h.isoformat(), "inicio": inicio().isoformat(),
            "desde": desde.isoformat(), "hasta": hasta.isoformat(), "incluye_hoy": incluye_hoy, "ventana": VENTANA,
            "vivos": [{"id": s["id"], "pais": s["pais"], "pagina": s["pagina"], "tienda": nombre.get(s["tienda"], ""),
                       "seg": round(ahora - s["ini"])} for s in vivo["vivos"]],
            "recientes": [{"id": s["id"], "pais": s["pais"], "pagina": s["pagina"], "hace": round(ahora - s["ult"])}
                          for s in vivo["recientes"]],
            "compras_hoy": compras_hoy,
            "puntos": [p for p in puntos.values() if p["n"]],
            "eventos": [{**e, "tienda": nombre.get(e["tienda"], "")} for e in vivo["eventos"]],
            "ventas": ventas,
            "paises": filas_p, "tiendas": filas_t, "totales": totales,
            # los países donde hay tienda (pestaña Horarios)
            "paises_tiendas": sorted({cc for cc in self.pais_tienda.values() if cc != "??"}),
            "estado": {**vivo["estado"], "meta_error": self.meta_error,
                       "meta": dt.datetime.fromtimestamp(gasto_t, TZ).strftime("%H:%M") if gasto_t else None},
        }


# ----------------------------------------------------------------- servidor --
class Manejador(http.server.BaseHTTPRequestHandler):
    vivo = None
    TIPOS = {".js": "text/javascript", ".json": "application/json", ".jpg": "image/jpeg",
             ".png": "image/png", ".mp3": "audio/mpeg"}

    def log_message(self, fmt, *args):
        pass

    def _enviar(self, codigo, cuerpo, tipo="application/json; charset=utf-8"):
        datos = cuerpo if isinstance(cuerpo, bytes) else json.dumps(cuerpo, ensure_ascii=False).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = dict(urllib.parse.parse_qsl(u.query))
        try:
            if u.path in ("/", "/globo", "/index.html"):
                cfg = config()
                # la página toma tu huso, tu país y el nombre de estos atributos
                attrs = " ".join(f'data-{k}="{html.escape(str(v), quote=True)}"' for k, v in (
                    ("zona", cfg["zona"]), ("casa", cfg.get("pais_casa", "AR")), ("nombre", cfg.get("nombre", "EL GLOBO"))))
                pagina = (AQUI / "globo.html").read_text().replace('<html lang="es">', f'<html lang="es" {attrs}>', 1)
                return self._enviar(200, pagina.encode(), "text/html; charset=utf-8")
            if u.path == "/api/vivo":
                desde = fecha(q["desde"]) if q.get("desde") else None
                hasta = fecha(q["hasta"]) if q.get("hasta") else None
                version = int((AQUI / "globo.html").stat().st_mtime)
                return self._enviar(200, dict(self.vivo.foto(desde, hasta), version=version))
            if u.path.startswith("/vendor/"):
                ruta = (AQUI / u.path.lstrip("/")).resolve()
                if ruta.parent == (AQUI / "vendor").resolve() and ruta.is_file() and ruta.suffix in self.TIPOS:
                    return self._enviar(200, ruta.read_bytes(), self.TIPOS[ruta.suffix])
            return self._enviar(404, {"error": "no existe"})
        except Exception as e:
            traceback.print_exc()
            return self._enviar(500, {"error": str(e)})


def _gasto_hoy_cuenta(cuenta):
    """{pais: gasto} de hoy de esa cuenta desde logs/gasto-hoy.json (una sola fuente; la refresca quien lee, con candado)."""
    try:
        h = str(Path(__file__).resolve().parent.parent)
        if h not in sys.path:
            sys.path.insert(0, h)
        import gasto_hoy
        c = gasto_hoy.foto()["cuentas"].get(cuenta)
        if c is None:
            return None
        out = {}
        for cc, v in c["paises"].items():
            k = _cc(cc)
            out[k] = out.get(k, 0) + v
        return out
    except Exception as e:
        print("[aviso] gasto_hoy:", e, flush=True)
        return None


class Servidor(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = False   # 14/12: en Windows con True se juntaron 31 globos en el mismo puerto (1,2 GB de RAM)

    def server_bind(self):
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


class ServidorRed(Servidor):
    """IPv6 + IPv4 a la vez: los celulares a veces resuelven el nombre de la compu por IPv6."""
    address_family = socket.AF_INET6

    def server_bind(self):
        self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
        super().server_bind()


# ------------------------------------------------------------------ probar --
def probar():
    """Prueba cada conexión y dice exactamente qué falta. Nunca imprime claves."""
    cfg, faltan = config(), 0

    def linea(ok, texto, arreglo=""):
        nonlocal faltan
        faltan += 0 if ok else 1
        print(f"[{'ok' if ok else 'falta'}] {texto}" + (f"\n        → {arreglo}" if arreglo and not ok else ""))

    linea(sys.version_info >= (3, 9), f"Python {platform.python_version()}", "hace falta Python 3.9 o más nuevo")
    try:
        ZoneInfo(cfg["zona"])
        linea(True, f"Huso horario: {cfg['zona']} (hoy es {hoy().isoformat()}) · país {cfg.get('pais_casa')}")
    except Exception:
        linea(False, f"Huso horario «{cfg['zona']}» no existe", "poné uno válido en config.json, ej. Europe/Madrid")
    puerto = int(cfg.get("chrome_puerto", 9222))
    ok_chrome = chrome.vivo(puerto)
    linea(ok_chrome, f"Chrome del globo abierto (puerto {puerto}, solo en esta compu)", "python3 globo.py chrome")
    imp = Impultienda()
    if ok_chrome:
        try:
            tiendas = imp.get("stores?select=id,name,currency&deleted_at=is.null")
            linea(True, f"Impultienda: {len(tiendas)} tiendas · " + ", ".join(f"{t['name']} ({t.get('currency') or '?'})"
                                                                           for t in tiendas[:8]))
            vivos = imp.get("live_sessions?select=session_id,page")
            linea(True, f"En vivo: {len(vivos)} sesiones en la tabla ahora")
        except Exception as e:
            linea(False, f"Impultienda: {e}", "en el Chrome del globo entrá a impultienda.ar con tu cuenta")
    try:
        m = Meta()
        yo = m._get("me", {"fields": "id,name"})
        info = m._get("debug_token", {"input_token": m.token}).get("data", {})
        scopes, vence = set(info.get("scopes") or []), info.get("expires_at")
        lee = bool(scopes & {"ads_read", "ads_management"})
        linea(lee, f"Token de Meta: responde ({yo.get('name') or 'usuario de sistema'}) · "
                   + ("no vence" if not vence else f"VENCE el {time.strftime('%d/%m/%Y', time.localtime(vence))}"),
              "el token necesita el permiso ads_read")
        cuentas = m.cuentas()
        linea(bool(cuentas), f"Cuentas de Meta que gastan: {len(cuentas)} · "
                             + ", ".join(f"{c['name']} ({c.get('currency')})" for c in cuentas[:8]),
              "el token no ve ninguna cuenta activa: asignale las cuentas al usuario del token")
        otras = sorted({c.get("timezone_name") for c in cuentas if c.get("timezone_name") not in (None, cfg["zona"])})
        if otras:
            print(f"[aviso] estas cuentas tienen otro huso que el tuyo ({', '.join(otras)}): el día de Meta "
                  f"no empieza a la misma hora que el de Impultienda; lo invertido de hoy puede correrse unas horas")
    except Exception as e:
        linea(False, f"Meta: {e}", "guardá el token en el Llavero: security add-generic-password -a \"$USER\" "
                                   "-s globo-meta-token -w   (te lo pide escondido; pegalo y Enter)")
    print("\nTodo listo: python3 globo.py servir" if not faltan else f"\nFaltan {faltan} cosas (arriba dice cómo).")
    return 0 if not faltan else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("servir")
    s.add_argument("--puerto", type=int, default=8765)
    s.add_argument("--red", action="store_true", help="también desde los aparatos de tu WiFi (solo para mirar)")
    sub.add_parser("probar")
    sub.add_parser("chrome")
    f = sub.add_parser("foto")
    f.add_argument("--desde")
    f.add_argument("--hasta")
    a = ap.parse_args()
    DATOS.mkdir(parents=True, exist_ok=True)
    if a.cmd == "probar":
        sys.exit(probar())
    if a.cmd == "chrome":
        puerto = int(config().get("chrome_puerto", 9222))
        ok = chrome.abrir(puerto, al_frente=True)
        print("[ok] Chrome del globo abierto. Entrá a Impultienda con tu cuenta (una sola vez) y dejalo abierto."
              if ok else "[error] Chrome no abrió el puerto de depuración")
        return
    if a.cmd == "foto":
        v = Vivo()
        v.tick()
        r = v.foto(fecha(a.desde) if a.desde else None, fecha(a.hasta) if a.hasta else None)
        print(json.dumps(r, ensure_ascii=False, indent=1))
        return
    Manejador.vivo = Vivo()
    for fn in (Manejador.vivo.bucle, Manejador.vivo.bucle_meta, Manejador.vivo.precalentar):
        threading.Thread(target=fn, daemon=True).start()
    host = "::" if a.red else "127.0.0.1"
    srv = (ServidorRed if a.red else Servidor)((host, a.puerto), Manejador)
    red = f" y en tu WiFi: <URL>).split('.')[0]}.local:{a.puerto}" if a.red else ""
    print(f"[ok] el globo está en http://127.0.0.1:{a.puerto}{red}", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
