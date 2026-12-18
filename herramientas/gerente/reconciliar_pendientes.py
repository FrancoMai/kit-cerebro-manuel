"""TORRE SIEMPRE AL DIA (Franco 2026-12-14). Sin IA.
Re-verifica cada pendiente ABIERTO de la torre contra su fuente real y lo cierra si ya se resolvio:
- 'donde' apunta a una carpeta/estado.md de _staging: si su ULTIMO 'VEREDICTO-FINAL:' dice LANZADA/LISTO/LISTA
  y es posterior al aviso (mtime del estado.md > creado), se cierra.
- Avisos sobre el plan/tokens de Impultienda: se cierran si el plan ya esta pago (marca en torre/impultienda-plan.json);
  los de clones se cierran: el clon es manual, sin tokens (Franco 14/12 23:03).
- Si la oferta se retomo despues del aviso (seccion '## ' nueva o trabajador working), se cierra: ya no depende de Franco.
- Si la fuente cambio DESPUES del aviso y no esta resuelta, se marca 'fuente_cambio' (la torre avisa: dato viejo).
Cada abierto lleva 'verificado' (hora) para que la torre muestre la edad del dato.
Uso: py -3 reconciliar_pendientes.py  (lo llama tablero.py en cada vuelta del vigilante)."""
import json, os, re, time, glob

CER = os.path.expanduser("~/cerebro")
TORRE = os.path.join(CER, "_staging", "torre")
F = os.path.join(TORRE, "pendientes-chats.json")
PLAN = os.path.join(TORRE, "impultienda-plan.json")
OK = re.compile(r"VEREDICTO-FINAL:\s*(LANZADA|LISTO|LISTA)", re.I)
PLATA_IMPUL = re.compile(r"(plan de impultienda|cobro pendiente|pagar el plan|tokens|almacenamiento|espacio)", re.I)


def hora():
    return time.strftime("%Y-%m-%d %H:%M")


def estado_md(donde):
    if not donde:
        return None
    p = donde.split()[0].strip("`'\"")
    p = p if os.path.isabs(p) else os.path.join(CER, p)
    if os.path.isdir(p):
        p = os.path.join(p, "estado.md")
    if not p.endswith(".md") or not os.path.isfile(p):
        # 14/12: 'donde' puede apuntar a un archivo de una subcarpeta (work/activar.py): se sube hasta el estado.md de la oferta
        d = os.path.dirname(p)
        while d and len(d) > len(CER) and not os.path.isfile(os.path.join(d, "estado.md")):
            d = os.path.dirname(d)
        p = os.path.join(d, "estado.md") if d and os.path.isfile(os.path.join(d, "estado.md")) else p
    return p if os.path.isfile(p) else None


def ultimo_veredicto(txt):
    v = [l for l in txt.splitlines() if "VEREDICTO-FINAL:" in l]
    return v[-1] if v else ""


def main():
    try:
        d = json.load(open(F, encoding="utf-8"))
    except Exception:
        return 0
    plan = {}
    try:
        plan = json.load(open(PLAN, encoding="utf-8"))
    except Exception:
        pass
    n = 0
    ahora = time.time()
    try:
        ag = json.load(open(os.path.join(TORRE, "agentes-vivo.json"), encoding="utf-8"))
        trab = {x.get("name", ""): x.get("state", "") for x in ag.get("agentes", [])}
    except Exception:
        trab = {}
    for p in d.get("pendientes", []):
        if p.get("estado") != "abierto":
            continue
        p["verificado"] = hora()
        try:
            creado = float(p.get("epoch", 0) or 0)   # 14/12: a veces viene como texto
        except Exception:
            creado = 0.0
        que = str(p.get("que", ""))
        f = estado_md(p.get("donde", ""))
        if f:
            txt = open(f, encoding="utf-8", errors="ignore").read()
            mt = os.path.getmtime(f)
            ver = ultimo_veredicto(txt)
            if OK.search(ver) and mt > creado:
                p.update(estado="cerrado", cerrado=hora(), como="auto: la fuente ya dice " + ver.strip()[:120])
                n += 1
                continue
            # 14/12 23:30 (Franco): si despues del aviso la oferta se RETOMO (seccion '## ' nueva tras el ultimo veredicto
            # o su trabajador esta trabajando), ya no depende de Franco: se cierra sola, nunca queda 'puede estar resuelto'.
            lin = txt.splitlines()
            vi = [i for i, l in enumerate(lin) if re.match(r"^VEREDICTO-(FINAL|ANTERIOR)\b", l.strip().lstrip("#* "))]
            retomada = bool(vi) and any(l.startswith("## ") for l in lin[vi[-1] + 1:])
            carpeta = os.path.basename(os.path.dirname(f))
            if mt > creado + 60 and (retomada or trab.get("trab-" + carpeta) == "working"):
                p.update(estado="cerrado", cerrado=hora(), como="auto: la oferta se retomo sola (trabajador %s) y ya no depende de Franco" % (trab.get("trab-" + carpeta) or "relanzado"))
                n += 1
                continue
            p["fuente_cambio"] = time.strftime("%H:%M", time.localtime(mt)) if mt > creado + 60 else ""
        # 14/12 23:03 (Franco): el clon se hace MANUAL (clon-tienda/duplicar_tienda); el boton que cobra tokens no se usa.
        # Todo aviso de comprar tokens de clon / declaracion del clon queda obsoleto y se cierra.
        if re.search(r"token", que + str(p.get("franco", "")), re.I) and re.search(r"clon", que + str(p.get("franco", "")), re.I):
            p.update(estado="cerrado", cerrado=hora(), como="auto: clon manual sin tokens (orden Franco 14/12 23:03); el boton de Impultienda no se usa")
            n += 1
            continue
        if plan.get("pago") and PLATA_IMPUL.search(que) and "impultienda" in que.lower():
            if not re.search(r"(token|clon)", que, re.I):
                p.update(estado="cerrado", cerrado=hora(), como="auto: plan Impultienda %s pago; tokens %s" % (plan.get("plan"), plan.get("tokens")))
                n += 1
            else:   # clon: ya no espera tokens (clon manual); la oferta la sigue su trabajador
                p.update(estado="cerrado", cerrado=hora(), como="auto: plan pago; clon manual sin tokens (orden Franco 14/12 23:03)")
                n += 1
    tmp = F + ".tmp"
    json.dump(d, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, F)
    return n


if __name__ == "__main__":
    print("cerrados:", main())
