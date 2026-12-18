#!/usr/bin/env python3
"""manos.py — las manos de Claude en el navegador. Complementa a ojos.py.

QUE RESUELVE
  ojos.py MIRA. Esto TOCA: corre JavaScript dentro de una pestania del Chrome de
  trabajo, dispara clicks reales del sistema y sube archivos a un <input type=file>.
  Con esto se opera un panel ajeno de punta a punta —Impultienda, hPanel, lo que
  sea— sin que el dueño tenga que hacer los clicks.

POR QUE ASI Y NO DE OTRA FORMA
  · Se apoya en ojos.py: mismo Chrome, mismo perfil, misma sesion ya logueada.
    No duplica el cliente CDP ni el WebSocket. Si ojos.py no anda, esto tampoco.
  · Hay DOS formas de clickear y no son intercambiables:
      - `--expr "boton.click()"`  -> click sintetico de JS. Rapido, pero si el
        control no responde NO SABES si el problema es tuyo o del panel.
      - `clic`                     -> Input.dispatchMouseEvent en las coordenadas
        reales. Es lo que haria un humano. Si con esto tampoco pasa nada Y no sale
        ninguna llamada de red, el boton esta roto del lado de ellos.
    Esa distincion cuesta horas cuando no se tiene. Ver la leccion
    [[2026-07-27-cerebro-ia-el-proxy-miente]], recurrencia 24.
  · `--red` instrumenta fetch y XMLHttpRequest ANTES de que corra nada de la
    pagina, para poder afirmar "no se disparo ninguna llamada".

COMO SE USA
  manos.py js    --url <URL> --expr "<js>"     # abre y ejecuta
  manos.py js    --buscar impultienda --expr "<js>"   # sobre lo ya abierto
  manos.py js    --expr-file plan.js --buscar panel   # para JS largo
  manos.py clic  --buscar panel --texto "Guardar"     # click REAL, no sintetico
  manos.py subir --buscar panel --archivo foto.jpg    # a un input[type=file]
  manos.py limpiar --buscar impultienda               # cierra pestanias del filtro

  Comun a todos: --espera <seg> antes de actuar, --red para trazar la red.

OJO
  · El JS corre en el frame principal. Un iframe de otro origen (una seccion HTML
    de Impultienda, un artifact de claude.ai) NO se toca desde aca: es otro target.
  · Cero credenciales adentro. La sesion la pone el perfil de Chrome de ojos.py.
  · Para que corra sin prompt, agregar al allow de ~/.claude/settings.local.json:
        f"Bash(python3 {os.path.expanduser('~')}/herramientas/manos.py:*)"
"""
import os
import argparse, importlib.util, json, sys, time

_spec = importlib.util.spec_from_file_location("ojos", os.path.expanduser("~/herramientas/ojos.py"))
ojos = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(ojos)

TRAZA_RED = """
window.__red = [];
(function () {
  var of = window.fetch;
  window.fetch = async function () {
    var u = (typeof arguments[0] === 'string') ? arguments[0] : (arguments[0] && arguments[0].url) || '';
    var m = (arguments[1] && arguments[1].method) || 'GET';
    var r = await of.apply(this, arguments);
    try { if (!/_next|\\.js|\\.css|font|\\.png|\\.webp|\\.svg/.test(u)) {
      var t = await r.clone().text();
      window.__red.push({m: m, u: String(u).slice(0, 160), st: r.status, res: t.slice(0, 300)});
    } } catch (e) {}
    return r;
  };
  var ox = XMLHttpRequest.prototype.open, os = XMLHttpRequest.prototype.send;
  XMLHttpRequest.prototype.open = function (m, u) { this.__m = m; this.__u = u; return ox.apply(this, arguments); };
  XMLHttpRequest.prototype.send = function () {
    var yo = this;
    this.addEventListener('load', function () {
      if (!/_next|\\.js|\\.css/.test(yo.__u || ''))
        window.__red.push({m: yo.__m, u: String(yo.__u).slice(0, 160), st: yo.status,
                           res: String(yo.responseText || '').slice(0, 300)});
    });
    return os.apply(this, arguments);
  };
})();
"""


