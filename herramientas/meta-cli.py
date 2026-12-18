#!/usr/bin/env python3
"""meta-cli.py — corre el CLI OFICIAL de Meta con el freno de la casa puesto.

POR QUE EXISTE
  El CLI oficial (`meta`, paquete `meta-ads` de PyPI, Copyright Meta Platforms)
  hace lo suyo bien, pero NO trae ninguna proteccion contra el bloqueo:
  se le buscaron rastros de rate limit, backoff y reintento en el binario y en
  todas sus opciones — cero. Ademas depende de `facebook-business`, el SDK que
  esconde los headers de limite de Meta, que son el unico aviso de que estas por
  comerte un freno.

  En una operación real se perdio una app por VELOCIDAD y por REINTENTAR
  despues de un freno. `meta_ads.py` y el conector MCP ya respetan el mismo freno compartido;
  sin este envoltorio, el CLI seria la unica puerta sin cerradura.

QUE HACE, ANTES DE CADA CORRIDA
  1. Mira el enfriamiento en disco. Si Meta freno por CUALQUIER via, no corre.
  2. Espacia: 1 s si solo lee, 6 s si escribe. Compartido entre procesos.
  3. Anota la llamada en el MISMO libro contable, para que el conteo de Full
     Access y la tasa de error vean las tres puertas.
  4. Le pasa el token desde el Llavero por variable de entorno, nunca por
     argumento (no queda en el historial del shell).

USO
  meta-cli.py ads campaign list
  meta-cli.py ads insights get --date-preset last_7d
  meta-cli.py --cuenta act_123 ads adset list

  Cualquier cosa que acepte `meta` va tal cual detras.
"""
import importlib.util
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
BINARIO = os.path.expanduser("~/.local/bin/meta")

_spec = importlib.util.spec_from_file_location(
    "meta_ads", os.path.join(AQUI, "meta_ads.py"))
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

# Verbos que solo leen. Lo que no este aca se trata como escritura: falla CERRADA.
LEE = {"list", "get", "show", "status", "current", "describe"}


def es_lectura(args):
    return any(a in LEE for a in args)


def main():
    if not os.path.isfile(BINARIO):
        sys.exit(f"[error] No está el CLI oficial en {BINARIO}.\n"
                 "        Instalalo con:  uv tool install meta-ads")

    args = [a for a in sys.argv[1:]]
    cuenta = None
    if "--cuenta" in args:
        i = args.index("--cuenta")
        cuenta = args[i + 1]
        del args[i:i + 2]
    cuenta = cuenta or os.environ.get("META_AD_ACCOUNT")

    if not args:
        sys.exit("Uso: meta-cli.py ads campaign list  ·  cualquier comando de `meta`")

    # ── 1 · el freno compartido ───────────────────────────────────────────
    try:
        m._mirar_enfriamiento()
    except m.Enfriando as e:
        sys.exit(f"[error] FRENO ACTIVO — {e}\n"
                 "        Meta frenó por alguna de las tres puertas. No se llama a\n"
                 "        nada hasta que pase. No reintentes ni cambies de token.")

    # ── 2 · el ritmo, compartido entre procesos ───────────────────────────
    lectura = es_lectura(args)
    m._esperar_turno(m.PAUSA_LECTURA if lectura else m.PAUSA_ESCRITURA)

    # ── 3 · el token, desde el Llavero, por entorno ───────────────────────
    entorno = dict(os.environ)
    entorno["ACCESS_TOKEN"] = m._token()
    if cuenta:
        entorno["AD_ACCOUNT_ID"] = cuenta if cuenta.startswith("act_") else f"act_{cuenta}"

    print(f"  [freno ok] {'lectura' if lectura else 'ESCRITURA'} · "
          f"cuenta {entorno.get('AD_ACCOUNT_ID', '(sin definir)')}\n")

    r = subprocess.run([BINARIO] + args, env=entorno)

    # ── 4 · al libro, con el veredicto real ───────────────────────────────
    m._anotar("GET" if lectura else "POST",
              "cli:" + " ".join(args[:3]),
              r.returncode == 0,
              None if r.returncode == 0 else r.returncode)
    if r.returncode != 0:
        print(f"\n  [aviso] el CLI salió con código {r.returncode}. Anotado en el libro.")
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
