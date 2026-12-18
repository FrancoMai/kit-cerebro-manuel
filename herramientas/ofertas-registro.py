#!/usr/bin/env python3
"""
ofertas-registro.py — memoria de dedup del loop diario de ofertas.

Lo llama pipeline-ofertas.sh (y la sesion claude que corre el barrido) para
que el dossier de cada manana no vuelva a mostrar lo ya visto. SOLO LEE; el
unico que escribe en el vault es /orden.

Fuentes de verdad (lectura):
  1. ~/cerebro/_staging/espionaje/landings-ganadoras.md  (registro canonico)
  2. ~/fuentes/ofertas/*-dossier.md  (lineas [ledger] de corridas previas)

Veredictos de `estado <clave>` (clave = dominio o nombre de pagina):
  BLOQUEADA     no aparece en el dossier: descartada/placebo en el registro
                (permanente, lo levanta solo el dueño del cerebro) o NO con menos de 90 dias.
  EN-COLA       ya mostrada hace poco (GO <7 dias sin elegir, DUDOSA <14):
                va en "En cola" del dossier, una linea, sin re-chequeo.
  RECONSIDERAR  DUDOSA con 14+ dias: puede volver como candidata SOLO si la
                senal crecio fuerte (duplico ads o sumo un anunciante nuevo).
  CONOCIDA      figura en el registro (validada/potencial/referencia) o es un
                GO viejo: no es candidata nueva; si su senal cambio fuerte va
                una linea en "Movimientos de conocidas".
  LIBRE         nunca vista: pasa al chequeo liviano.

Ventanas (decision de diseno 2026-07-30, salen de la nota
04-chequeo-liviano-de-potencial: "un NO no se re-evalua por tres meses"):
  NO -> 90 dias  ·  DUDOSA -> 14 dias en cola  ·  GO sin elegir -> 7 dias en cola

El estado que se deduce del registro es APROXIMADO (por seccion + la palabra
'placebo'/'DESESTIMADA' en la linea): alcanza para dedup. El canon lo lee un
humano o la sesion claude en el archivo mismo.

Uso:
  ofertas-registro.py estado <clave> [opciones]
  ofertas-registro.py filtrar [opciones]        # claves por stdin, una por linea
  ofertas-registro.py cola [opciones]           # la cola vigente para el dossier
  ofertas-registro.py listar [opciones]         # todo lo conocido, TSV
  ofertas-registro.py seco --salida <archivo>   # dossier de ejemplo (corrida en seco)
Opciones (solo para pruebas; los defaults son los reales):
  --registro <archivo>  --dossiers <carpeta>  --hoy YYYY-MM-DD
"""

import argparse
import glob
import os
import re
import shlex
import sys
from datetime import date, datetime

try:
    from zoneinfo import ZoneInfo
    TZ_AR = ZoneInfo("America/Argentina/Buenos_Aires")
except Exception:
    TZ_AR = None

REGISTRO_DEFAULT = os.path.expanduser("~/cerebro/_staging/espionaje/landings-ganadoras.md")
DOSSIERS_DEFAULT = os.path.expanduser("~/fuentes/ofertas")

VENTANA_NO = 90       # dias sin reevaluar un NO
VENTANA_DUDOSA = 14   # dias que una DUDOSA queda en cola
VENTANA_GO = 7        # dias que un GO sin elegir queda en cola

# Extensiones que parecen dominio pero son archivos
NO_DOMINIO = (".md", ".py", ".sh", ".txt", ".json", ".png", ".jpg", ".vtt", ".csv")


def hoy_ar(override=None):
    if override:
        return datetime.strptime(override, "%Y-%m-%d").date()
    if TZ_AR:
        return datetime.now(TZ_AR).date()
    return date.today()


def clave_norm(s):
    """Dominio -> host registrable en minusculas; nombre de pagina -> texto plano."""
    s = s.strip().strip("*").strip().lower()
    s = re.sub(r"^https?://", "", s)
    host = s.split("/")[0].split("?")[0].strip()
    if host.startswith("www."):
        host = host[4:]
    if "." in host and " " not in host:
        return host
    return re.sub(r"\s+", " ", s)


RE_DOMINIO = re.compile(r"\b([a-z0-9][a-z0-9-]*(?:\.[a-z0-9-]+)+)\b")


def estado_de_header(header):
    h = header.upper()
    if "DESCARTADAS" in h:
        return "descartada"
    if "PLACEBO" in h:
        return "placebo-seccion"
    if "POTENCIALES" in h:
        return "potencial"
    if "VALIDADA" in h or "INVESTIGADA" in h:
        return "validada"
    if "SIN SHOPIFY" in h:
        return "referencia"
    return "conocida"


PRECEDENCIA = {"placebo": 6, "descartada": 5, "validada": 4,
               "potencial": 3, "referencia": 2, "conocida": 1}
