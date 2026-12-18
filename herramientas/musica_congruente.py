"""Elige musica congruente con el producto: earshot 'escucha' cada pista SOLA.
Uso: py -3 -I musica_congruente.py <carpeta|archivos...> [--concepto "..."] [--out r.json]
Salida: una linea por pista (mejor primero) + veredicto. Pasa si z>=2.5 y prob. forzada >=70%.
Sin --concepto usa el de recetas infantiles. Solo lectura; no gasta, no sube."""
import sys, json, glob, os, subprocess, re
E = os.path.expanduser('~/.local/bin/earshot.exe')
CONC = "cheerful playful upbeat music for a family kitchen, cooking nuggets with kids"
ALTS = ["dark aggressive trap music", "sad slow melancholic music", "club techno dance music",
        "calm meditation sound bath", "romantic love ballad", "epic cinematic trailer music"]
a = sys.argv[1:]; out = None; conc = CONC; paths = []
i = 0
while i < len(a):
    if a[i] == '--concepto': conc = a[i+1]; i += 2
    elif a[i] == '--out': out = a[i+1]; i += 2
    else: paths += glob.glob(os.path.join(a[i], '*')) if os.path.isdir(a[i]) else glob.glob(a[i]); i += 1
paths = [p for p in paths if p.lower().endswith(('.mp3', '.wav', '.m4a', '.ogg', '.flac', '.mp4'))]
res = []
for p in paths:
    r = subprocess.run([E, 'match', p, conc, '--alts'] + ALTS, capture_output=True, text=True, encoding='utf-8')
    t = r.stdout
    z = re.search(r'\(unvalidated[^)]*\) \(z ([+-]?[\d.]+)', t) or re.search(r'\(z ([+-]?[\d.]+);', t)
    pr = re.search(re.escape(conc) + r"' (>?<?\d+)%", t)
    zf = float(z.group(1)) if z else -9
    pf = int(pr.group(1).lstrip('<>')) if pr else 0
    if pr and pr.group(1).startswith('<'): pf = 0
    sm = re.search(r'sounds most like: (.*)', t)
    res.append({'pista': p, 'z': zf, 'prob_forzada': pf, 'pasa': zf >= 2.5 and pf >= 70,
                'suena_a': (sm.group(1)[:90] if sm else '')})
res.sort(key=lambda x: (x['z'], x['prob_forzada']), reverse=True)
for x in res:
    print(('PASA ' if x['pasa'] else 'NO   ') + f"z{x['z']:+.1f} {x['prob_forzada']}% {os.path.basename(x['pista'])} | {x['suena_a']}")
if out: json.dump({'concepto': conc, 'pistas': res}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('MEJOR:', res[0]['pista'] if res and res[0]['pasa'] else 'ninguna pasa')
