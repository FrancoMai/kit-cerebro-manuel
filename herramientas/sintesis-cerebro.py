"""Sintesis del cerebro (solo REPORTE, no escribe): lo que hay que cerrar para que el cerebro se nutra de si mismo.
Detecta: lecciones sin linea en INDEX, areas >8 senales, recurrencias (lecciones con palabras-clave repetidas),
notas/lecciones sin MOC, capturas sin destilar, agentes sin 'Paso 0'. Uso: py -3 ~/herramientas/sintesis-cerebro.py"""
import os, re, glob, collections
B = os.path.expanduser('~/cerebro')
idx = open(B + '/04-lecciones/INDEX.md', encoding='utf-8').read()
les = sorted(glob.glob(B + '/04-lecciones/20*.md'))
print('== Lecciones sin linea en INDEX ==')
sin = [os.path.basename(f)[:-3] for f in les if os.path.basename(f)[:-3] not in idx]
print('\n'.join(sin) or 'ninguna')
print('\n== Senales por area (techo 8) ==')
area = None; c = collections.Counter()
for l in idx.splitlines():
    m = re.match(r'^##\s+(.+)', l)
    if m: area = m.group(1).strip()
    elif area and l.lstrip().startswith('- **'): c[area] += 1
for a, n in c.most_common(): print('%s%s: %d' % ('FUSIONAR ' if n > 8 else '', a, n))
print('\n== Recurrencias (palabras-clave del nombre en 3+ lecciones) ==')
stop = set('de la el en y a los las del para con sin no se que por un una al lo es o su'.split())
w = collections.defaultdict(list)
for f in les:
    for t in set(os.path.basename(f)[11:-3].split('-')):
        if len(t) > 4 and t not in stop: w[t].append(os.path.basename(f)[:10])
for t, v in sorted(w.items(), key=lambda x: -len(x[1])):
    if len(v) >= 3: print('%s: %d lecciones (%s..%s)' % (t, len(v), min(v), max(v)))
print('\n== Notas y lecciones sin moc (pendiente) ==')
pend = [os.path.basename(f) for f in glob.glob(B + '/0[24]-*/*.md') if re.search(r'^moc:\s*"?pendiente', open(f, encoding='utf-8', errors='ignore').read(3000), re.M)]
print('%d archivos con moc pendiente' % len(pend))
print('\n== Capturas sin destilar ==')
print('%d en 00-inbox' % len(glob.glob(B + '/00-inbox/*.md')))
print('\n== Agentes sin Paso 0 (consultar-cerebro) ==')
for f in sorted(glob.glob(B + '/.claude/agents/*.md')):
    if 'atencion' in f: continue
    if 'consultar-cerebro' not in open(f, encoding='utf-8').read(): print(os.path.basename(f))
print('\n== Reglas descartadas que siguen vivas (debe dar 0) ==')
import subprocess, sys as _s
print(subprocess.run([_s.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reglas-descartadas.py')], capture_output=True, text=True, encoding='utf-8').stdout)
print('\n== HOT.md: items que frenan por OK de Franco o vencidos (debe dar 0; se resuelven o se borran, nunca frenan) ==')
_hot = open(os.path.join(B, 'HOT.md'), encoding='utf-8').read().split('\n')
_n = 0
for _i, _l in enumerate(_hot, 1):
    if re.search(r'sin OK de Franco|pendiente decision de Franco|Franco OK\)|esperando a Franco|"sin auditor"', _l, re.I):
        print('  HOT.md:%d %s' % (_i, _l[:110])); _n += 1
print('%d items' % _n)
