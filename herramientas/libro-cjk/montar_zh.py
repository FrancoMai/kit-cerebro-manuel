"""Monta el PDF zh-TW: tapa el texto ingles de cada bloque y escribe zh/<vol>_<pag>.json con insert_htmlbox (corta bien CJK).
Uso: py -3 montar_zh.py [salida.pdf] [vol:pag,...]"""
import pymupdf, json, os, sys, html
from traducir import B, LIB
SAL = sys.argv[1] if len(sys.argv) > 1 else r"~\cerebro\_staging\oferta-sabiduria-oculta-tw\entregable\隱藏的智慧_I_II.pdf"
SOLO = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
ARCH = pymupdf.Archive(r"C:\Windows\Fonts")
CSS = "@font-face{font-family:jh;src:url(msjh.ttc);} @font-face{font-family:jhb;src:url(msjhbd.ttc);} *{margin:0;padding:0;line-height:1.25;}"
def hexc(c): return "#%06x" % c
def pagina(p, en, zh, falt):
    if not en: return
    if zh is None: falt.append(1); return
    for b in en:
        for lr in b["lines"]: p.add_redact_annot(pymupdf.Rect(lr), fill=False)
    p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    for b, t in zip(en, zh):
        r = pymupdf.Rect(b["bbox"]); r = pymupdf.Rect(r.x0 - 1, r.y0 - 1, r.x1 + 2, r.y1 + max(2, b["size"] * 0.5))
        fam = "jhb" if ("bold" in b["font"].lower() or "black" in b["font"].lower()) else "jh"
        al = "center" if b["align"] == 1 else "left"
        h = f'<div style="font-family:{fam};font-size:{b["size"]*0.95:.1f}px;color:{hexc(b["color"])};text-align:{al}">{html.escape(t)}</div>'
        p.insert_htmlbox(r, h, css=CSS, archive=ARCH, scale_low=0)
out = pymupdf.open(); falt = []
for vol, t in LIB.items():
    d = pymupdf.open(os.path.join(B, t))
    for i, p in enumerate(d):
        if SOLO and f"{vol}:{i}" not in SOLO: continue
        en = json.load(open(f"en/{vol}_{i:03d}.json", encoding="utf8"))
        f = f"zh/{vol}_{i:03d}.json"
        zh = json.load(open(f, encoding="utf8")) if os.path.exists(f) else None
        if zh is not None and len(zh) != len(en): print("LARGO", vol, i); zh = None
        pagina(p, en, zh, falt)
    if SOLO:
        for i in range(len(d)):
            if f"{vol}:{i}" in SOLO: out.insert_pdf(d, from_page=i, to_page=i)
    else: out.insert_pdf(d)
out.set_metadata({"title": "隱藏的智慧 I & II：通往新人類的鑰匙"})
out.subset_fonts(); out.rewrite_images(dpi_threshold=140, dpi_target=130, quality=70)
os.makedirs(os.path.dirname(os.path.abspath(SAL)), exist_ok=True); out.save(SAL, garbage=4, deflate=True)
print("paginas", len(out), "sin traducir", len(falt), "MB", round(os.path.getsize(SAL) / 1e6, 1))
