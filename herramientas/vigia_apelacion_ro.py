import sys; sys.exit('RETIRADO (SEGURIDAD META, Franco 2026-12-03): maneja Facebook por navegador. API oficial o Claude in Chrome.')
"""Vigia de la apelacion del anuncio PS - ads 5 RO (Franco, 2026-11-28). Corre cada 3 h (Cerebro-Vigia-Apelacion-RO).
ACTIVE -> guarda en el cerebro, avisa por Telegram y apaga la tarea.
DISAPPROVED y la apelacion ya contestada (sin 'En revision' en el editor) -> avisa y deja orden 'difuminar'.
Solo lee Meta. Salida: una palabra en stdout: APROBADO | EN_REVISION | RECHAZADO | ERROR."""
import importlib.util as u, subprocess, json, sys, time, urllib.request
AD = '<ID>'; ACT = '<ID>'; H = r'~\herramientas'
s = u.spec_from_file_location('m', H + r'\meta_ads.py'); m = u.module_from_spec(s); s.loader.exec_module(m)
st = m._pedir('GET', AD, {'fields': 'effective_status'}).get('effective_status', '')
if st in ('ACTIVE', 'PAUSED', 'CAMPAIGN_PAUSED', 'ADSET_PAUSED'):
    print('APROBADO'); sys.exit(0)
if st not in ('DISAPPROVED', 'WITH_ISSUES'):
    print('EN_REVISION'); sys.exit(0)  # PENDING_REVIEW, IN_PROCESS
# Rechazado: mirar en el editor si la apelacion sigue abierta
url = f'<URL>'
ct = H + r'\chrome-trabajo'
subprocess.run(['py', '-3', ct + r'\turnos.py', 'entrar'], capture_output=True)
out = subprocess.run(['py', '-3', ct + r'\turnos.py', 'pestana', '--chat', 'tarea-vigia-ro', url], capture_output=True, text=True).stdout.strip().splitlines()
pid = out[-1].strip() if out else ''
time.sleep(25)
js = H + r'\chrome-trabajo\vigia-ro-texto.js'
open(js, 'w', encoding='utf8').write("module.exports=async(send)=>(await send('Runtime.evaluate',{expression:'document.body.innerText',returnByValue:true})).result.value;")
txt = subprocess.run(['node', ct + r'\cdp-page.js', pid, js], capture_output=True, text=True, encoding='utf8').stdout
subprocess.run(['py', '-3', ct + r'\turnos.py', 'cerrar', '--chat', 'tarea-vigia-ro', pid], capture_output=True)
subprocess.run(['py', '-3', ct + r'\turnos.py', 'salir', '--chat', 'tarea-vigia-ro'], capture_output=True)
open(H+'/logs/vigia-ro-pagina.txt','w',encoding='utf8').write(txt or '')
if not txt.strip(): print('ERROR'); sys.exit(0)
print('EN_REVISION' if ('solicitaste una revisión' in txt or 'esté en revisión' in txt or 'Te contestaremos' in txt) else 'RECHAZADO')
