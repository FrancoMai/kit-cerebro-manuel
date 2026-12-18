"""cuentas_meta.py - UNA fuente de las cuentas publicitarias de Meta (Franco 2026-12-18).

CP CEREBRO (<ID>) y CP CEREBRO 2 (<ID>) quedaron DESHABILITADAS por Meta el 2026-12-18.
Desde ahi hay 3 cuentas (portfolio MindSet Primero <ID>, USD, hora AR), sin instagram_user_id:
  - ESCALA GLOBAL S/O   act_<CUENTA_META>: solo Sabiduria Oculta, pagina <ID>.
  - TESTEOS GLOBAL      act_<CUENTA_META>: toda oferta nueva/modelada/clon en testeo, max 10 campanas nuevas por dia,
                        pagina <ID> (Create True Life).
  - ESCALA Winners      act_<CUENTA_META>: ganadoras escaladas, replicas, idioma, renovaciones, BIDCAP; pagina <ID>.
Las cuentas VIEJAS se LEEN (historial de gasto/ventas/ROAS de las campanas migradas con el MISMO nombre) y NUNCA se escriben.
Fuente de la regla: ~/cerebro/02-notas/ficha-regla-anuncios-meta.md.
"""
import re
import unicodedata

ESCALA_SO = "act_<CUENTA_META>"
TESTEOS = "act_<CUENTA_META>"
WINNERS = "act_<CUENTA_META>"

NUEVAS = {ESCALA_SO: "ESCALA GLOBAL S/O", TESTEOS: "TESTEOS GLOBAL", WINNERS: "ESCALA Winners"}
PAGINAS = {ESCALA_SO: "<ID>", TESTEOS: "<ID>", WINNERS: "<ID>"}

# Solo lectura (historial). Nunca crear, editar, pausar ni prender aca.
VIEJAS = {"act_<CUENTA_META>": "CP CEREBRO (deshabilitada 2026-12-18)",
          "act_<CUENTA_META>": "CP CEREBRO 2 (deshabilitada 2026-12-18)",
          "act_<CUENTA_META>": "francia (baja)"}

TODAS = {**NUEVAS, **VIEJAS}
PAGINAS_PROHIBIDAS = {"<ID>", "<ID>"}   # Good Living Today, Good Life Today: nunca mas
TOPE_TESTEOS_DIA = 10


def ids(dic):
    """Lista de ids sin 'act_'."""
    return [k.replace("act_", "") for k in dic]


def es_so(nombre):
    n = unicodedata.normalize("NFKD", nombre or "")
    n = "".join(c for c in n if not unicodedata.combining(c)).lower()
    return "s/o" in n or "sabiduria oculta" in n


def cuenta_para(tipo, nombre=""):
    """tipo: 'testeo' (nueva/modelada/clon) | 'escala' (escala, replica, idioma, renovacion, bidcap)."""
    if es_so(nombre):
        return ESCALA_SO
    return TESTEOS if tipo == "testeo" else WINNERS


def norm_nombre(s):
    s = unicodedata.normalize("NFKD", str(s or ""))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().lower()
