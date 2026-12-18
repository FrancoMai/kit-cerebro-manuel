#!/usr/bin/env python3
"""hook-ruteo-pedido.py — UserPromptSubmit.

POR QUE EXISTE
  Claude no tiene que acordarse de que skill o que lecciones aplican. El hook
  mira el pedido, y si toca un area conocida, le pone en el contexto la skill
  correspondiente y solo las lineas de senal del INDEX de lecciones que matchean.
  Costo: unas pocas lineas, y solo cuando hay coincidencia. Sin coincidencia, calla.

QUE NO HACE
  No lee notas completas ni carpetas. No escribe nada. No bloquea nada.
  Ante cualquier error, calla (un hook que falla no puede frenar el chat).
"""
import json
import os
import re
import sys
import unicodedata

B = os.path.expanduser("~/cerebro")
INDEX = os.path.join(B, "04-lecciones", "INDEX.md")
MAX_LINEAS = 4
MAX_CHARS = 220

# Tema -> (palabras que lo disparan, skill sugerida, area del INDEX, terminos extra)
TEMAS = [
    ("creativos", ["creativo", "creativos", "tanda", "anuncio", "anuncios"],
     "creativos", "meta-ads", ["creativo", "anuncio", "video"]),
    ("video", ["video", "videos", "clip", "clips", "subtitulo", "subtitulos", "voz", "musica"],
     "anuncios-video", "meta-ads", ["video", "subtitulo", "voz", "clip"]),
    ("landing", ["landing", "tienda", "checkout", "impultienda", "portada"],
     "evaluar-landing", "ofertas", ["landing", "tienda", "checkout", "portada"]),
    ("bump", ["bump", "bumps", "pre-compra", "precompra", "order bump"],
     "pricing", "ofertas", ["bump", "precio", "upsell"]),
    ("oferta", ["oferta", "upsell", "upsells", "bonus", "bono", "promesa"],
     "oferta-completa", "ofertas", ["oferta", "promesa", "upsell"]),
    ("precio", ["precio", "precios", "cobrar", "tachado", "multidivisa"],
     "pricing", "ofertas", ["precio", "tachado", "multidivisa"]),
    ("ebook", ["ebook", "libro", "pdf", "guia"],
     "ebook-apimart", "ofertas", ["ebook", "pdf", "libro"]),
    ("meta", ["meta", "campana", "campanas", "presupuesto", "conjunto", "pixel", "cuenta", "cuentas"],
     "meta-ads", "meta-ads", ["campana", "conjunto", "pixel", "presupuesto", "cuenta", "meta"]),
    ("jurado", ["jurado", "veredicto"],
     "jurado-anuncios", "meta-ads", ["jurado", "veredicto"]),
    ("investigacion", ["investigar", "investigacion", "nicho", "mercado", "avatar"],
     "investigar-mercado", "ofertas", ["investig", "mercado", "avatar"]),
    ("lanzamiento", ["lanza", "lanzar", "lanzamiento", "lanzo"],
     "lanzar-oferta", "productos-digitales", ["lanz", "orden"]),
    ("contracargo", ["contracargo", "contracargos", "reembolso", "disputa"],
     None, "productos-digitales", ["contracargo", "reembolso"]),
]


def normalizar(texto: str) -> str:
    t = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def senales(terminos: list) -> list:
    """Vinetas del INDEX cuya senal en negrita matchea algun termino."""
    if not os.path.isfile(INDEX):
        return []
    out = []
    for linea in open(INDEX, encoding="utf-8", errors="ignore").read().splitlines():
        if not linea.startswith("- **"):
            continue
        m = re.match(r"- \*\*(.+?)\*\*", linea)
        if not m:
            continue
        senal = normalizar(m.group(1))
        if any(t in senal for t in terminos):
            texto = re.sub(r"\s+", " ", linea).strip()
            out.append(texto[:MAX_CHARS])
        if len(out) >= MAX_LINEAS:
            break
    return out


def main() -> int:
    try:
        prompt = json.loads(sys.stdin.buffer.read().decode("utf-8-sig")).get("prompt", "")
    except Exception:
        return 0
    if not prompt or prompt.startswith("/"):
        return 0
    palabras = set(re.findall(r"[a-z0-9]+", normalizar(prompt)))

    temas_hit = []
    for nombre, disparadores, skill, area, terminos in TEMAS:
        if palabras & set(normalizar(d) for d in disparadores):
            temas_hit.append((nombre, skill, terminos))
    if not temas_hit:
        return 0

    lineas = ["[ruteo] Pedido en area conocida. Antes de actuar, usa esto (ya filtrado):"]
    skills = []
    for nombre, skill, terminos in temas_hit:
        if skill and skill not in skills:
            skills.append(skill)
    if skills:
        lineas.append("Skill(s) que corresponden: " + ", ".join(skills) + ".")

    vistas = set()
    for nombre, skill, terminos in temas_hit:
        for s in senales(terminos):
            if s not in vistas and len(vistas) < MAX_LINEAS:
                vistas.add(s)
                lineas.append(s)
    if vistas:
        lineas.append("Lecciones con senal parecida; abri la completa solo si matchea. "
                      "Mas detalle: py -3 ~/herramientas/consultar-cerebro.py <palabra>.")
    print("\n".join(lineas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
