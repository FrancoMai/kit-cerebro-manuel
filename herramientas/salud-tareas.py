# salud-tareas.py (2026-12-03). Vigilante de TODAS las tareas Cerebro-*: dice cada manana que fallo de verdad.
# Causa: los registros nocturnos mezclaban avisos inofensivos (permisos, PowerShell envolviendo stderr) con
# errores reales, y nadie los leia: un error real podia pasar dias sin verse. Este script:
#  1) mira cada tarea activa en el Programador: si no corrio cuando tocaba o termino con codigo != 0;
#  2) lee SOLO la parte de hoy de su registro y separa errores reales de ruido conocido (lista RUIDO);
#  3) escribe logs/salud-tareas.md; el reporte de Telegram de las 06:00 lo manda al principio.
# Ruido nuevo e inofensivo: agregarlo a RUIDO con fecha y motivo (nunca borrar la deteccion de errores).
import subprocess, json, re, os, datetime, sys
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(H, 'logs')
AR = datetime.timezone(datetime.timedelta(hours=-3))
hoy = datetime.datetime.now(AR).strftime('%Y-%m-%d')
LOGS = {  # tarea -> registro (sin registro propio: se mira solo el resultado de la tarea)
    'Cerebro-Ampliacion-Idioma': 'ampliacion-idioma.log', 'Cerebro-Analista-Anuncios': 'analista-diario.log',
    'Cerebro-Atencion-Diaria': 'atencion-diaria.log', 'Cerebro-Clarity-Diario': 'clarity-diario.log',
    'Cerebro-Contracargos-Diario': 'contracargos-diario.log', 'Cerebro-Contracargos-Semanal': 'contracargos-semanal.log',
    'Cerebro-Jardin-Semanal': 'jardin-semanal.log', 'Cerebro-Markets-Auto': 'markets-auto.log',
    'Cerebro-Markets-Auto-Tarde': 'markets-auto.log', 'Cerebro-Upsells-AB': 'upsells-ab.log',
    'Cerebro-Respaldo': 'respaldo.log', 'Cerebro-Aprendizaje-Diario': 'aprendizaje-diario.log', 'Cerebro-Vigilante': 'reparador.log', 'Cerebro-Telegram-Escucha': 'telegram-escucha.log',
}
REAL = re.compile(r'\[ERROR\]|Traceback|ERROR API|FALLO|FALL[OÓ] |Exception:|exit code [1-9]|rc=[1-9]|SIN COTIZACION|'
                  r'no se pudo|cupo diario agotado|ENOENT|Permission denied|denied|\bHTTP Error (401|403)\b|Unauthorized|'
                  r'VEREDICTO: (CORREGIR|BLOQUEAR)|FALTA conectar', re.I)
RUIDO = [  # (patron, motivo y fecha)
    r'is not matched by file permission checks',      # aviso de regla Write(...) ya corregida (2026-12-02)
    r'CategoryInfo|FullyQualifiedErrorId|NativeCommandError|En C:\\.*Car[aá]cter|^\s*\+ ',  # PowerShell envuelve stderr
    r'error de red: ',                                # Telegram: corte de internet, se recupera solo (2026-12-03)
    r'APRENDIZAJE:',                                  # lineas de aprendizaje, no errores
    r'^--- vuelta \d+: CORREGIR',                     # lazo bot/auditor: se mira solo el cierre del lazo
    r'VEREDICTO: CORREGIR',                           # idem (el cierre "fin lazo" se evalua aparte)
    r'no es (todav[ií]a )?el fallo final|todav[ií]a no es el fallo final',  # contracargos: estado de un caso, no falla (2026-12-06)
    r'factura de Shopify',                            # Franco 2026-11-23: nunca avisar facturas de Shopify
    r'\[info\] memoria compartida sin cambios',        # analista: NOOP informativo, el reporte se verifica aparte (2026-12-12)
    r'Entreprendre.*congelada|congelada.*no se pudo leer',  # contracargos: tienda Shopify congelada por factura, estado conocido (2026-12-12)
    r'conector fall[oó] una vez.*quedó bien|conector fall[oó] una vez.*quedo bien',  # upsells: falla pasajera ya resuelta en la misma vuelta (2026-12-12)
]
CODIGO_OK = {0, 267009, 267011, 267014}  # 0 ok; 267009 corriendo; 267011 nunca corrio; 267014 detenida a mano
# 2026-12-10 (reparador): el resumen de Markets-Auto trae el TITULO suelto "Lo que no se pudo:" y abajo la lista.
# Si TODO lo de esa lista es un limite fijo ya conocido de Impultienda (el panel no acepta la moneda TND de Tunez ni
# KWD de Kuwait; anotado en HOT), el titulo no es una falla. Si la lista trae otra cosa, se sigue avisando.
TITULO_NO_SE_PUDO = re.compile(r'^\W*lo que no se pudo\W*$', re.I)
LIMITE_CONOCIDO = re.compile(r'no acepta (la moneda|su moneda|TND|KWD)|\b(TND|KWD)\b', re.I)