def _sesion(cdp, args, con_red=False):
    """Devuelve (sessionId, targetId_creado). Abre pestania si vino --url."""
    creado = None
    if getattr(args, "url", None):
        creado = cdp.cmd("Target.createTarget", {"url": "about:blank"})["targetId"]
        ses = cdp.cmd("Target.attachToTarget", {"targetId": creado, "flatten": True})["sessionId"]
        cdp.cmd("Page.enable", {}, sesion=ses)
        if con_red:
            cdp.cmd("Page.addScriptToEvaluateOnNewDocument", {"source": TRAZA_RED}, sesion=ses)
        cdp.cmd("Page.navigate", {"url": args.url}, sesion=ses)
        time.sleep(args.espera)
        return ses, creado

    filtro = args.buscar or ""
    elegido = None
    for t in cdp.cmd("Target.getTargets")["targetInfos"]:
        if t["type"] == "page" and ojos._matchea(t, filtro):
            elegido = t
    if not elegido:
        sys.exit(f"no encontre ninguna pestania que matchee «{filtro}». Proba: ojos.py pestanias")
    ses = cdp.cmd("Target.attachToTarget", {"targetId": elegido["targetId"], "flatten": True})["sessionId"]
    if con_red:
        cdp.cmd("Runtime.evaluate", {"expression": TRAZA_RED, "returnByValue": True}, sesion=ses)
    time.sleep(args.espera)
    return ses, None


def _js(cdp, ses, expr, espera=60):
    r = cdp.cmd("Runtime.evaluate",
                {"expression": expr, "returnByValue": True, "awaitPromise": True},
                sesion=ses, espera=espera)
    if "exceptionDetails" in r:
        print("JS ERROR:", json.dumps(r["exceptionDetails"])[:400], file=sys.stderr)
    return r.get("result", {}).get("value")


def _red(cdp, ses):
    try:
        return _js(cdp, ses, "JSON.stringify(window.__red || [])")
    except Exception:
        return "[]"


def cmd_js(cdp, args):
    ses, creado = _sesion(cdp, args, con_red=args.red)
    expr = open(args.expr_file).read() if args.expr_file else args.expr
    v = _js(cdp, ses, expr)
    print(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, indent=1))
    if args.red:
        print("\n--- RED ---\n" + (_red(cdp, ses) or "[]"))
    if args.cerrar and creado:
        cdp.cmd("Target.closeTarget", {"targetId": creado})


def cmd_clic(cdp, args):
    """Click REAL: el unico que distingue «no responde» de «esta roto»."""
    ses, creado = _sesion(cdp, args, con_red=True)
    caja = _js(cdp, ses, """
      (() => { const re = new RegExp(%s);
        const b = [...document.querySelectorAll('button,a,[role=button]')]
                    .filter(x => x.offsetParent).find(x => re.test(x.innerText || ''));
        if (!b) return null;
        b.scrollIntoView({block: 'center'});
        const r = b.getBoundingClientRect();
        return JSON.stringify({x: r.left + r.width / 2, y: r.top + r.height / 2,
                               txt: (b.innerText || '').trim().slice(0, 60)}); })()
    """ % json.dumps(args.texto))
    if not caja:
        sys.exit(f"no encontre nada clickeable que diga «{args.texto}»")
    c = json.loads(caja)
    for tipo in ("mouseMoved", "mousePressed", "mouseReleased"):
        cdp.cmd("Input.dispatchMouseEvent",
                {"type": tipo, "x": c["x"], "y": c["y"], "button": "left", "clickCount": 1}, sesion=ses)
        time.sleep(0.12)
    print(f"click real sobre «{c['txt']}»")
    time.sleep(args.tras)
    llamadas = json.loads(_red(cdp, ses) or "[]")
    print(f"llamadas de red tras el click: {len(llamadas)}")
    for l in llamadas[-6:]:
        print(f"   {l['m']} {l['st']} {l['u']}")
    if not llamadas:
        print("   ⚠ CERO llamadas tras un click confiable → el control esta muerto del lado de ellos.")
    if args.cerrar and creado:
        cdp.cmd("Target.closeTarget", {"targetId": creado})