RE_PLACEBO_LINEA = re.compile(r"=\s*la\s+placebo|placebo\s+publica|DESESTIMADA", re.I)


def leer_registro(path):
    """Devuelve ({dominio: estado}, texto_en_minusculas). Estado aproximado."""
    dominios = {}
    try:
        with open(path, encoding="utf-8") as f:
            texto = f.read()
    except OSError:
        return {}, ""
    estado_actual = "conocida"
    lineas = texto.splitlines()
    for linea in lineas:
        if linea.startswith("## "):
            estado_actual = estado_de_header(linea)
            continue
        for cand in RE_DOMINIO.findall(linea.lower()):
            if cand.endswith(NO_DOMINIO) or cand.count(".") == 0:
                continue
            estado = estado_actual
            if estado == "placebo-seccion":
                estado = "placebo" if RE_PLACEBO_LINEA.search(linea) else "conocida"
            d = clave_norm(cand)
            if PRECEDENCIA.get(estado, 0) > PRECEDENCIA.get(dominios.get(d, ""), 0):
                dominios[d] = estado
    # Override global: una linea tipo "ejemplo -> DESESTIMADA ... (placebo activa)"
    for linea in lineas:
        if RE_PLACEBO_LINEA.search(linea):
            for d in list(dominios):
                etiqueta = d.split(".")[0]
                if len(etiqueta) >= 6 and etiqueta in linea.lower():
                    dominios[d] = "placebo"
    return dominios, texto.lower()


RE_LEDGER = re.compile(r"^\[ledger\]\s+(.*)$")


def leer_ledger(carpeta):
    """Lineas [ledger] de los dossiers previos (no mira subcarpetas como seco/).
    Devuelve {clave: entrada mas reciente} indexado por dominio y por pagina."""
    entradas = {}
    for archivo in sorted(glob.glob(os.path.join(carpeta, "*-dossier.md"))):
        try:
            with open(archivo, encoding="utf-8") as f:
                contenido = f.read()
        except OSError:
            continue
        for linea in contenido.splitlines():
            m = RE_LEDGER.match(linea.strip())
            if not m:
                continue
            campos = {}
            try:
                for par in shlex.split(m.group(1)):
                    if "=" in par:
                        k, v = par.split("=", 1)
                        campos[k] = v
            except ValueError:
                continue
            if "veredicto" not in campos or "fecha" not in campos:
                continue
            try:
                campos["_fecha"] = datetime.strptime(campos["fecha"], "%Y-%m-%d").date()
            except ValueError:
                continue
            for k in ("dominio", "pagina"):
                if campos.get(k):
                    clave = clave_norm(campos[k])
                    previa = entradas.get(clave)
                    if previa is None or campos["_fecha"] >= previa["_fecha"]:
                        entradas[clave] = campos
    return entradas


def veredicto_de(clave, registro, texto_registro, ledger, hoy):
    """Devuelve (VEREDICTO, motivo)."""
    clave = clave_norm(clave)

    # 1. Registro canonico: descartada/placebo bloquean para siempre.
    estado_reg = registro.get(clave)
    if estado_reg in ("descartada", "placebo"):
        return "BLOQUEADA", "registro: %s (permanente, lo levanta solo el dueño del cerebro)" % estado_reg

    # 2. Ledger de dossiers previos: ventanas por veredicto.
    entrada = ledger.get(clave)
    if entrada:
        dias = (hoy - entrada["_fecha"]).days
        v = entrada["veredicto"].upper()
        if v == "NO":
            if dias < VENTANA_NO:
                return "BLOQUEADA", "no %s (faltan %d dias para reevaluar)" % (
                    entrada["fecha"], VENTANA_NO - dias)
            return "LIBRE", "no %s con ventana de %d dias vencida: reevaluable" % (
                entrada["fecha"], VENTANA_NO)
        if v == "DUDOSA":
            if dias < VENTANA_DUDOSA:
                return "EN-COLA", "dudosa %s (dia %d/%d)" % (
                    entrada["fecha"], dias, VENTANA_DUDOSA)
            return "RECONSIDERAR", ("dudosa %s con 14+ dias: vuelve como candidata "
                                    "SOLO si la senal crecio fuerte") % entrada["fecha"]
        if v == "GO":
            if dias < VENTANA_GO:
                return "EN-COLA", "go %s sin elegir (dia %d/%d)" % (
                    entrada["fecha"], dias, VENTANA_GO)
            return "CONOCIDA", "go %s sin elegir, ya fuera de cola (esta en el ledger)" % (
                entrada["fecha"])

    # 3. Registro canonico: el resto de los estados = conocida.
    if estado_reg:
        return "CONOCIDA", "registro: %s" % estado_reg

    # 4. Fallback: la clave (o su primera etiqueta) aparece en el texto del
    # registro aunque no como dominio completo (ej. "nombredetienda ->
    # PROMOVIDA A VALIDADA" no lleva TLD).
    etiqueta = clave.split(".")[0]
    if len(etiqueta) >= 6 and etiqueta in texto_registro:
        return "CONOCIDA", "figura en el texto del registro (%s)" % etiqueta

    return "LIBRE", "nunca vista"


