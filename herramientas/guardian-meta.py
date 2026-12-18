#!/usr/bin/env python3
"""guardian-meta.py — comprueba que meta_ads.py no tenga caminos sin guardas.

POR QUE EXISTE
  En una operación real se perdio una app con `code 200 · API access blocked`,
  no por hacer algo prohibido sino por VELOCIDAD y por REINTENTAR despues de un freno. Todo el
  protocolo de meta_ads.py existe para que eso no pase: enfriamiento en disco,
  espaciado entre procesos, libro contable y parada dura.

  Ese protocolo se cae entero si alguien agrega UNA llamada HTTP que no pase por
  `_pedir`. Paso de verdad: el comando `conectar` nacio con un urlopen
  propio y se salteaba las cuatro guardas.

  Este archivo lo detecta por AST, no por grep: un grep cuenta la palabra
  "urlopen" dentro de un comentario y da falsos positivos, y no ve una llamada
  escrita de otra forma. Deteccion propia y falla CERRADA — lo que no reconoce,
  lo reporta igual.

USO
  python3 ~/herramientas/guardian-meta.py            # 0 = sano, 1 = hay hueco
  python3 ~/herramientas/guardian-meta.py --probar   # se rompe a proposito
"""
import os
import ast
import sys

OBJETIVO = os.path.expanduser("~/herramientas/meta_ads.py")

# Lo que abre una conexion de red. Si aparece fuera de _pedir, hay un bypass.
RED = {"urlopen", "urlretrieve", "request", "get", "post", "Session",
       "HTTPConnection", "HTTPSConnection", "socket", "create_connection"}
MODULOS_RED = {"requests", "httpx", "http", "socket", "urllib3", "aiohttp"}

# La unica funcion autorizada a tocar la red, y las guardas que TIENE que llamar.
PUERTA = "_pedir"
GUARDAS = {"_mirar_enfriamiento", "_esperar_turno", "_anotar"}

# Excepcion UNICA y acotada. `_avisar_al_panel` avisa del freno a una herramienta
# propia desplegada en la nube (POST /api/freno), que no ve este disco. Es
# OPCIONAL y viene apagada. Sin eso, Meta nos frena, el script para y un cron
# remoto sigue llamando — el escenario que en una operación real costo una app.
# No pasa por _pedir A PROPOSITO: no le pega a Meta, no consume cupo y no debe
# quedar en el libro de Meta.
#
# Pero el permiso NO es por nombre de funcion: eso seria una puerta con cartel.
# La condicion dura es que ahi adentro no aparezca el host de Meta. Si alguien
# mete una llamada a graph.facebook.com dentro de esta funcion, el guardian
# tiene que gritar igual.
EXCEPCION = "_avisar_al_panel"
HOST_META = ("graph.facebook.com", "facebook.com", "GRAFO", "API_BASE")


def _funcion_contenedora(arbol, nodo):
    """En que def vive este nodo."""
    for f in ast.walk(arbol):
        if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if any(n is nodo for n in ast.walk(f)):
                return f.name
    return "<nivel de modulo>"


def revisar(ruta):
    fuente = open(ruta, encoding="utf-8").read()
    arbol = ast.parse(fuente)
    fallas = []

    # ── 1 · ninguna llamada de red fuera de la puerta ──────────────────────
    for nodo in ast.walk(arbol):
        if not isinstance(nodo, ast.Call):
            continue
        f = nodo.func
        nombre = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", None)
        if nombre not in RED:
            continue
        # `requests.get(...)` cuenta; `d.get(...)` sobre un dict no.
        if nombre in {"get", "post", "request"}:
            raiz = f
            while isinstance(raiz, ast.Attribute):
                raiz = raiz.value
            if getattr(raiz, "id", "") not in MODULOS_RED:
                continue
        donde = _funcion_contenedora(arbol, nodo)
        if donde == PUERTA:
            continue
        if donde == EXCEPCION:
            # Permitida solo mientras NO le hable a Meta. Se revisa el cuerpo
            # entero de la funcion, no la linea de la llamada.
            cuerpo = next((ast.get_source_segment(fuente, f) or ""
                           for f in ast.walk(arbol)
                           if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef))
                           and f.name == EXCEPCION), "")
            sucias = [h for h in HOST_META if h in cuerpo]
            if not sucias:
                continue
            fallas.append(
                f"linea {nodo.lineno}: `{EXCEPCION}` está exceptuada porque NO "
                f"le pega a Meta, pero ahora menciona {sucias}. La excepción "
                f"queda anulada: o sale de ahí, o pasa por {PUERTA}.")
            continue
        fallas.append(
            f"linea {nodo.lineno}: llamada de red `{nombre}` dentro de "
            f"`{donde}`, que NO es {PUERTA}. Se saltea las guardas.")

    # ── 2 · importar un cliente HTTP de terceros tambien abre la puerta ────
    for nodo in ast.walk(arbol):
        if isinstance(nodo, (ast.Import, ast.ImportFrom)):
            mod = getattr(nodo, "module", None) or ""
            nombres = [a.name for a in nodo.names] + [mod]
            for n in nombres:
                base = (n or "").split(".")[0]
                if base in MODULOS_RED - {"http", "urllib3"}:
                    fallas.append(
                        f"linea {nodo.lineno}: importa `{base}`. El cliente es de "
                        f"biblioteca estandar a proposito: un SDK esconde los "
                        f"headers de limite de Meta, que son el unico aviso.")

    # ── 3 · la puerta tiene que seguir llamando a sus guardas ─────────────
    puerta = next((f for f in ast.walk(arbol)
                   if isinstance(f, ast.FunctionDef) and f.name == PUERTA), None)
    if puerta is None:
        fallas.append(f"NO EXISTE `{PUERTA}`. El archivo cambio de forma: revisalo a mano.")
    else:
        llamadas = {n.func.id for n in ast.walk(puerta)
                    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
        for g in sorted(GUARDAS - llamadas):
            fallas.append(f"`{PUERTA}` ya no llama a `{g}()`. Guarda desactivada.")

    return fallas


def main():
    if "--probar" in sys.argv:
        # Estrenar el guardian: se le da codigo roto a proposito y tiene que gritar.
        import tempfile, os
        roto = '''
import requests
def _pedir(m, r, params=None, cuerpo=None, binario=None, token=None):
    _esperar_turno(1)
    _anotar(m, r, True)
    return urllib.request.urlopen(r)
def atajo():
    return urllib.request.urlopen("https://graph.facebook.com/me")
'''
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
            f.write(roto); tmp = f.name
        fallas = revisar(tmp)
        os.unlink(tmp)
        print("PRUEBA · codigo roto a proposito (bypass + import de terceros +")
        print("         _pedir sin _mirar_enfriamiento). Tiene que gritar 3 veces:\n")
        for x in fallas:
            print("  ·", x)
        ok = len(fallas) >= 3
        print(f"\n{'[ok] el guardian atrapa lo roto' if ok else '[error] NO atrapo todo'}")
        return 0 if ok else 1

    fallas = revisar(OBJETIVO)
    if fallas:
        print(f"[error] {len(fallas)} hueco(s) en {OBJETIVO}:\n")
        for x in fallas:
            print("  ·", x)
        print("\nCada uno es una llamada que puede pegarle a Meta sin enfriamiento,")
        print("sin espaciado y sin quedar anotada. Asi se pierde una app.")
        return 1
    print(f"[ok] {OBJETIVO}")
    print("     un solo camino HTTP (`_pedir`), con enfriamiento + espaciado + libro.")
    print("     sin clientes HTTP de terceros.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
