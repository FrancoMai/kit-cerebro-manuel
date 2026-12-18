#!/usr/bin/env python3
"""sellos.py — sello de auditoria por pieza: lo aprobado y no tocado NO se reaudita.

Uso:
  py -3 sellos.py sellar <oferta> <pieza> <veredicto> [ruta ...] [--ext TEXTO]
      ruta = archivo o carpeta local (huella = hash del contenido).
      --ext = huella de algo publicado (ej. id de version del HTML en Impultienda, hash de curl).
  py -3 sellos.py verificar <oferta>      # VIGENTE / EDITADA (reauditar) / SIN SELLO; exit 1 si hay EDITADA
  py -3 sellos.py ver <oferta>

Archivo: ~/cerebro/_staging/<oferta>/sellos.json
Piezas habituales: ficha, portada, ebook, landing, checkout, upsells, dominio, videos, meta.
Una pieza sellada con APROBAR y no editada despues NO se vuelve a auditar (Franco, 2026-11-17).
"""
import datetime
import hashlib
import json
import os
import sys

BASE = "~/cerebro/_staging/"
PIEZAS = ("ficha", "portada", "ebook", "landing", "checkout", "upsells", "dominio", "videos", "meta")


def hoy():
    tz = datetime.timezone(datetime.timedelta(hours=-3))  # Argentina, sin horario de verano
    return datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M")


def huella(ruta):
    h = hashlib.sha1()
    if os.path.isdir(ruta):
        for r, _, fs in sorted(os.walk(ruta)):
            for f in sorted(fs):
                p = os.path.join(r, f)
                h.update(os.path.relpath(p, ruta).encode())
                try:
                    with open(p, "rb") as fh:
                        for b in iter(lambda: fh.read(1 << 20), b""):
                            h.update(b)
                except OSError:
                    h.update(b"?")
    elif os.path.isfile(ruta):
        with open(ruta, "rb") as fh:
            for b in iter(lambda: fh.read(1 << 20), b""):
                h.update(b)
    else:
        return "no-existe"
    return h.hexdigest()[:16]


def ruta_json(oferta):
    return BASE + oferta + "/sellos.json"


def cargar(oferta):
    try:
        with open(ruta_json(oferta), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def estado(oferta):
    """{pieza: (veredicto, fecha, vigente)}. Vigente = APROBAR y ninguna huella cambio."""
    out = {}
    for pieza, s in cargar(oferta).items():
        ok = str(s.get("veredicto", "")).upper().startswith("APROB")
        for ruta, hh in (s.get("huellas") or {}).items():
            if ruta.startswith("ext:"):
                continue
            if huella(ruta) != hh:
                ok = False
        out[pieza] = (s.get("veredicto"), s.get("fecha"), ok)
    return out


def main(a):
    if len(a) < 2 or a[0] not in ("sellar", "verificar", "ver"):
        print(__doc__)
        return 2
    cmd, oferta = a[0], a[1]
    if not os.path.isdir(BASE + oferta):
        print("no existe _staging/" + oferta)
        return 2
    if cmd == "sellar":
        if len(a) < 4:
            print("falta pieza y veredicto")
            return 2
        pieza, ver = a[2], a[3]
        rest = a[4:]
        hs = {}
        if "--ext" in rest:
            i = rest.index("--ext")
            hs["ext:" + " ".join(rest[i + 1:])] = "externa"
            rest = rest[:i]
        for r in rest:
            ra = os.path.abspath(r)
            if not os.path.exists(ra):
                print("NO EXISTE: %s (corre desde la raiz del cerebro o pasa ruta absoluta)" % r)
                return 2
            hs[ra] = huella(ra)
        d = cargar(oferta)
        d[pieza] = {"veredicto": ver, "fecha": hoy(), "huellas": hs}
        with open(ruta_json(oferta), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        print("sellado: %s | %s | %s" % (pieza, ver, d[pieza]["fecha"]))
        return 0
    est = estado(oferta)
    mal = 0
    for p in PIEZAS:
        if p in est:
            v, fch, ok = est[p]
            print("%-9s %-9s %s  %s" % (p, v, fch, "VIGENTE" if ok else "EDITADA o no aprobada: reauditar SOLO esta"))
            mal += 0 if ok else 1
        else:
            print("%-9s SIN SELLO: auditar" % p)
    return 1 if (cmd == "verificar" and mal) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