def cargar(args):
    registro, texto = leer_registro(args.registro)
    ledger = leer_ledger(args.dossiers)
    return registro, texto, ledger, hoy_ar(args.hoy)


def cmd_estado(args):
    registro, texto, ledger, hoy = cargar(args)
    v, motivo = veredicto_de(args.clave, registro, texto, ledger, hoy)
    print("%s\t%s\t%s" % (v, clave_norm(args.clave), motivo))


def cmd_filtrar(args):
    registro, texto, ledger, hoy = cargar(args)
    for linea in sys.stdin:
        clave = linea.strip()
        if not clave:
            continue
        v, motivo = veredicto_de(clave, registro, texto, ledger, hoy)
        print("%s\t%s\t%s" % (v, clave_norm(clave), motivo))


def cmd_cola(args):
    """GO <7d y DUDOSA <14d vigentes: la seccion 'En cola' del dossier."""
    _, _, ledger, hoy = cargar(args)
    vistos = set()
    filas = []
    for clave, e in sorted(ledger.items(), key=lambda kv: kv[1]["_fecha"], reverse=True):
        ident = e.get("dominio") or e.get("pagina") or clave
        if ident in vistos:
            continue
        dias = (hoy - e["_fecha"]).days
        v = e["veredicto"].upper()
        if v == "GO" and dias < VENTANA_GO:
            filas.append("- %s — GO %s, sin elegir (dia %d/%d)" % (
                ident, e["fecha"], dias, VENTANA_GO))
        elif v == "DUDOSA" and dias < VENTANA_DUDOSA:
            filas.append("- %s — DUDOSA %s (dia %d/%d)" % (
                ident, e["fecha"], dias, VENTANA_DUDOSA))
        vistos.add(ident)
    print("\n".join(filas) if filas else "(vacia)")


def cmd_listar(args):
    registro, _, ledger, hoy = cargar(args)
    for d, estado in sorted(registro.items()):
        print("registro\t%s\t%s\t-" % (d, estado))
    for clave, e in sorted(ledger.items()):
        print("ledger\t%s\t%s\t%s" % (clave, e["veredicto"].lower(), e["fecha"]))


EJEMPLOS_SECO = [
    # (clave, dias, ads, anunciantes, chequeo simulado)
    ("recetas-ejemplo.example", 97, 42, 3, None),           # conocida (si figura en tu registro)
    ("descartada-ejemplo.example", 30, 12, 1, None),        # bloqueada (si figura como descartada)
    ("placebo-ejemplo.example", 20, 8, 1, None),            # bloqueada (si figura como placebo)
    ("guia-canva-emprender.example", 47, 21, 3,
     ("GO", 8, "entregable simple, landing directa, regla de 3 cumplida",
      "angulo emprender ya ocupado en ES: diferenciar el hook")),
    ("plantillas-finanzas-familia.example", 25, 9, 2,
     ("DUDOSA", 6, "pasa las asesinas pero flojea en volumen ES (pregunta 7)",
      "solo 2 anunciantes: la regla de 3 no cierra todavia")),
    ("metodo-ingles-30-dias.example", 60, 30, 4,
     ("NO", 3, "asesina 2: depende de la cara del profesor, VSL de 40 min",
      "no replicable sin ser el; fuera por tres meses")),
]


