"""Hook PostToolUse (Franco, 2026-12-11): revisa cada script .py/.ps1 de ~/herramientas
apenas se edita (por Edit, Write, Bash o PowerShell) y avisa si quedo roto.

Leccion 2026-12-03-editar-scripts-con-heredoc-rompe-escapes (recurrencia 3): sed y
heredocs rompen rutas de Windows y saltos de linea en silencio.

Revisa: (1) Python compila (ast.parse); (2) PowerShell parsea sin errores;
(3) caracteres de control sueltos (\\f, \\b, etc.: sintoma de escape roto);
(4) ruta de Windows sin barra tras la unidad (C, dos puntos y letras pegadas), que el parser no ve.
Arreglo SOLO (Franco 2026-12-11): el aviso le ordena a Claude arreglarlo en el acto, sin preguntar,
con la causa raiz y probando que el script haga lo que debe; el hook vuelve a revisar tras cada
arreglo, asi que el lazo sigue hasta que quede limpio.
Solo mira archivos cambiados desde la ultima revision. Nunca bloquea la accion ya
hecha: devuelve exit 2 con el detalle para que Claude lo arregle en el acto.
Si el hook mismo falla, sale 0 en silencio (nunca traba el trabajo).
"""
import ast, json, os, re, subprocess, sys, time
from pathlib import Path

RAIZ = Path(os.environ.get("HOOK_SCRIPT_ROTO_RAIZ", str(Path.home() / "herramientas")))
ESTADO = RAIZ / "logs" / "hook-script-roto-estado.json"
SALTAR = {"node_modules", ".venv", "venv", "perfil", "__pycache__", "logs", ".git"}
CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
RUTA_ROTA = re.compile(r"[\"'][A-Za-z]:[A-Za-z]{3,}")


def archivos():
    for dp, dn, fn in os.walk(RAIZ):
        dn[:] = [d for d in dn if d not in SALTAR]
        for f in fn:
            if f.endswith((".py", ".ps1")):
                yield Path(dp) / f


def main():
    try:
        datos = json.load(sys.stdin)
    except Exception:
        datos = {}
    if datos.get("tool_name") not in ("Edit", "Write", "MultiEdit", "Bash", "PowerShell"):
        return 0
    try:
        visto = json.loads(ESTADO.read_text(encoding="utf-8"))
    except Exception:
        visto = {}
    primera = not visto
    cambiados = []
    for p in archivos():
        try:
            m = p.stat().st_mtime
        except OSError:
            continue
        k = str(p)
        if visto.get(k) != m:
            visto[k] = m
            if not primera:
                cambiados.append(p)
    ESTADO.parent.mkdir(exist_ok=True)
    ESTADO.write_text(json.dumps(visto), encoding="utf-8")
    if not cambiados:
        return 0

    fallas, ps1 = [], []
    for p in cambiados:
        try:
            t = p.read_text(encoding="utf-8-sig")
        except Exception:
            continue
        if CTRL.search(t):
            n = t[:CTRL.search(t).start()].count("\n") + 1
            fallas.append(f"{p.name}:{n} caracter de control suelto (escape roto)")
        for mm in RUTA_ROTA.finditer(t):
            n = t[:mm.start()].count("\n") + 1
            fallas.append(f"{p.name}:{n} ruta de Windows rota ({mm.group(0)}...)")
        if p.suffix == ".py":
            try:
                ast.parse(t)
            except SyntaxError as e:
                fallas.append(f"{p.name}:{e.lineno} Python no compila: {e.msg}")
        else:
            ps1.append(str(p))
    if ps1:
        cmd = ("foreach($f in $args){$e=$null;$t=$null;"
               "[void][System.Management.Automation.Language.Parser]::ParseFile($f,[ref]$t,[ref]$e);"
               "foreach($x in $e){Write-Output ((Split-Path $f -Leaf)+':'+$x.Extent.StartLineNumber+' PowerShell: '+$x.Message)}}")
        try:
            lista = ",".join("'" + x.replace("'", "''") + "'" for x in ps1)
            r = subprocess.run(["powershell", "-NoProfile", "-Command",
                                "& {" + cmd + "} " + lista.replace(",", " ")],
                               capture_output=True, text=True, timeout=30)
            fallas += [l for l in r.stdout.splitlines() if l.strip()]
        except Exception:
            pass
    if fallas:
        print("SCRIPT ROTO tras la ultima edicion:\n- " + "\n- ".join(fallas[:10]) + "\n"
              "ARREGLALO AHORA, SOLO, SIN PREGUNTARLE A FRANCO (Franco 2026-12-11):\n"
              "1) Causa raiz: que herramienta lo rompio (sed, heredoc, escape) y que quiso decir el texto original "
              "(ej. caracter de control en regex cruda = era \\b; 'C:' pegado a letras = ruta con barras perdidas).\n"
              "2) Arreglo con Edit (no sed/heredoc) o variable Join-Path para rutas; respaldo .bak-FECHA antes si el "
              "script ya existia.\n"
              "3) Prueba real: compila/parsea Y el script hace lo que debe (correr la funcion, la regex contra un "
              "texto de ejemplo, el comando en seco). Este hook revisa de nuevo solo tras tu arreglo.\n"
              "4) Si es un error repetido, mejorar la herramienta o la leccion "
              "2026-12-03-editar-scripts-con-heredoc-rompe-escapes para que no vuelva.",
              file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)
