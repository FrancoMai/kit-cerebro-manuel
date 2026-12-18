# Alta de Clarity para una tienda nueva o clon (Franco, 2026-11-26: obligatorio en TODAS las tiendas).
# Uso: py -3 alta_clarity.py "<nombre>" <store_id> <subdominio> [--chat ID]
# Requiere Chrome de trabajo abierto con una pestana de clarity.microsoft.com/projects (turnos.py pestana).
# Hace: crea proyecto Clarity, saca token de API, agrega a tiendas.json. Despues Claude corre
# impultienda_configurar_tracking clarity_id=<ID impreso> y verifica el ID en el HTML de la landing.
import json, os, subprocess, sys, tempfile
H = os.path.expanduser('~/herramientas'); C = H + '/chrome-trabajo'
# Modo seco (2026-11-28): py -3 alta_clarity.py --seco <clarity_id>  -> abre Exportar datos del proyecto,
# encuentra el boton 'Generar nuevo token' y lo reporta SIN hacer clic (no crea nada).
if '--seco' in sys.argv:
    cid = sys.argv[sys.argv.index('--seco') + 1]
    r = subprocess.run(['node', 'cdp-page.js', 'clarity.microsoft.com', H + '/clarity/cmd-clarity-tokone.js'], cwd=C, env=dict(os.environ, CLID=cid, SECO='1'), capture_output=True, text=True, timeout=120)
    print(r.stdout.strip()[-400:]); sys.exit(0 if 'SECO OK' in r.stdout else 1)
nombre, sid, sub = sys.argv[1:4]
# 2026-11-29: si no hay pestana de Clarity, la abre sola (antes fallaba el trabajador por esta condicion previa).
try:
    import urllib.request
    tabs = json.load(urllib.request.urlopen('http://127.0.0.1:9333/json/list', timeout=5))
    if not any('clarity.microsoft.com' in t.get('url', '') for t in tabs):
        ch = sys.argv[sys.argv.index('--chat') + 1] if '--chat' in sys.argv else 'clarity-alta'
        subprocess.run(['py', '-3', C + '/turnos.py', 'entrar'], timeout=90)
        subprocess.run(['py', '-3', C + '/turnos.py', 'pestana', '--chat', ch, 'https://clarity.microsoft.com/projects'], timeout=90)
        import time; time.sleep(8)
except Exception as e:
    print('aviso pestana clarity:', e)
lista = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf8')
json.dump([[nombre, sid, sub]], lista); lista.close()
ids = os.path.expanduser('~/cerebro/_staging/clarity/ids.txt')
antes = open(ids, encoding='utf8').read() if os.path.exists(ids) else ''
env = dict(os.environ, CL_LISTA=lista.name)
subprocess.run(['node', 'cdp-page.js', 'clarity.microsoft.com', H + '/clarity/cmd-clarity-bulk.js'], cwd=C, env=env, timeout=240)
nuevo = open(ids, encoding='utf8').read()[len(antes):].strip().splitlines()[-1]
cid = nuevo.split('|')[-1]
if cid.startswith('ERROR'): sys.exit('FALLO crear proyecto: ' + nuevo)
r = subprocess.run(['node', 'cdp-page.js', 'clarity.microsoft.com', H + '/clarity/cmd-clarity-tokone.js'], cwd=C, env=dict(os.environ, CLID=cid), capture_output=True, text=True, timeout=120)
if 'OK' not in r.stdout:  # un reintento
    r = subprocess.run(['node', 'cdp-page.js', 'clarity.microsoft.com', H + '/clarity/cmd-clarity-tokone.js'], cwd=C, env=dict(os.environ, CLID=cid), capture_output=True, text=True, timeout=120)
if 'OK' not in r.stdout: sys.exit('FALLO token ' + cid + ': ' + r.stdout[-200:])
f = H + '/clarity/tiendas.json'; d = json.load(open(f, encoding='utf8'))
d = [x for x in d if x['sub'] != sub] + [{'nombre': nombre, 'store_id': sid, 'sub': sub, 'clarity': cid}]
json.dump(d, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('CLARITY_ID=' + cid, '(proyecto + token + tiendas.json listos; falta impultienda_configurar_tracking clarity_id)')
