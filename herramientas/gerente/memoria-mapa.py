"""memoria-mapa.py - consolida las fichas por tema en el MAPA (lo unico que lee el gerente).
  py -3 memoria-mapa.py grupos     arma _staging/memoria-chats/consolidar/grupo-NN.md (fichas por tema, en orden de fecha)
  py -3 memoria-mapa.py juntar     junta los grupo-NN.json que escriben los consolidadores -> mapa.json + mapa.md"""
import os, sys, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import MEMORIA, leer_json, escribir_json, hora

CON = os.path.join(MEMORIA, "consolidar")
GRANDES = {  # grupo -> temas (el resto va por area)
    "sabiduria-oculta": ["sabiduria-oculta"],
    "cerebro-y-gerente": ["mantenimiento-cerebro", "modo-gerente", "kit-lautaro", "aprendizaje-claude", "telegram", "automatizaciones"],
    "bot-escala-renovacion": ["bot-luca", "renovacion-creativos", "analista-anuncios", "metodo-luca", "ampliacion-idioma"],
    "cuenta-meta-y-anuncios": ["cuenta-meta", "mejoras-ia-anuncios", "config-anuncios-sin-ia", "pixel-por-oferta", "meta-ads-nombres-anuncios", "aprendizaje-meta-ads"],
    "cobro-clientes": ["impul-pay-stripe", "atencion-clientes", "contracargos", "clarity", "postcompra", "upsells-bumps"],
    "pc-finanzas-varios": ["pc-y-herramientas", "app-finanzas-onebalance", "dashboard-finanzas", "mezcla-musical", "omniroute"],
}


def render(f, ses):
    i = ses.get(f["sid"], {})
    L = [f"### {f['sid'][:8]} | {i.get('inicio','')[:10]} a {i.get('fin','')[:10]} | tema {f['tema']} | {f.get('mercado','')} | terminado: {f['terminado']} | {i.get('titulo','')[:60]}",
         "RESUMEN: " + f["resumen"]]
    if f["decisiones"]:
        L.append("DECISIONES DE FRANCO:")
        L += [f"- [{d.get('fecha','')}][{d.get('tipo','')}] {d.get('texto','')}" + (f" (porque: {d['porque']})" if d.get("porque") else "") for d in f["decisiones"]]
    L.append("QUEDO: " + f["quedo"])
    if f["pendientes"]:
        L.append("PENDIENTES:"); L += [f"- [{p.get('de','')}] {p.get('texto','')}" for p in f["pendientes"]]
    if f["correcciones"]:
        L.append("CORRECCIONES A CLAUDE:"); L += ["- " + str(c) for c in f["correcciones"]]
    return "\n".join(L)


def grupos():
    ses = leer_json(os.path.join(MEMORIA, "indice.json")).get("sesiones", {})
    fichas = leer_json(os.path.join(MEMORIA, "fichas.json")).get("fichas", {})
    de_tema = {t: g for g, ts in GRANDES.items() for t in ts}
    G = collections.defaultdict(list)
    for f in fichas.values():
        g = de_tema.get(f["tema"])
        if not g:
            g = {"ofertas": "otras-ofertas", "productos-digitales": "otras-ofertas", "meta-ads": "cuenta-meta-y-anuncios",
                 "cerebro-ia": "cerebro-y-gerente", "finanzas": "pc-finanzas-varios"}.get(f["area"], "pc-finanzas-varios")
        G[g].append(f)
    os.makedirs(CON, exist_ok=True)
    # grupos muy grandes se parten por fecha
    final = {}
    for g, fs in G.items():
        fs.sort(key=lambda f: ses.get(f["sid"], {}).get("inicio", ""))
        partes, act, tam = [], [], 0
        for f in fs:
            r = render(f, ses)
            if act and tam + len(r) > 95000:
                partes.append(act); act, tam = [], 0
            act.append(r); tam += len(r)
        if act: partes.append(act)
        for n, p in enumerate(partes, 1):
            final[g + (f"-{n}" if len(partes) > 1 else "")] = p
    for g, p in final.items():
        cuerpo = f"GRUPO {g}: {len(p)} chats, en orden de fecha (lo mas nuevo al final manda sobre lo viejo).\n\n" + "\n\n".join(p)
        open(os.path.join(CON, g + ".md"), "w", encoding="utf8").write(cuerpo)
        print(g, len(p), "chats", len(cuerpo) // 1024, "KB", cuerpo.count("\n") + 1, "lineas")


def juntar():
    M = {"actualizado": hora(), "temas": [], "pendientes": [], "incongruencias": [], "sin_guardar_historico": [], "espera_de_franco": [], "patrones": []}
    malos = []
    for p in sorted(glob.glob(os.path.join(CON, "*.json"))):
        try:
            o = json.load(open(p, encoding="utf8"))
        except Exception as e:
            malos.append(os.path.basename(p) + ": " + str(e)[:80]); continue
        for k in ("temas", "pendientes", "incongruencias", "sin_guardar_historico", "espera_de_franco", "patrones"):
            for x in o.get(k, []):
                if isinstance(x, dict): x["grupo"] = os.path.basename(p)[:-5]
                M[k].append(x)
    escribir_json(os.path.join(MEMORIA, "mapa-crudo.json"), M)
    cur = leer_json(os.path.join(MEMORIA, "mapa-curado.json"))
    if cur.get("temas"):          # el mapa que se usa es el CURADO (sin repetidos, priorizado); el crudo queda de respaldo
        cur["actualizado"] = M["actualizado"]; M = {**{k: [] for k in M if isinstance(M[k], list)}, **cur}
    escribir_json(os.path.join(MEMORIA, "mapa.json"), M)
    L = [f"# Mapa de la memoria de chats ({M['actualizado']})", "",
         "Lo arma memoria-mapa.py con las fichas de TODOS los chats. Es lo unico que lee el gerente; el detalle esta en fichas.json.", ""]
    L.append("## Temas (estado actual)")
    for t in M["temas"]:
        L.append(f"- **{t.get('tema','')}**: {t.get('estado','')}")
        for d in t.get("decisiones_vigentes", [])[:12]: L.append(f"  - {d}")
    for tit, k, fmt in (("Espera de Franco", "espera_de_franco", lambda x: f"- [{x.get('tema','')}] {x.get('texto','')}"),
                        ("Pendientes abiertos", "pendientes", lambda x: f"- [{x.get('tema','')}] ({x.get('de','')}, desde {x.get('desde','')}) {x.get('texto','')}"),
                        ("Incongruencias", "incongruencias", lambda x: f"- [{x.get('tema','')}] {x.get('texto','')} -> manda: {x.get('manda','')} ({x.get('resuelve','')})"),
                        ("Dicho por Franco y no encontrado en el cerebro", "sin_guardar_historico", lambda x: f"- [{x.get('fecha','')}] {x.get('texto','')} (donde deberia ir: {x.get('donde','')})"),
                        ("Como decide Franco (patrones)", "patrones", lambda x: f"- {x.get('texto','') if isinstance(x, dict) else x}")):
        L += ["", f"## {tit} ({len(M[k])})"] + [fmt(x) for x in M[k]]
    open(os.path.join(MEMORIA, "mapa.md"), "w", encoding="utf8").write("\n".join(L))
    print({k: len(v) for k, v in M.items() if isinstance(v, list)}, "malos:", malos)


if __name__ == "__main__":
    {"grupos": grupos, "juntar": juntar}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: print(__doc__))()
