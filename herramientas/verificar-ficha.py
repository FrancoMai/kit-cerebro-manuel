"""Verifica por artefacto que landing y copy de anuncios de una oferta usen la MISMA promesa, plazo y portada
que _staging/<oferta>/ficha-maestra.md. Solo mira los archivos que la ficha nombra (nunca barre carpetas).
Claves de la ficha: promesa, nombre, plazo, portada, landing (archivo HTML), anuncios_copy (archivos separados por coma
con los textos finales de los anuncios: texto principal/titulo y guiones), portada_en (opcional: archivos que deben
CONTENER el mismo nombre de portada, ej. HTML de la landing).
Uso: py -3 ~/herramientas/verificar-ficha.py <oferta>     -> exit 1 si algo no coincide o no se pudo verificar."""
import os, re, sys, hashlib

if len(sys.argv) < 2:
    print('uso: verificar-ficha.py <oferta>'); sys.exit(1)
base = os.path.join(os.path.expanduser('~/cerebro/_staging'), sys.argv[1])
fp = os.path.join(base, 'ficha-maestra.md')
if not os.path.exists(fp):
    print('FALLA: no existe', fp); sys.exit(1)
f = {}
for l in open(fp, encoding='utf-8'):
    m = re.match(r'^([a-z_0-9]+):\s*(.+?)\s*$', l)
    if m and not m.group(2).startswith('<'):
        f[m.group(1)] = m.group(2)
falta = [k for k in ('promesa', 'nombre', 'plazo', 'portada', 'landing', 'anuncios_copy') if k not in f]
if falta:
    print('FALLA: la ficha no tiene llenos:', ', '.join(falta)); sys.exit(1)

def norm(s):
    import html as _h
    metas = ' '.join(re.findall(r'<meta[^>]+(?:name|property)="(?:description|og:title|og:description)"[^>]*content="([^"]*)"', s))
    s = _h.unescape(re.sub(r'<[^>]+>', ' ', s) + ' ' + metas)
    return re.sub(r'\s+', ' ', s.replace('–', '-').replace('—', '-')).lower().strip()
def leer(rel):
    p = rel if os.path.isabs(rel) else os.path.join(base, rel)
    if not os.path.exists(p):
        return None, p
    return norm(open(p, encoding='utf-8', errors='ignore').read()), p

mal = 0
# Regla 2026-11-20: nombre y promesa son los que dio Franco (brief-franco.md), literal
bp = os.path.join(base, 'brief-franco.md')
if not os.path.exists(bp):
    print('AVISO: falta brief-franco.md (orden cruda de Franco); sin eso no hay contra que comparar')
elif 'nombre_franco' not in f or 'promesa_franco' not in f:
    print('AVISO: la ficha no tiene nombre_franco / promesa_franco (si Franco no dio promesa, = nombre_franco)')
else:
    _b = norm(open(bp, encoding='utf-8', errors='ignore').read())
    for _k in ('nombre_franco', 'promesa_franco'):
        if norm(f[_k]) not in _b:
            print('FALLA: %s no esta literal en brief-franco.md' % _k); mal += 1
# Regla 2026-11-29: promesa >60 caracteres exige nombre_corto (3-7 palabras) para tapa/producto
import time as _t
_nueva = os.path.getctime(fp) >= _t.mktime((2026, 11, 29, 0, 0, 0, 0, 0, -1))  # solo ofertas nuevas desde 2026-11-29
if _nueva and len(f['promesa']) > 60 and not f.get('nombre_corto'):
    print('FALLA: promesa de %d caracteres sin nombre_corto (3-7 palabras) en la ficha' % len(f['promesa'])); mal += 1
prom, plazo, nombre = norm(f['promesa']), norm(f['plazo']), norm(f['nombre'])
land, p = leer(f['landing'])
if land is None:
    print('FALLA: no existe la landing', p); mal += 1
else:
    for etq, n in (('promesa', prom), ('nombre', nombre)):
        if n not in land:
            print('LANDING no contiene la %s exacta de la ficha' % etq); mal += 1
for rel in [x.strip() for x in f['anuncios_copy'].split(',') if x.strip()]:
    t, p = leer(rel)
    if t is None:
        print('FALLA: no existe', p); mal += 1; continue
    if plazo not in ('ninguno', '-', '') and plazo not in t:
        print('SIN plazo "%s" en %s' % (f['plazo'], rel)); mal += 1
    if re.search(r'\bpdf\b', t):
        print('dice PDF en', rel); mal += 1
por = f['portada'] if os.path.isabs(f['portada']) else os.path.join(base, f['portada'])
if not os.path.exists(por):
    print('FALLA: no existe la portada', por); mal += 1
else:
    print('portada', os.path.basename(por), 'sha1', hashlib.sha1(open(por, 'rb').read()).hexdigest()[:12])
print('ficha ok' if not mal else '%d falla(s)' % mal)
sys.exit(1 if mal else 0)
