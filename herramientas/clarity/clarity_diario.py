# SIN VERIFICAR (2026-11-24): nombres de campos de la respuesta supuestos; confirmar en la 1ra corrida con trafico.
# Baja de la API de Microsoft Clarity los datos de cada tienda (3 consultas por tienda, tope 10/dia),
# guarda el dia en _staging/clarity/datos/<fecha>/<sub>.json y escribe el reporte con banderas.
# Tokens: ~/herramientas/clarity-tokens.json (secreto, nunca a markdown). Corre 03:40 AR (regla 72).
import json,sys,os,urllib.request,datetime
H=os.path.expanduser('~/herramientas'); V='~/cerebro/_staging/clarity'
CFG=json.load(open(f'{H}/clarity/tiendas.json',encoding='utf8')); TOK=json.load(open(f'{H}/clarity-tokens.json'))
hoy=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).strftime('%Y-%m-%d')
API='<URL>'
# Umbrales (tasa = eventos/sesiones de esa pagina). Muestra minima antes de acusar: MIN_SES.
MIN_SES=60
REGLAS=[ # metrica, umbral, texto, accion
 ('DeadClickCount',0.08,'clics muertos','algo parece boton y no lo es, o el boton no responde: hacerlo clicable / corregirlo'),
 ('RageClickCount',0.03,'clics de rabia','friccion fuerte: boton lento, campo que falla o imagen que parece link; revisar ese bloque en la grabacion'),
 ('QuickbackClick',0.15,'vuelta rapida','entran y vuelven en segundos: el anuncio promete algo que la pagina no muestra arriba; alinear promesa/portada del primer pantallazo'),
 ('ScriptErrorCount',0.02,'errores de script','bug tecnico: prioridad maxima, puede romper el pago'),
 ('ErrorClickCount',0.03,'clics con error','el clic dispara un error: revisar el elemento y el checkout'),
 ('ExcessiveScroll',0.25,'scroll excesivo','buscan algo que no encuentran: subir precio/boton/garantia o acortar'),
]
CUPO=f'{H}/clarity/cupo.json'; PEND=f'{H}/clarity/pendientes.json'
TOPE=9  # doc oficial Microsoft: 10 consultas/proyecto/dia; 429 = "Exceeded daily limit". Se deja 1 libre.
def _cupo():
    try: return json.load(open(CUPO))
    except Exception: return {}
def _dia_utc(): return datetime.datetime.utcnow().strftime('%Y-%m-%d')
def gastar(pid,n=1):
    c=_cupo(); d=c.setdefault(pid,{}); k=_dia_utc(); d[k]=d.get(k,0)+n
    c[pid]={k:d[k]}; json.dump(c,open(CUPO,'w'))
def libres(pid): return TOPE-_cupo().get(pid,{}).get(_dia_utc(),0)
class SinCupo(Exception): pass
def api(tok,pid=None,**p):
    # TODA consulta a la API de Clarity pasa por aca: cuenta el cupo (cupo.json), no reintenta un 429
    # (es tope DIARIO, reintentar solo gasta) y reintenta solo cortes de red. Pruebas a mano: usar esta funcion.
    import time, urllib.error
    if pid and libres(pid)<=0: raise SinCupo('cupo diario usado')
    q='&'.join(f'{k}={v}' for k,v in p.items())
    r=urllib.request.Request(f'{API}?{q}',headers={'Authorization':'Bearer '+tok,'Content-Type':'application/json'})
    time.sleep(2)
    for i in range(3):
        try:
            if pid: gastar(pid)
            return json.load(urllib.request.urlopen(r,timeout=90))
        except urllib.error.HTTPError as e:
            if e.code==429:
                if pid: gastar(pid,TOPE)
                raise SinCupo('429 cupo diario agotado')
            raise
        except (TimeoutError,urllib.error.URLError,OSError) as e:
            if i==2: raise
            time.sleep(20*(i+1))
def num(x):
    try: return float(x)
    except: return 0.0
