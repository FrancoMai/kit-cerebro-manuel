# Cambio RO S/O 13/12 00:00 AR: activa 2 reemplazos nuevos y pausa 2 viejos. Uso: py -3 ro-cambio-1312.py --confirmar
import sys,os,json,urllib.request,urllib.parse,datetime
V='https://graph.facebook.com/v21.0/';T=os.environ.get('META_TOKEN')
LOG='~/herramientas/logs/ro-cambio-1312.log'
NUEVOS=['<ID>','<ID>'];VIEJOS=['<ID>','<ID>'];ADSET='<ID>'
def log(m):
    open(LOG,'a',encoding='utf-8').write(f'{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {m}\n')
def get(p,**q):
    q['access_token']=T;return json.load(urllib.request.urlopen(V+p+'?'+urllib.parse.urlencode(q)))
def post(p,**q):
    q['access_token']=T;return json.load(urllib.request.urlopen(urllib.request.Request(V+p,data=urllib.parse.urlencode(q).encode())))
if '--confirmar' not in sys.argv: log('sin --confirmar, nada');sys.exit()
try:
    ok=[]
    for a in NUEVOS:
        s=get(a,fields='effective_status,account_id')
        assert s['account_id']=='<ID>'
        if s['effective_status'] in ('DISAPPROVED','WITH_ISSUES','PENDING_REVIEW','IN_PROCESS'): log(f'{a} {s["effective_status"]}: no se activa');continue
        post(a,status='ACTIVE');ok.append(a);log(f'{a} ACTIVE')
    # pausar un viejo por cada nuevo activado, cuidando minimo 5 vivos
    for v,n in zip(VIEJOS,NUEVOS):
        if n not in ok: log(f'{v} queda activo (su reemplazo {n} no activo)');continue
        ads=get(f'{ADSET}/ads',fields='effective_status',limit=100)['data']
        vivos=[x for x in ads if x['effective_status'] in ('ACTIVE','PREAPPROVED','IN_PROCESS','PENDING_REVIEW')]
        if len(vivos)-1<5: log(f'{v} no se pausa: quedarian {len(vivos)-1} <5');continue
        post(v,status='PAUSED');log(f'{v} PAUSED')
    log('fin')
except Exception as e: log(f'ERROR {e!r}')
