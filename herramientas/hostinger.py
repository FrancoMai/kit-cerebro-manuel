#!/usr/bin/env python3
"""hostinger.py — cliente de la API de Hostinger (biblioteca estandar, cero dependencias).

QUE RESUELVE
  Ver y operar el hosting del dueño sin entrar al panel con su usuario y sin que
  nadie tipee una contrasenia. El token se guarda en el LLAVERO de macOS, igual
  que el de Meta.

QUE PUEDE Y QUE NO (verificado contra el OpenAPI oficial v1.30.1, 2026-08-12;
                    ampliado el 2026-08-23 tocando los endpoints reales)
  SI:  listar sitios y planes, dominios, zonas DNS, correos, VPS, facturacion.
  SI:  COMPRAR un dominio. Probado comprando un dominio de prueba.
       POST /api/domains/v1/portfolio con {domain, item_id, domain_contacts:
       {owner_id, admin_id, billing_id, tech_id}}. El item_id sale del catalogo
       (GET /api/billing/v1/catalog, categoria DOMAIN; ojo: `price` es el de
       renovacion y `first_period_price` el del alta, los dos en centavos).
       Los contactos salen de GET /api/domains/v1/whois — PUEDE HABER MAS DE UN
       PERFIL y no todos son del dueño: elegi el correcto a mano, no el primero.
       NO HAY PANTALLA DE PAGO: cobra a la tarjeta por defecto
       (GET /api/billing/v1/payment-methods) apenas se llama. Pedile OK antes.
  SI:  chequear disponibilidad sin comprar: POST /api/domains/v1/availability
       con {domain:"sinTld", tlds:["com","pl"]}.
  SI:  ESCRIBIR la zona DNS: PUT /api/dns/v1/zones/<dominio> con
       {zone:[{name,type,ttl,records:[{content}]}], overwrite:true}. Reemplaza
       la zona entera, asi que mandá tambien los registros que querés conservar.
  NO:  subir archivos a hosting compartido — ese endpoint solo existe para el
       producto "agency-hosting" y para builds de Node.js.
  NO:  nada de SSL. La API no tiene UN SOLO endpoint de certificados, asi que
       renovar un Let's Encrypt vencido se hace a mano en hPanel.

  Se dice aca para que nadie vuelva a prometer lo que la API no hace — ni a
  negar lo que si hace. Antes de escribir "la API no permite X", tocá el
  endpoint: un 422 te devuelve el esquema completo sin ejecutar nada.

CREDENCIAL (una sola vez)
  hpanel.hostinger.com/profile/api  ->  Generate token
  Despues:  hostinger.py conectar
  Se pide por pantalla y se guarda en el Llavero. Nunca por argumento: por
  argumento queda en el historial del shell, y dictada a un chat queda en el
  transcript.

USO
  hostinger.py conectar          # guarda el token y comprueba que sirve
  hostinger.py sitios            # que sitios y planes hay
  hostinger.py dominios          # el portafolio de dominios
  hostinger.py dns <dominio>     # la zona DNS
  hostinger.py diagnostico       # que se puede hacer con este plan
"""
import argparse
import getpass
import json
import os
import ssl
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "<URL>"
CUENTA_LLAVERO = "cerebro"
SERVICIO = "hostinger-token"


