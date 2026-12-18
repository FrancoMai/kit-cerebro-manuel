"""cambiar-pov.py - cambia SOLO el texto de la caja negra de arriba (ej. "POV: ...") de videos 9:16 1080x1920.

Uso:
  py -3 ~/herramientas/cambiar-pov.py <plan.json> [--prueba] [--forzar]

plan.json:
  {"salida": "~/cerebro/_staging/<carpeta>/finales",
   "items": [{"video": "C:/.../IN-1.mp4", "texto": "POV: ...", "nombre": "SO-POV2-EN-1"}, ...]}

Que hace por cada item:
  1. Saca el cuadro de 0,5 s y busca la caja negra de arriba (bajo y=150) y el borde de la leyenda blanca de abajo.
  2. Si NO hay caja: avisa "SIN CAJA" y lo saltea (con --forzar usa la caja del item anterior).
  3. Tapa la caja vieja con una caja negra redondeada nueva (Arial Bold 54, 2 lineas balanceadas) y renderiza.
  4. Deja <nombre>.mp4, <nombre>-mini.jpg (miniatura para subir como portada del anuncio) y <nombre>-control.jpg (cuadro para mirar).
--prueba: hace solo el primer item. Mirar el -control.jpg y recien despues correr el lote (regla: generar 1, mirar, recien el lote).
Origen: variaciones POV S/O 2026-11-30 ([[ingenieria-inversa-variaciones-pov-so-2026-11-30]]).
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

F = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 54)
P = 66


def cuadro(video, t, dest):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(t), '-i', video, '-frames:v', '1', dest], check=True)
    return dest


def medir(png):
    a = np.asarray(Image.open(png).convert('RGB')).astype(int)
    H, W = a.shape[:2]
    if W != 1080:
        raise SystemExit(f'{png}: ancho {W}, se espera 1080')
    dark = a.sum(2) < 60
    white = a.min(2) > 235
    y = 150
    while y < H // 2 and dark[y].sum() < 200:
        y += 1
    if y >= H // 2:
        return None
    y0 = y
    while y < H and dark[y].sum() >= 60:
        y += 1
    y1 = y - 1
    if y1 - y0 < 40:
        return None
    cols = np.where(dark[y0 + 10:y1 - 10].sum(0) > (y1 - y0 - 20) * 0.9)[0]
    if len(cols) == 0:
        return None
    yw = y1
    while yw < H - 1 and white[yw].sum() < 300:
        yw += 1
    return dict(x0=int(cols.min()), x1=int(cols.max()), y0=y0, y1=y1, wtop=yw)


def wrap(t, maxw):
    ws = t.split(); best = None
    for k in range(1, len(ws)):
        a, b = ' '.join(ws[:k]), ' '.join(ws[k:])
        if len(ws[k - 1]) <= 1:
            continue
        m = max(F.getlength(a), F.getlength(b))
        if m <= maxw and (best is None or m < best[0]):
            best = (m, [a, b])
    if best:
        return best[1]
    L, cur = [], ''
    for w in ws:
        c = (cur + ' ' + w).strip()
        if F.getlength(c) <= maxw:
            cur = c
        else:
            L.append(cur); cur = w
    L.append(cur)
    return L


def render(video, texto, c, salida, nombre):
    L = wrap(texto, 900)
    w = int(max(max(F.getlength(l) for l in L) + 70, c['x1'] - c['x0'] + 18)); w = min(w, 1060)
    h = int(max(P * len(L) + 44, c['y1'] - c['y0'] + 18))
    bottom = min(c['wtop'] - 8, c['y1'] + 9)
    y = bottom - h; x = int(540 - w / 2)
    x = min(x, c['x0'] - 9); w = max(w, (c['x1'] + 9) - x); x = max(10, x); w = min(w, 1070 - x)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=22, fill=(0, 0, 0, 255))
    ty = (h - P * len(L)) / 2
    for j, l in enumerate(L):
        d.text((w / 2, ty + j * P + P / 2), l, font=F, fill=(255, 255, 255, 255), anchor='mm')
    po = os.path.join(salida, nombre + '-ov.png'); im.save(po)
    out = os.path.join(salida, nombre + '.mp4')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', video, '-i', po, '-filter_complex',
                    '[0:v][1:v]overlay=%d:%d,fps=30,format=yuv420p' % (x, y), '-c:v', 'libx264', '-crf', '18',
                    '-preset', 'medium', '-c:a', 'copy', '-movflags', '+faststart', out], check=True)
    os.remove(po)
    ctl = cuadro(out, 0.5, os.path.join(salida, nombre + '-control.png'))
    img = Image.open(ctl).convert('RGB')
    img.save(os.path.join(salida, nombre + '-mini.jpg'), quality=88)
    img.resize((360, 640)).save(os.path.join(salida, nombre + '-control.jpg'), quality=80)
    os.remove(ctl)
    return out, L


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        print(__doc__); sys.exit(1)
    plan = json.load(open(args[0], encoding='utf-8'))
    salida = plan['salida']; os.makedirs(salida, exist_ok=True)
    items = plan['items'][:1] if '--prueba' in sys.argv else plan['items']
    ultima = None; fallas = 0
    for it in items:
        tmp = os.path.join(salida, it['nombre'] + '-orig.png')
        c = medir(cuadro(it['video'], 0.5, tmp)); os.remove(tmp)
        if c is None:
            if '--forzar' in sys.argv and ultima:
                c = ultima; print('AVISO', it['nombre'], 'sin caja: uso la del anterior')
            else:
                print('SIN CAJA', it['nombre'], '(el video no tiene texto arriba; usar --forzar o sacarlo)'); fallas += 1; continue
        ultima = c
        out, L = render(it['video'], it['texto'], c, salida, it['nombre'])
        print('OK', out, '|', ' / '.join(L))
    print(f'Listo: {len(items) - fallas}/{len(items)}. Mirar los -control.jpg antes de subir; -mini.jpg = portada del anuncio.')
    sys.exit(1 if fallas else 0)


if __name__ == '__main__':
    main()
