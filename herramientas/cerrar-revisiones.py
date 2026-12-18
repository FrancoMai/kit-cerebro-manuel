# cerrar-revisiones.py (Franco, 2026-12-03: "ademas de anotarlo, que lo resuelva solo en el momento").
# Cierra SOLO, con numeros reales, cada "- [ ] revisar <fecha<=hoy>" de 02-notas/registro-pruebas-meta-ads.md:
# Meta (Graph, META_TOKEN, lectura) + ventas reales de Impultienda (logs/impul-ventas-v2.json, la verdad).
# Dice donde se cae el embudo con criterios fijos (no opinion). Corre: al abrir cada chat (recordatorios.py lo
# lanza en segundo plano si hay vencidas), 01:20 despues del bot y antes del analista (escala-vuelta.ps1/analista).
# Sin numero de campana o sin datos: la cierra igual como "sin datos" (nunca queda vencida).
import os, re, json, sys, datetime, urllib.request
H = os.path.dirname(os.path.abspath(__file__))
REG = os.path.expanduser('~/cerebro/02-notas/registro-pruebas-meta-ads.md')
AR = datetime.timezone(datetime.timedelta(hours=-3)); hoy = datetime.datetime.now(AR).strftime('%Y-%m-%d')

def meta(c):
    t = os.environ.get('META_TOKEN')
    if not t: return None
    u = (f'https://graph.facebook.com/v21.0/{c}?fields=name,insights.date_preset(maximum)'
         f'{{spend,cpm,inline_link_click_ctr,actions}}&access_token={t}')
    for _ in range(3):
        try:
            j = json.load(urllib.request.urlopen(u, timeout=30)); break
        except Exception: j = None
    if not j: return None
    i = (j.get('insights') or {}).get('data', [{}])[0]
    a = {x['action_type']: float(x['value']) for x in i.get('actions', [])}
    return dict(nombre=j.get('name', ''), gasto=float(i.get('spend', 0)), cpm=float(i.get('cpm', 0)),
                ctr=float(i.get('inline_link_click_ctr', 0)), clics=a.get('link_click', 0),
                lpv=a.get('landing_page_view', 0), ic=a.get('initiate_checkout', 0), compras_meta=a.get('purchase', 0))

def impul(nombre):
    try:
        d = json.load(open(os.path.join(H, 'logs', 'impul-ventas-v2.json'), encoding='utf-8'))['dias']
    except Exception: return None
    v = [x.get(nombre, [0, 0]) for x in d.values()]
    return sum(a for a, b in v), round(sum(b for a, b in v), 2)

def veredicto(m, ventas, monto):
    f = lambda x: f'{x:.2f}'.replace('.', ',')
    roas = monto / m['gasto'] if m['gasto'] else 0
    base = (f"{f(m['gasto'])} USD, {ventas} venta(s) Impultienda {f(monto)} USD (ROAS {f(roas)}); CTR enlace {f(m['ctr'])} %, "
            f"CPM {f(m['cpm'])} USD; {int(m['clics'])} clics -> {int(m['ic'])} inicios de pago -> {ventas} compra(s)")
    if m['gasto'] < 10: donde, regla = 'casi no entrego: sin muestra', 'hipotesis sin probar; relanzar si se quiere medir'
    elif m['ctr'] < 0.8: donde, regla = 'se cae en el ANUNCIO (pocos clics)', 'CTR enlace <0,8 % = rehacer gancho'
    elif m['clics'] and m['lpv'] / m['clics'] < 0.6: donde, regla = 'se cae entre clic y landing (carga lenta)', 'visitas/clic <60 % = revisar velocidad de la landing'
    elif m['lpv'] and m['ic'] / m['lpv'] < 0.05: donde, regla = 'se cae en la LANDING (pocos inicios de pago)', 'inicio de pago/visita <5 % = landing u oferta (Clarity decide)'
    elif m['ic'] and ventas / m['ic'] < 0.3: donde, regla = 'se cae en el PAGO', 'compra/inicio de pago <30 % = revisar checkout y medios de pago'
    elif roas >= 2: donde, regla = 'embudo sano, rinde', 'candidata a escalar o replicar (regla 45, luca_bot decide)'
    else: donde, regla = 'embudo sin un corte claro, ROAS bajo', 'mas muestra antes de decidir (luca_bot decide apagado)'
    return f'{base} | {donde} | regla: {regla}'

def main():
    L = open(REG, encoding='utf-8').read().split('\n'); n = 0
    for i, l in enumerate(L):
        mt = re.match(r'- \[ \] revisar (\d{4}-\d{2}-\d{2})', l)
        if not mt or mt.group(1) > hoy: continue
        c = re.search(r'camp(?:ana)?\s*(\d{15,})', l)
        m = meta(c.group(1)) if c else None
        if m:
            vi = impul(m['nombre']) or (0, 0.0)
            txt = veredicto(m, *vi)
        else:
            txt = 'sin datos (sin numero de campana o Meta no responde) | sin muestra | regla: anotar siempre el id de campana al registrar'
        L[i] = l.replace(f'- [ ] revisar {mt.group(1)}', f'- [x] revisada {hoy} (venc. {mt.group(1)})', 1) + f' -> CERRADA {hoy} (cerrar-revisiones.py): {txt}'
        n += 1
    if n: open(REG, 'w', encoding='utf-8').write('\n'.join(L))
    print(f'[{hoy}] cerrar-revisiones: {n} cerrada(s)')

if __name__ == '__main__':
    try: main()
    except Exception as e: print(f'[{hoy}] FALLO cerrar-revisiones: {type(e).__name__}: {e}'); sys.exit(1)
