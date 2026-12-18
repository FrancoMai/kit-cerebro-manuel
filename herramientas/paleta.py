#!/usr/bin/env python3
"""
paleta.py — mide la paleta REAL de una pagina desde su render, no desde su CSS.

Por que existe: paso en una operacion real que se leyo el CSS de una landing de
referencia y se concluyo que su color de accion era el oro, porque su variable se llama
--primary. En el render, el boton que cobra es VERDE. El nombre de la variable
no es el rol que cumple en pantalla.

Que hace: fotografia la pagina con ojos.py, convierte a TIFF con sips (nativo
de macOS, sin dependencias), muestrea todos los pixeles, y devuelve los colores
dominantes agrupados por familia de tono, en HSL.

El numero que importa es CUANTAS FAMILIAS DE TONO hay:
  1-2 familias + semanticos  -> paleta disenada
  5+ familias                -> paleta armada por acumulacion

Uso:  paleta.py <url> [--escritorio]
"""
import os
import subprocess, sys, struct, colorsys, os, glob, tempfile
from collections import Counter

OJOS = os.path.expanduser("~/herramientas/ojos.py")

def fotografiar(url, escritorio=False):
    cmd = [OJOS, "foto", "--url", url, "--espera", "12", "--max", "3"]
    if escritorio: cmd.append("--escritorio")
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=300).stdout
    pngs = [l.strip() for l in out.splitlines() if l.strip().endswith(".png")]
    if not pngs: sys.exit("[error] no salio ninguna captura:\n" + out)
    return pngs

def leer_tiff(png):
    # `sips` viene con macOS y no existe en Windows ni en Linux. Se avisa cual
    # es la perdida concreta en vez de devolver una paleta vacia.
    if sys.platform != "darwin":
        sys.exit("[error] la medicion de paleta usa `sips`, que solo existe en macOS.\n"
                 "        En Windows/Linux instala Pillow y convertí el PNG a TIFF\n"
                 "        antes de correr esto, o medí la paleta a mano sobre el render.")
    tif = os.path.join(tempfile.gettempdir(), "paleta_tmp.tiff")
    subprocess.run(["sips", "-s", "format", "tiff", png, "--out", tif],
                   capture_output=True)
    d = open(tif, "rb").read()
    bo = "<" if d[:2] == b"II" else ">"
    off = struct.unpack(bo + "I", d[4:8])[0]
    n = struct.unpack(bo + "H", d[off:off + 2])[0]
    tags = {}
    for i in range(n):
        e = off + 2 + i * 12
        tag, typ, cnt = struct.unpack(bo + "HHI", d[e:e + 8])
        val = struct.unpack(bo + "I", d[e + 8:e + 12])[0]
        if typ == 3 and cnt == 1: val = struct.unpack(bo + "H", d[e + 8:e + 10])[0]
        tags[tag] = (typ, cnt, val)
    W, H, spp = tags[256][2], tags[257][2], tags[277][2]
    so = tags[273]
    offs = [so[2]] if so[1] == 1 else list(struct.unpack(bo + "%dI" % so[1], d[so[2]:so[2] + 4 * so[1]]))
    rps = tags.get(278, (0, 0, H))[2]
    return d, W, H, spp, offs, rps

def muestrear(png, paso=3):
    d, W, H, spp, offs, rps = leer_tiff(png)
    c = Counter()
    for y in range(0, H, paso):
        s, row = y // rps, y % rps
        if s >= len(offs): continue
        base = offs[s] + row * W * spp
        for x in range(0, W, paso):
            b = base + x * spp
            c[(d[b], d[b + 1], d[b + 2])] += 1
    return c

def hsl(rgb):
    r, g, b = [v / 255 for v in rgb]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return round(h * 360), round(s * 100), round(l * 100)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args: sys.exit(__doc__)
    url = args[0]
    esc = "--escritorio" in sys.argv

    total = Counter()
    for png in fotografiar(url, esc):
        total += muestrear(png)
    n = sum(total.values())

    print(f"\n  {url}\n  {n:,} pixeles muestreados\n")
    print("  COLORES DOMINANTES")
    print("  " + "-" * 58)
    # PISO: 0.4% de la pagina. Abajo de eso es antialiasing de los bordes de
    # letra, no paleta. Sin este piso el veredicto cuenta ruido como si fuera
    # una decision de diseno.
    PISO = 0.004
    vistos, filas = [], 0
    for rgb, k in total.most_common(400):
        if filas >= 12: break
        H, S, L = hsl(rgb)
        # agrupar: saltear si ya hay uno casi igual
        if any(abs(H - h2) < 12 and abs(S - s2) < 14 and abs(L - l2) < 9
               for h2, s2, l2, _ in vistos): continue
        cuota = k / n
        vistos.append((H, S, L, cuota)); filas += 1
        marca = "" if cuota >= PISO else "   · ruido"
        print(f"  #{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}  hsl({H:>3} {S:>3}% {L:>3}%)  {cuota*100:>5.1f}%{marca}")

    # familias de tono: solo lo que pasa el piso y no es casi-gris
    fam = Counter()
    for H, S, L, cuota in vistos:
        if S < 8 or cuota < PISO: continue
        fam[round(H / 20) * 20] += 1
    print("\n  FAMILIAS DE TONO:", sorted(fam) or "ninguna (monocromo)")
    q = len(fam)
    veredicto = ("DISENADA — una o dos familias, el resto es luminosidad" if q <= 2
                 else "REVISAR — tres familias; que la tercera sea semantica (accion/error)" if q == 3
                 else f"ARMADA POR ACUMULACION — {q} familias, ninguna manda")
    print(f"  VEREDICTO: {veredicto}\n")
    print("  Regla: los neutros no son grises, son el acento desaturado.")
    print("  Si un gris da saturacion 0%, nadie lo eligio.\n")

if __name__ == "__main__":
    main()