# ── credencial ────────────────────────────────────────────────────────────
def _del_llavero(obligatorio=True):
    try:
        out = subprocess.run(
            ["security", "find-generic-password", "-a", CUENTA_LLAVERO,
             "-s", SERVICIO, "-w"],
            capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except subprocess.CalledProcessError:
        if not obligatorio:
            return None
        sys.exit("No hay token de Hostinger.\n"
                 "  Sacá uno en hpanel.hostinger.com/profile/api\n"
                 "  y guardalo con:  python3 hostinger.py conectar")


def _al_llavero(valor):
    subprocess.run(["security", "add-generic-password", "-a", CUENTA_LLAVERO,
                    "-s", SERVICIO, "-w", valor, "-U"],
                   check=True, capture_output=True)


# ── transporte ────────────────────────────────────────────────────────────
def pedir(metodo, ruta, params=None, cuerpo=None, token=None):
    """UNICO camino HTTP del archivo. No agregues otro."""
    t = token or _del_llavero()
    url = f"{BASE}{ruta}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    datos = json.dumps(cuerpo).encode() if cuerpo is not None else None
    req = urllib.request.Request(url, data=datos, method=metodo, headers={
        "Authorization": f"Bearer {t}",
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "herramientas-cerebro/1.0",
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            crudo = r.read().decode()
            return json.loads(crudo) if crudo.strip() else {}
    except urllib.error.HTTPError as e:
        detalle = e.read().decode(errors="replace")[:400]
        if e.code == 401:
            sys.exit("401: el token no sirve o venció. Generá otro en\n"
                     "     hpanel.hostinger.com/profile/api y corré: hostinger.py conectar")
        if e.code == 403:
            sys.exit(f"403: el token no tiene permiso para eso.\n{detalle}")
        if e.code == 404:
            raise RuntimeError(f"404: no existe {ruta}")
        raise RuntimeError(f"HTTP {e.code}: {detalle}")
    except urllib.error.URLError as e:
        sys.exit(f"No se pudo conectar con Hostinger: {e.reason}")


# ── comandos ──────────────────────────────────────────────────────────────
def cmd_conectar(a):
    print("\n  Guardando la llave de Hostinger en el Llavero.\n")
    token = getpass.getpass("  Token de la API (no se ve mientras pegás): ").strip()
    if not token:
        sys.exit("  [error] No pegaste nada.")
    if len(token) < 20:
        sys.exit(f"  [error] Eso tiene {len(token)} caracteres; los tokens son largos.\n"
                 "          ¿Copiaste el token completo?")

    print("\n  1/3 · probando el token contra la API…")
    try:
        r = pedir("GET", "/api/hosting/v1/websites", token=token)
    except RuntimeError as e:
        sys.exit(f"      [error] {e}")
    sitios = r if isinstance(r, list) else r.get("data", [])
    print(f"      [ok] responde · {len(sitios)} sitio(s) en la cuenta")

    print("  2/3 · guardando en el Llavero…")
    _al_llavero(token)
    guardado = _del_llavero(obligatorio=False)
    if guardado != token:
        sys.exit("      [error] El Llavero no devolvió lo mismo que se guardó.")

    print("  3/3 · releyendo del Llavero y probando otra vez…")
    r2 = pedir("GET", "/api/hosting/v1/websites")
    print("      [ok] el token guardado responde\n")
    print("  LISTO. Ya no hace falta pegar el token nunca más.\n")
    _mostrar_sitios(sitios)


def _mostrar_sitios(sitios):
    if not sitios:
        print("  (la cuenta no devolvió sitios en este endpoint)\n")
        return
    print("  Tus sitios:")
    for s in sitios[:20]:
        if not isinstance(s, dict):
            print(f"    {s}")
            continue
        dom = s.get("domain") or s.get("name") or "?"
        est = s.get("status") or s.get("state") or ""
        plan = s.get("plan") or s.get("type") or ""
        print(f"    {dom:<34} {est:<12} {plan}")
    print()


def cmd_sitios(a):
    r = pedir("GET", "/api/hosting/v1/websites")
    sitios = r if isinstance(r, list) else r.get("data", [])
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    _mostrar_sitios(sitios)


def cmd_dominios(a):
    r = pedir("GET", "/api/domains/v1/portfolio")
    doms = r if isinstance(r, list) else r.get("data", [])
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    print(f"\n  {len(doms)} dominio(s):")
    for d in doms:
        if not isinstance(d, dict):
            print(f"    {d}")
            continue
        print(f"    {str(d.get('domain','?')):<34} {str(d.get('status','')):<14} "
              f"vence {d.get('expires_at') or d.get('expire_date') or '?'}")
    print()


def cmd_dns(a):
    r = pedir("GET", f"/api/dns/v1/zones/{a.dominio}")
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    regs = r if isinstance(r, list) else r.get("data", [])
    print(f"\n  Zona DNS de {a.dominio}:")
    for x in regs[:40]:
        if isinstance(x, dict):
            print(f"    {str(x.get('type','')):<8} {str(x.get('name','')):<26} "
                  f"{str(x.get('records') or x.get('content') or '')[:60]}")
    print()


def cmd_diagnostico(a):
    """Que se puede hacer REALMENTE con esta cuenta. Sin suponer nada."""
    print("\n  QUÉ PERMITE ESTA CUENTA\n")
    pruebas = [
        ("sitios de hosting", "GET", "/api/hosting/v1/websites"),
        ("portafolio de dominios", "GET", "/api/domains/v1/portfolio"),
        ("agency-hosting (permite subir archivos)", "GET", "/api/agency-hosting/v1/domains"),
        ("VPS", "GET", "/api/vps/v1/virtual-machines"),
    ]
    for nombre, metodo, ruta in pruebas:
        try:
            r = pedir(metodo, ruta)
            n = len(r if isinstance(r, list) else r.get("data", []))
            print(f"  [ok]   {nombre:<42} {n} elemento(s)")
        except RuntimeError as e:
            print(f"  [no]   {nombre:<42} {str(e)[:60]}")
    print("\n  RECORDATORIO (verificado en el OpenAPI oficial):")
    print("   · NO hay endpoints de SSL: renovar el certificado es a mano en hPanel.")
    print("   · Subir archivos SOLO existe para agency-hosting y builds de Node.js.\n")


def main():
    ap = argparse.ArgumentParser(description="Cliente de la API de Hostinger.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("conectar", help="guarda el token en el Llavero (una vez)")
    c.set_defaults(func=cmd_conectar)

    s = sub.add_parser("sitios", help="lista los sitios de la cuenta")
    s.set_defaults(func=cmd_sitios)

    d = sub.add_parser("dominios", help="lista el portafolio de dominios")
    d.set_defaults(func=cmd_dominios)

    z = sub.add_parser("dns", help="muestra la zona DNS de un dominio")
    z.add_argument("dominio")
    z.set_defaults(func=cmd_dns)

    g = sub.add_parser("diagnostico", help="qué permite realmente esta cuenta")
    g.set_defaults(func=cmd_diagnostico)

    for x in (s, d, z):
        x.add_argument("--json", action="store_true", help="salida cruda")
    c.set_defaults(json=False)
    g.set_defaults(json=False)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
