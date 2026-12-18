# tareas-ejecutable.py (2026-12-10, reparador de las 04:00). Regla 75: lo que corre solo se arregla solo.
# Causa: el Programador de tareas de Windows busca el programa de una tarea SOLO en el PATH del sistema.
# El lanzador de Python (py.exe) esta en el PATH del USUARIO, asi que una tarea cuyo programa es "py" o "py.exe"
# pelado NO arranca nunca: termina con codigo 2147942402 (0x80070002, archivo no encontrado) y no deja registro.
# Paso 3 veces: Cerebro-Migrar-CP2 (04/12), Cerebro-Cambio-Renov-IN-UA-GR y Cerebro-MenteEstoica-Activar-1012 (10/12).
# Que hace: mira el programa de cada tarea Cerebro-* activa y avisa de las que el Programador no va a encontrar.
#   --arreglar : a las que todavia NO corrieron (proxima corrida en el futuro) les pone la ruta completa y relee.
#                Las que ya pasaron su hora NO se tocan (editarlas podria dispararlas): solo se avisan.
#   --json     : salida {tarea: mensaje} para salud-tareas.py.
# Lo llaman: salud-tareas.py (04:00) y gerente/vigilante.py (cada 5 min). Registro: logs/tareas-ejecutable.log.
# Al crear una tarea nueva: programa = powershell.exe o la ruta completa de py.exe, nunca "py" pelado.
import subprocess, json, os, sys, shutil, datetime, winreg

H = os.path.dirname(os.path.abspath(__file__)); LOG = os.path.join(H, 'logs', 'tareas-ejecutable.log')
EXT = ('', '.exe', '.cmd', '.bat', '.com')
LANZADOR = os.path.expandvars(r'%LOCALAPPDATA%\Programs\Python\Launcher\py.exe')


def ps(cmd, t=60):
    r = subprocess.run(['powershell', '-NoProfile', '-Command', cmd], capture_output=True, text=True, encoding='utf-8',
                       errors='replace', timeout=t, stdin=subprocess.DEVNULL)
    return r.stdout.strip(), r.stderr.strip()


def carpetas_sistema():
    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r'SYSTEM\CurrentControlSet\Control\Session Manager\Environment') as k:
        crudo = winreg.QueryValueEx(k, 'Path')[0]
    win = os.environ.get('SystemRoot', r'C:\Windows')
    c = [os.path.expandvars(x.strip()) for x in crudo.split(';') if x.strip()]
    return c + [os.path.join(win, 'System32'), win]


def lo_encuentra(exe, carpetas):
    """True si el Programador puede arrancar este programa (ruta completa que existe, o nombre que esta en el PATH del sistema)."""
    e = os.path.expandvars(exe.strip().strip('"'))
    if not e: return True
    if os.sep in e or '/' in e or ':' in e:
        return os.path.exists(e)
    return any(os.path.exists(os.path.join(c, e + x)) for c in carpetas for x in EXT)


def ruta_completa(exe):
    e = exe.strip().strip('"')
    w = shutil.which(e)
    if w and 'WindowsApps' not in w: return w
    if e.lower() in ('py', 'py.exe') and os.path.exists(LANZADOR): return LANZADOR
    return None


def tareas():
    out, err = ps("Get-ScheduledTask | ? {$_.TaskName -like 'Cerebro*' -and $_.State -ne 'Disabled'} | % { $i=$_|Get-ScheduledTaskInfo;"
                  " [pscustomobject]@{n=$_.TaskName; e=@($_.Actions | % { [string]$_.Execute });"
                  " next=$(if($i.NextRunTime){$i.NextRunTime.ToString('yyyy-MM-dd HH:mm:ss')}else{''})} } | ConvertTo-Json -Depth 4")
    if not out: raise RuntimeError('no pude leer el Programador de tareas: ' + err[:200])
    j = json.loads(out); return j if isinstance(j, list) else [j]


def anotar(t):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {t}\n")


def main():
    arreglar = '--arreglar' in sys.argv
    carp = carpetas_sistema(); ahora = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'); rotas = {}
    for t in tareas():
        ej = t['e'] if isinstance(t['e'], list) else [t['e']]
        for exe in [x for x in ej if x and not lo_encuentra(x, carp)]:
            nueva = ruta_completa(exe); futura = bool(t['next']) and t['next'] > ahora
            if arreglar and nueva and futura:
                n = t['n'].replace("'", "''")
                ps(f"$t=Get-ScheduledTask -TaskName '{n}'; foreach($a in $t.Actions){{ if($a.Execute -eq '{exe}'){{ $a.Execute='{nueva}' }} }};"
                   f" Set-ScheduledTask -InputObject $t | Out-Null")
                leido, _ = ps(f"(Get-ScheduledTask -TaskName '{n}').Actions | % {{ $_.Execute }}")
                if nueva.lower() in leido.lower():
                    anotar(f"ARREGLADA {t['n']}: programa '{exe}' -> '{nueva}' (proxima corrida {t['next']})"); continue
                anotar(f"NO PUDE ARREGLAR {t['n']}: sigue con '{exe}'")
            rotas[t['n']] = (f"no va a arrancar: el Programador no encuentra '{exe}' (poner la ruta completa"
                             + (f": {nueva}" if nueva else "") + ")")
    if '--json' in sys.argv: print(json.dumps(rotas, ensure_ascii=False))
    else: print('\n'.join(f"ROTA {k}: {v}" for k, v in rotas.items()) or 'OK: el Programador encuentra el programa de todas las tareas Cerebro-*')


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        anotar(f"FALLO tareas-ejecutable: {type(e).__name__}: {e}"); print(f"FALLO tareas-ejecutable: {type(e).__name__}: {e}"); sys.exit(1)