def titulos_de_limite_conocido(lin):
    """Indices de los titulos 'Lo que no se pudo:' cuya lista de abajo son solo limites fijos conocidos."""
    fuera = set()
    for i, l in enumerate(lin):
        if not TITULO_NO_SE_PUDO.match(l.strip()): continue
        bloque = []
        for m in lin[i + 1:]:
            if not m.strip() or m.lstrip().startswith(('**', '#', '===', '---')):
                if bloque or m.strip(): break
                continue
            bloque.append(m)
        if bloque and all(LIMITE_CONOCIDO.search(b) for b in bloque): fuera.add(i)
    return fuera

def programas_que_no_arrancan():
    """2026-12-10: tareas cuyo programa el Programador no encuentra ('py' pelado). Arregla las futuras, avisa las demas."""
    try:
        r = subprocess.run([sys.executable, os.path.join(H, 'tareas-ejecutable.py'), '--arreglar', '--json'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        if r.returncode == 0 and r.stdout.strip(): return json.loads(r.stdout.strip().splitlines()[-1])
        return {'Cerebro-Vigilante': 'tareas-ejecutable.py fallo: ' + (r.stdout + r.stderr).strip()[:150]}
    except Exception as e:
        return {'Cerebro-Vigilante': f'tareas-ejecutable.py fallo: {type(e).__name__}: {e}'}

def tareas():
    ps = ("Get-ScheduledTask | ? {$_.TaskName -like 'Cerebro*' -and $_.State -ne 'Disabled'} | % { $i=$_|Get-ScheduledTaskInfo;"
          " [pscustomobject]@{n=$_.TaskName;s=[string]$_.State;r=$i.LastTaskResult;"
          " last=$(if($i.LastRunTime){$i.LastRunTime.ToString('yyyy-MM-dd HH:mm')}else{''});next=''} } | ConvertTo-Json")
    r = subprocess.run(['powershell', '-NoProfile', '-Command', ps], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if not r.stdout.strip():  # el vigilante nunca falla callado
        raise RuntimeError('no pude leer el Programador de tareas: ' + r.stderr.strip()[:200])
    j = json.loads(r.stdout); return j if isinstance(j, list) else [j]

def parte_de_hoy(ruta):
    if not os.path.exists(ruta): return []
    lin = open(ruta, encoding='utf-8', errors='replace').read().splitlines()
    ini = next((i for i, l in enumerate(lin) if hoy in l), None)
    return lin[ini:] if ini is not None else []

def main():
    malos, bien = [], []
    sin_programa = programas_que_no_arrancan()
    for t in tareas():
        n, prob = t['n'], []
        # 2147946720 = 0x800710E0: el Programador no abrio otra copia porque la anterior sigue corriendo (IgnoreNew); no es falla si la tarea esta Running
        if t['r'] not in CODIGO_OK and not (t['r'] in (2147946720, -2147020576) and t['s'] == 'Running'): prob.append(f"termino con codigo {t['r']}")
        if n in sin_programa: prob.append(sin_programa[n])
        if t['s'] != 'Running' and not t['last'].startswith('1999') and t['last'] < (datetime.datetime.now(AR) - datetime.timedelta(days=8)).strftime('%Y-%m-%d'):
            prob.append(f"no corre desde {t['last']}")
        log = LOGS.get(n)
        if log:
            hoy_l = parte_de_hoy(os.path.join(L, log))
            fuera = titulos_de_limite_conocido(hoy_l)
            reales = [l.strip()[:180] for i, l in enumerate(hoy_l) if i not in fuera and REAL.search(l) and not any(re.search(p, l) for p in RUIDO)]
            if 'fin lazo' in ' '.join(hoy_l) and not any('fin lazo: APROBAR' in l for l in hoy_l):
                reales.append('el lazo bot/auditor termino SIN aprobar')
            prob += reales[:4] + ([f'... y {len(reales) - 4} mas'] if len(reales) > 4 else [])
        (malos if prob else bien).append((n, prob))
    # AUTORREPARACION (Franco 2026-12-12, regla 75): lo que autorreparar.py no pudo resolver hoy entra como problema y lo toma el reparador 04:00.
    try:
        pend = [json.loads(l) for l in open(os.path.join(L, 'autorreparacion-pendiente.jsonl'), encoding='utf-8') if l.strip()]
        pend = [f"{x['tarea']}: {x['detalle']}"[:180] for x in pend if x.get('fecha') == hoy]
        if pend: malos.append(('Autorreparacion-pendiente', pend[:4]))
    except OSError:
        pass
    rep = [f'# Salud de tareas automaticas {hoy}', '',
           f'Bien: {len(bien)} | Con problema: {len(malos)}', '']
    for n, p in malos:
        rep.append(f'- **{n}**'); rep += [f'  - {x}' for x in p]
    open(os.path.join(L, 'salud-tareas.md'), 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
    print('\n'.join(rep))

NO_REPARA = ('FALTA conectar',)  # pasos que solo puede dar Franco (un login suyo): no se mandan al reparador

def reparar():
    """Franco 2026-12-03: el vigilante no solo avisa, MANDA A ARREGLAR. 1 reparador por dia (tope), despues
    re-chequea; lo que siga mal lo canta recordatorios.py en el proximo chat (regla 75: otro chat lo toma)."""
    est = os.path.join(L, 'reparador-estado.json')
    try: hecho = json.load(open(est, encoding='utf-8')).get('fecha')
    except Exception: hecho = None
    md = open(os.path.join(L, 'salud-tareas.md'), encoding='utf-8').read()
    if 'Con problema: 0' in md or hecho == hoy: return
    lin = [l for l in md.splitlines() if l.strip().startswith('- ') and not any(x in l for x in NO_REPARA)]
    if not any(l.startswith('  - ') for l in lin): return  # solo quedan pasos de Franco
    prompt = open(os.path.join(H, 'reparador.prompt.md'), encoding='utf-8').read().replace('{{HOY}}', hoy).replace('{{PROBLEMAS}}', chr(10).join(lin))
    json.dump({'fecha': hoy}, open(est, 'w', encoding='utf-8'))
    exe = os.path.expanduser('~/.local/bin/claude.exe')
    with open(os.path.join(L, 'reparador.log'), 'a', encoding='utf-8') as fh:
        fh.write(f'=== {hoy} reparador inicio' + chr(10)); fh.flush()
        try:
            subprocess.run([exe, '-p', '--permission-mode', 'auto'], input=prompt, text=True, encoding='utf-8',
                           stdout=fh, stderr=subprocess.STDOUT, timeout=90 * 60, cwd=os.path.expanduser('~/cerebro'))
        except Exception as e:
            fh.write(f'FALLO reparador: {type(e).__name__}: {e}' + chr(10))
        fh.write(f'=== {hoy} reparador fin' + chr(10))
    main()  # re-chequeo: el reporte de las 06:00 y el proximo chat ven el estado DESPUES del arreglo

if __name__ == '__main__':
    try:
        main()
        if '--reparar' in sys.argv: reparar()
    except Exception as e:
        msg = f'# Salud de tareas {hoy}' + chr(10)*2 + f'- **EL VIGILANTE FALLO**: {type(e).__name__}: {e}' + chr(10)
        open(os.path.join(L, 'salud-tareas.md'), 'w', encoding='utf-8').write(msg); print(msg); sys.exit(1)