def por_url(d):
    out={}
    for m in d:
        for r in m['information'][:1]:
            if not any(k in r for k in ('Url','URL','url')): print('ALERTA campos inesperados en',m['metricName'],list(r.keys())[:8])
    for m in d:
        for r in m['information']:
            u=r.get('Url') or r.get('URL') or r.get('url') or '?'
            o=out.setdefault(u,{})
            if m['metricName']=='Traffic': o['ses']=num(r.get('totalSessionCount')); o['bots']=num(r.get('totalBotSessionCount'))
            elif m['metricName']=='ScrollDepth': o['scroll']=num(r.get('averageScrollDepth') or r.get('ScrollDepth'))
            elif m['metricName']=='EngagementTime': o['activo_s']=num(r.get('activeTime')); o['total_s']=num(r.get('totalTime'))
            else: o[m['metricName']]=num(r.get('subTotal') or r.get('sessionsCount')); o[m['metricName']+'_pct']=num(r.get('sessionsWithMetricPercentage'))
    return out
def main():
    os.makedirs(f'{V}/datos/{hoy}',exist_ok=True); rep=[f'# Clarity diario {hoy}','']
    for t in CFG:
        tok=TOK.get(t['clarity'])
        if not tok: rep.append(f"- {t['nombre']}: SIN TOKEN"); continue
        pid=t['clarity']; pend=json.load(open(PEND)) if os.path.exists(PEND) else {}
        nd=min(3,1+pend.get(t['sub'],0))  # si falto ayer, se piden 2-3 dias (tope de la API) y no se pierde nada
        if libres(pid)<3:
            pend[t['sub']]=pend.get(t['sub'],0)+1; json.dump(pend,open(PEND,'w'))
            rep.append(f"- {t['nombre']}: cupo de Clarity usado hoy (pruebas a mano); manana se piden {min(3,nd+1)} dias juntos"); continue
        try:
            u=api(tok,pid,numOfDays=nd,dimension1='URL'); dv=api(tok,pid,numOfDays=nd,dimension1='Device'); sr=api(tok,pid,numOfDays=nd,dimension1='Source')
        except Exception as e:
            pend[t['sub']]=pend.get(t['sub'],0)+1; json.dump(pend,open(PEND,'w'))
            rep.append(f"- {t['nombre']}: sin datos hoy ({e}); manana se recuperan juntos {min(3,nd+1)} dias"); continue
        if t['sub'] in pend: pend.pop(t['sub']); json.dump(pend,open(PEND,'w'))
        if nd>1: rep.append(f"- {t['nombre']}: recuperados {nd} dias juntos (habia faltado)")
        json.dump({'url':u,'device':dv,'source':sr},open(f"{V}/datos/{hoy}/{t['sub']}.json",'w',encoding='utf8'))
        pu=por_url(u); tot=sum(v.get('ses',0) for v in pu.values())  # totalSessionCount ya viene SIN robots (medido 2026-12-02: bots>ses en 21 filas)
        flags=[]
        for url,v in pu.items():
            ses=v.get('ses',0)
            if ses<MIN_SES: continue
            for met,th,txt,acc in REGLAS:
                rate=v.get(met+'_pct',0)/100 if v.get(met+'_pct') is not None else 0
                if rate>=th: flags.append(f"  - {url} · {txt} {rate:.1%} (umbral {th:.0%}, {int(ses)} sesiones) -> {acc}")
            if v.get('scroll',100)<35: flags.append(f"  - {url} · scroll medio {v['scroll']:.0f}% (<35%, {int(ses)} ses) -> promesa/primer pantallazo debil")
        rep.append(f"## {t['nombre']} ({t['sub']}) · sesiones reales 24h: {int(tot)}")
        rep+= (flags or ['  - sin banderas' if tot>=MIN_SES else f'  - muestra chica (<{MIN_SES} ses): no se decide nada'])
    open(f'{V}/reporte-{hoy}.md','w',encoding='utf8').write('\n'.join(rep)+'\n'); print('\n'.join(rep[:8]))
if __name__=='__main__': main()
