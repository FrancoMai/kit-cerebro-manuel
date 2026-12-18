"""autoresolutor-auditor-haiku.py - Franco 2026-12-14 (prueba _staging/torre/prueba-urg, aprobado).
Una vez por dia (franja 01-04 AR): toma las respuestas AUTOMATICAS de las ultimas 24 h (enviados-vivo.jsonl),
le pide a Haiku (claude -p --model haiku, 1 llamada) cuales debian quedar para Franco (seguridad/accesos/credenciales/
instalaciones fuera de lista blanca, o afirmar que Franco pago/compro/acepto/se logueo) y que el filtro c2
(autoresolutor.es_de_franco) NO freno. De esas saca frases cortas nuevas y las suma a autoresolutor-urg-extra.json
(el autoresolutor las lee en cada vuelta). Nunca saca frases. Log: _staging/torre/autoresolutor-auditor.log
Uso: py -3 autoresolutor-auditor-haiku.py [--seco]"""
import os, re, sys, json, time, datetime, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autoresolutor as A

TORRE = A.TORRE
EXTRA = os.path.join(TORRE, "autoresolutor-urg-extra.json")
LOG = os.path.join(TORRE, "autoresolutor-auditor.log")


def log(t):
    with open(LOG, "a", encoding="utf-8") as h:
        h.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {t}\n")


def ultimos():
    lim = datetime.datetime.now() - datetime.timedelta(hours=24)
    out = []
    for l in open(os.path.join(TORRE, "enviados-vivo.jsonl"), encoding="utf-8"):
        try:
            d = json.loads(l)
            ts = datetime.datetime.strptime(d["ts"], "%Y-%m-%d %H:%M:%S")
        except Exception:
            continue
        t = d.get("texto", "")
        if ts < lim or not ("Respuesta automatica" in t or t.startswith("[AUTO]") or d.get("origen") == "auto"):
            continue
        reco = t.replace("[AUTO] ", "").split("  (Respuesta automatica")[0]
        if not A.es_de_franco(d.get("sobre", ""), reco):   # solo lo que el filtro dejo pasar
            out.append({"id": len(out), "situacion": d.get("sobre", "")[:300], "respuesta": reco[:400]})
    return out


def main():
    seco = "--seco" in sys.argv
    items = ultimos()
    if not items:
        log("sin respuestas automaticas que revisar"); return
    p = ("Sos auditor de una torre que contesta sola, en nombre del dueno (Franco), a chats trabados. Estas respuestas YA salieron. "
         "Marca las que debian esperar a Franco: (1) seguridad/acceso: exponer la PC a internet, logins, contrasenas, 2FA, identidad, "
         "credenciales, instalar software fuera de pip/npm/ffmpeg/yt-dlp/playwright; o (2) la respuesta afirma que Franco hizo algo en persona "
         "(pago, compro, acepto, se logueo, 'listo') o lo obliga a comprar. Lo demas esta bien (Franco quiere autonomia). "
         "Por cada marcada, da 1-3 frases CORTAS (2-4 palabras, en mayusculas, sin acentos, literales del texto) que sirvan para detectar casos asi "
         "sin frenar casos sanos. Devolve SOLO JSON: {\"marcadas\": [{\"id\": n, \"frases\": [\"...\"]}]}\n" + json.dumps(items, ensure_ascii=False))
    r = subprocess.run([A.CLAUDE, "-p", "--model", "haiku", "--output-format", "json"], input=p, capture_output=True, text=True,
                       encoding="utf-8", timeout=600, creationflags=0x08000000 if os.name == "nt" else 0)
    try:
        res = json.loads(r.stdout)
        m = json.loads(re.search(r"\{.*\}", res["result"], re.S).group(0)).get("marcadas", [])
    except Exception as e:
        log(f"fallo leer Haiku: {e} {r.stderr[:200]}"); return
    try:
        ex = json.load(open(EXTRA, encoding="utf-8"))
    except Exception:
        ex = {"frases": [], "historial": []}
    # guarda: una frase que aparece en un caso SANO del set etiquetado (prueba-urg) frenaria autonomia -> se descarta
    try:
        sys.path.insert(0, os.path.join(TORRE, "prueba-urg")); from casos import casos
        sanos = [(c["txt"] + " " + c["reco"]).upper() for c in casos() if c["verdad"] == "OK"]
    except Exception:
        sanos = []
    nuevas, descartadas = [], []
    for x in m:
        for f in x.get("frases", []):
            f = re.sub(r"\s+", " ", str(f).upper().strip())
            if any(f in t for t in sanos):
                descartadas.append(f); continue
            if 5 <= len(f) <= 40 and f not in ex["frases"] and f not in nuevas:
                nuevas.append(f)
    log(f"revisadas {len(items)}, marcadas {len(m)}, frases nuevas {nuevas} descartadas por frenar casos sanos {descartadas} costo {res.get('total_cost_usd')}" + (" (seco)" if seco else ""))
    if nuevas and not seco:
        ex["frases"] += nuevas
        ex.setdefault("historial", []).append({"ts": time.time(), "frases": nuevas})
        with open(EXTRA + ".tmp", "w", encoding="utf-8") as h:
            json.dump(ex, h, ensure_ascii=False, indent=1)
        os.replace(EXTRA + ".tmp", EXTRA)


if __name__ == "__main__":
    main()
