import sys; sys.exit('RETIRADO (SEGURIDAD META, Franco 2026-12-03): maneja Facebook por navegador. API oficial o Claude in Chrome.')
"""Verifica un anuncio de Meta leyendo el EDITOR real (no el readback de la API).
Uso: py -3 verificar-borrador-meta.py <ad_id> [<ad_id> ...] [--link-api AD=URL ...]
2026-11-28 b: el link del editor no es fiable (input tardio/virtualizado). --link-api toma el link_url del
conector (ads_get_creatives) por anuncio; si viene, manda sobre la lectura de la UI para 'link a la landing'.
Chrome de trabajo via turnos.py: pestana propia en adsmanager.facebook.com; su id va en META_TAB (si falta, la primera de adsmanager).
2026-11-28: usa chrome-trabajo/cdp-page.js + meta-ui/ver-anuncio-cdp.js (websocket directo; run.js con playwright daba timeout CDP).
OJO (Franco 2026-12-02, BORRADORES PROPIOS): abrir un anuncio PUBLICADO en el editor deja un borrador; el chat que corre esto decide antes de terminar si publicarlo o descartarlo y lo verifica.
Sale 0 = OK en todos; 1 = falla (lista los motivos). Cerrar el Chrome al terminar (regla 43)."""
import os, re, subprocess, sys, tempfile
H = os.path.expanduser('~/herramientas')
# 2026-11-28: el editor ahora dice 'Una sola imagen o video' (antes 'Contenido multimedia único').
REQ = {'no flexible': ('Contenido multimedia único', 'Una sola imagen o video'), 'link a la landing': ('.impultienda.ar',)}

def chequear(txt, link_api=''):
    f = []
    for k, s in REQ.items():
        if k == 'link a la landing' and link_api:
            if '.impultienda.ar' not in link_api: f.append('link API no es impultienda: ' + link_api)
            continue
        if not any(x in txt for x in s): f.append('falta ' + k)
    if 'Formato flexible' in txt and not any(x in txt for x in REQ['no flexible']): f.append('anuncio flexible')
    # Franco 2026-11-17: Instagram SIEMPRE prendido (identidad = pagina de Facebook). Cualquier aviso
    # 'no se entregará en N ubicación(es)' = FALLA: el conjunto restringe ubicaciones y Instagram no entrega.
    # 2026-11-18: el aviso solo falla si NOMBRA Instagram; 'Columna derecha' (u otra) es menor.
    for m in re.finditer(r'no se entregará en', txt):
        ctx = txt[m.start():m.start()+400].split('Todo')[0]
        if 'Instagram' in ctx: f.append('ubicacion sin entrega nombra Instagram: quitar publisher_platforms')
    if 'debes seleccionar un perfil de Instagram' in txt and 'Usar página de Facebook' not in txt: f.append('falta perfil de Instagram')
    if 'Revelar detalles con el tiempo' in txt:
        i = txt.find('Revelar detalles con el tiempo'); trozo = txt[i:i+120]
        if 'Activad' in trozo or 'On' in trozo.split('\n')[1:2]: f.append('revelar detalles ACTIVO')
    return f
def main():
    ok = True; args = sys.argv[1:]; links = {}; ads = []
    while args:
        a = args.pop(0)
        if a == '--link-api': k, v = args.pop(0).split('=', 1); links[k] = v
        else: ads.append(a)
    for ad in ads:
        out = os.path.join(tempfile.gettempdir(), f'ver-{ad}.txt')
        env = dict(os.environ, AD=ad, OUT=out)
        t0 = os.path.getmtime(out) if os.path.exists(out) else 0  # no leer una salida vieja
        subprocess.run(['node', os.path.join(H, 'chrome-trabajo', 'cdp-page.js'), os.environ.get('META_TAB', 'adsmanager.facebook.com'), os.path.join(H, 'meta-ui', 'ver-anuncio-cdp.js')], env=env, check=False, timeout=180)
        if not os.path.exists(out) or os.path.getmtime(out) <= t0: print(ad, 'FALLA: no se pudo leer el editor'); ok = False; continue
        f = chequear(open(out, encoding='utf-8').read(), links.get(ad, ''))
        print(ad, 'OK' if not f else 'FALLA: ' + '; '.join(f)); ok = ok and not f
    print('RECORDATORIO: abrir el editor pudo dejar borradores. Antes de terminar: publicar o descartar con razon y verificar Revisar y publicar sin numero (BORRADORES PROPIOS).')
    sys.exit(0 if ok else 1)
if __name__ == '__main__': main()