def cmd_subir(cdp, args):
    ses, creado = _sesion(cdp, args)
    marca = _js(cdp, ses, """
      (() => { const b = [...document.querySelectorAll('button')]
                 .find(x => /Subir|Cambiar|Upload|Seleccion/i.test(x.innerText || ''));
        let n = b, inp = null;
        for (let i = 0; i < 8 && n; i++) { n = n.parentElement; if (!n) break;
          inp = n.querySelector('input[type=file]'); if (inp) break; }
        if (!inp) inp = document.querySelector('input[type=file]');
        if (!inp) return 'no hay input de archivo';
        inp.setAttribute('data-manos', '1'); return 'ok'; })()
    """)
    if marca != "ok":
        sys.exit(marca)
    doc = cdp.cmd("DOM.getDocument", {"depth": -1}, sesion=ses)["root"]["nodeId"]
    nodo = cdp.cmd("DOM.querySelector", {"nodeId": doc, "selector": "input[data-manos='1']"}, sesion=ses)["nodeId"]
    cdp.cmd("DOM.setFileInputFiles", {"files": [args.archivo], "nodeId": nodo}, sesion=ses)
    print(f"subido: {args.archivo}")
    time.sleep(args.tras)
    if args.cerrar and creado:
        cdp.cmd("Target.closeTarget", {"targetId": creado})


def cmd_limpiar(cdp, args):
    n = 0
    for t in cdp.cmd("Target.getTargets")["targetInfos"]:
        if t["type"] == "page" and (args.buscar or "") in t.get("url", ""):
            cdp.cmd("Target.closeTarget", {"targetId": t["targetId"]}); n += 1
    print(f"cerradas: {n}")


def main():
    ap = argparse.ArgumentParser(description="Las manos de Claude en el navegador (necesita ojos.py).")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def comunes(p, tras=False):
        p.add_argument("--url"); p.add_argument("--buscar")
        p.add_argument("--espera", type=float, default=20, help="segundos antes de actuar (20)")
        p.add_argument("--cerrar", action="store_true")
        p.add_argument("--red", action="store_true", help="instrumenta fetch/XHR y muestra las llamadas")
        if tras:
            p.add_argument("--tras", type=float, default=4, help="segundos a esperar despues de actuar (4)")

    j = sub.add_parser("js", help="corre JavaScript en la pestania"); comunes(j)
    j.add_argument("--expr"); j.add_argument("--expr-file", dest="expr_file")

    c = sub.add_parser("clic", help="click REAL del sistema, con traza de red"); comunes(c, tras=True)
    c.add_argument("--texto", required=True, help="regex del texto del boton")

    s = sub.add_parser("subir", help="carga un archivo en un input[type=file]"); comunes(s, tras=True)
    s.add_argument("--archivo", required=True)

    l = sub.add_parser("limpiar", help="cierra pestanias que matcheen el filtro")
    l.add_argument("--buscar", default="")

    a = ap.parse_args()
    if a.cmd == "js" and not (a.expr or a.expr_file):
        ap.error("js necesita --expr o --expr-file")
    if not ojos.vivo():
        sys.exit("Chrome de trabajo apagado. Arrancalo con: ojos.py abrir")
    cdp = ojos.CDP(ojos.http_json("/json/version")["webSocketDebuggerUrl"])
    # ojos.py abre el WebSocket con 30 s de timeout, pensado para leer una pagina.
    # Una automatizacion encadenada (clic -> esperar -> clic -> guardar) tarda mas
    # y el socket cortaba a mitad, con un socket.timeout que parecia un bug del panel.
    try:
        cdp.ws.s.settimeout(240)
    except Exception:
        pass
    try:
        {"js": cmd_js, "clic": cmd_clic, "subir": cmd_subir,
         "limpiar": lambda c_, a_: cmd_limpiar(c_, a_)}[a.cmd](cdp, a)
    finally:
        cdp.cerrar()


if __name__ == "__main__":
    main()
