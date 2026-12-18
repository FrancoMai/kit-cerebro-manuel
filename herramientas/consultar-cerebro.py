"""Paso 0 de todo agente/skill: consulta el cerebro ANTES de actuar. Barato: solo lineas, nunca notas enteras.
Uso: py -3 ~/herramientas/consultar-cerebro.py <palabra> [<palabra>...]
Busca en: INDEX de lecciones, checklist aprendido (reglas-de-franco-para-agentes), MOCs, registro de pruebas,
titulos/'Punto clave' de notas. Imprime las lineas que matchean con su archivo. Leer luego SOLO lo que matchea."""
import os, re, sys, glob
B = os.path.expanduser('~/cerebro')
if len(sys.argv) < 2:
    print('uso: consultar-cerebro.py <palabra>...'); sys.exit(1)
ws = [w.lower() for w in sys.argv[1:]]
fuentes = [('lecciones/INDEX', [os.path.join(B, '04-lecciones/INDEX.md')]),
           ('reglas-agentes', [os.path.join(B, '02-notas/reglas-de-franco-para-agentes.md')]),
           ('MOC', glob.glob(os.path.join(B, '03-mocs/*.md'))),
           ('registro-pruebas', glob.glob(os.path.join(B, '02-notas/registro-pruebas-meta-ads.md'))),
           ('lecciones', glob.glob(os.path.join(B, '04-lecciones/20*.md'))),
           ('notas', glob.glob(os.path.join(B, '02-notas/*.md')))]
tot = 0
for etq, fs in fuentes:
    n = 0
    for f in fs:
        try: L = open(f, encoding='utf-8', errors='ignore').read().splitlines()
        except Exception: continue
        ok = etq in ('lecciones', 'notas')
        for i, l in enumerate(L):
            if ok and not (i < 2 or l.startswith('# ') or l.startswith('## Punto clave') or (i > 0 and L[i-1].startswith('## Punto clave'))):
                continue
            if any(w in l.lower() for w in ws):
                if n < 8:
                    print('[%s] %s: %s' % (etq, os.path.basename(f)[:-3], l.strip()[:230])); n += 1; tot += 1
    if n >= 8: print('[%s] ... hay mas, afina la palabra' % etq)
print('sin coincidencias: es terreno nuevo, se escribe al terminar' if not tot else '--- %d lineas. Abri completo solo lo que matchea.' % tot)