def cmd_seco(args):
    registro, texto, ledger, hoy = cargar(args)
    f = hoy.isoformat()
    bloqueadas, conocidas, candidatas = [], [], []
    for clave, dias, ads, anun, chequeo in EJEMPLOS_SECO:
        v, motivo = veredicto_de(clave, registro, texto, ledger, hoy)
        if v == "BLOQUEADA":
            bloqueadas.append("%s (%s)" % (clave, motivo))
        elif v in ("CONOCIDA", "EN-COLA"):
            conocidas.append("%s — %s (%s)" % (clave, v, motivo))
        elif chequeo:
            candidatas.append((clave, dias, ads, anun) + chequeo)

    orden = sorted(candidatas, key=lambda c: c[5], reverse=True)
    lineas_cand, ledger_out, propuestas = [], [], []
    estado_por_veredicto = {"GO": ("potencial", "referencia-estructura"),
                            "DUDOSA": ("pendiente", "referencia-estructura"),
                            "NO": ("descartada", "anti-patron")}
    for i, (clave, dias, ads, anun, verd, repl, porque, riesgo) in enumerate(orden, 1):
        lineas_cand.append(
            "%d. **%s** — %s — repl %d/10\n"
            "   %s · %dd activos · %d ads · %d anunciantes\n"
            "   Por que: %s. Riesgo: %s." % (
                i, clave.split(".")[0].replace("-", " "), verd, repl,
                clave, dias, ads, anun, porque, riesgo))
        ledger_out.append(
            "[ledger] dominio=%s veredicto=%s fecha=%s dias=%d ads=%d anunciantes=%d repl=%d"
            % (clave, verd, f, dias, ads, anun, repl))
        est, rol = estado_por_veredicto[verd]
        propuestas.append(
            "- **%s** — estado: %s · rol: %s · %s loop diario: %s repl %d/10 "
            "(%dd, %d ads, %d anunciantes). %s" % (
                clave, est, rol, f, verd, repl, dias, ads, anun, porque))

    # la misma cola que veria una corrida real
    salida_cola = []
    vistos = set()
    for clave, e in sorted(ledger.items(), key=lambda kv: kv[1]["_fecha"], reverse=True):
        ident = e.get("dominio") or e.get("pagina") or clave
        if ident in vistos:
            continue
        dias = (hoy - e["_fecha"]).days
        v = e["veredicto"].upper()
        if v == "GO" and dias < VENTANA_GO:
            salida_cola.append("- %s — GO %s, sin elegir (dia %d/%d)" % (ident, e["fecha"], dias, VENTANA_GO))
        elif v == "DUDOSA" and dias < VENTANA_DUDOSA:
            salida_cola.append("- %s — DUDOSA %s (dia %d/%d)" % (ident, e["fecha"], dias, VENTANA_DUDOSA))
        vistos.add(ident)

    doc = """# Ofertas — %s (CORRIDA EN SECO)

VEREDICTO: [ok] %d candidatas nuevas (corrida en seco: datos de ejemplo, la Biblioteca NO fue consultada)

## Candidatas de hoy (por replicabilidad)

%s

## En cola (mostradas antes, siguen vivas)
%s

## Movimientos de conocidas
%s

## Bitacora
- barrido [seco] simulado con %d candidatas de ejemplo (0 busquedas reales a la Biblioteca)
- escala [ok] %d pasaron el corte de 14 dias (simulado)
- descarte VSL/dificiles [ok] 0 fuera (simulado)
- dedup [ok] %d bloqueadas: %s
- chequeo liviano [seco] %d corridas -> %s

## Ledger (no tocar: lo leen las proximas corridas para no repetirse)
%s

## Para el registro (propuestas — las integra /orden; este dossier NO toca el vault)
Instruccion para /orden: releer landings-ganadoras.md JUSTO antes de tocarlo,
agregar SOLO estos bloques fechados al final de la seccion que corresponda,
jamas reescribir lo que ya esta. Un NO no se reevalua por 90 dias.

%s
""" % (
        f, len(orden),
        "\n\n".join(lineas_cand) if lineas_cand else "(ninguna)",
        "\n".join(salida_cola) if salida_cola else "(vacia)",
        "\n".join("- " + c for c in conocidas) if conocidas else "(sin cambios)",
        len(EJEMPLOS_SECO), len(EJEMPLOS_SECO),
        len(bloqueadas), "; ".join(bloqueadas) if bloqueadas else "-",
        len(orden),
        ", ".join("%d %s" % (sum(1 for c in orden if c[4] == v), v)
                  for v in ("GO", "DUDOSA", "NO") if any(c[4] == v for c in orden)),
        "\n".join(ledger_out) if ledger_out else "(vacio)",
        "\n".join(propuestas) if propuestas else "(ninguna)")

    os.makedirs(os.path.dirname(args.salida), exist_ok=True)
    with open(args.salida, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("dossier en seco escrito: %s" % args.salida)


def main():
    p = argparse.ArgumentParser(description="memoria de dedup del loop de ofertas")
    p.add_argument("--registro", default=REGISTRO_DEFAULT)
    p.add_argument("--dossiers", default=DOSSIERS_DEFAULT)
    p.add_argument("--hoy", default=None, help="YYYY-MM-DD (solo pruebas)")
    sub = p.add_subparsers(dest="cmd", required=True)
    pe = sub.add_parser("estado")
    pe.add_argument("clave")
    sub.add_parser("filtrar")
    sub.add_parser("cola")
    sub.add_parser("listar")
    ps = sub.add_parser("seco")
    ps.add_argument("--salida", required=True)
    args = p.parse_args()
    {"estado": cmd_estado, "filtrar": cmd_filtrar, "cola": cmd_cola,
     "listar": cmd_listar, "seco": cmd_seco}[args.cmd](args)


if __name__ == "__main__":
    main()
