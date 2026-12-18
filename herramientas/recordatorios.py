#!/usr/bin/env python3
"""Recordatorios del cerebro — hook de SessionStart.

Se ejecuta solo, al abrir cada chat de Claude Code, y le dice al agente qué
está pendiente ANTES de que el humano escriba nada. El humano no tiene que
acordarse de ningún comando: el sistema se lo canta.

Qué mira (si algo no existe, omite esa línea y NO falla):
  ~/fuentes/{mentorias,productos,llamadas}/  material crudo sin minar
  ~/cerebro/00-inbox/ y 01-diario/           capturas sin destilar
  ~/cerebro/JARDIN.md                        días desde la última curaduría
  ~/cerebro/HOT.md                           hilos abiertos

Es la versión portable (sin depender de pipelines propios de una máquina
concreta): corre igual en
macOS, Linux y Windows, porque es Python y no bash.

Salida: texto plano a stdout. Si no hay nada que reportar, no imprime nada
(un hook que habla de más se vuelve ruido y se deja de leer).
"""

from __future__ import annotations  # que ande en el Python 3.9 que trae macOS


import os
import subprocess
import sys
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

# Windows: con la salida redirigida (así la lee Claude Code) Python escribe en
# cp1252: revienta al imprimir ✓ o →, y lee mal (o se cae) con el texto en UTF-8.
for _flujo in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _flujo.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


HOME = Path.home()
CEREBRO = HOME / "cerebro"
FUENTES = HOME / "fuentes"

# La fecha del cerebro va siempre en la misma zona horaria, este donde este el
# humano (Argentina por defecto; cambiala por la tuya y que coincida con CLAUDE.md).
ARG = timezone(timedelta(hours=-3))

# Extensiones que cuentan como material minable.
MINABLES = {".md", ".txt", ".pdf", ".csv", ".json", ".vtt", ".srt"}


def dias_desde(path: Path) -> int | None:
    """Días desde la última modificación. None si no existe."""
    try:
        mtime = datetime.fromtimestamp(path.stat().st_mtime, tz=ARG)
        return (datetime.now(ARG) - mtime).days
    except OSError:
        return None


def sin_minar(carpeta: Path) -> list[str]:
    """Archivos crudos en la raíz de la carpeta (lo que está en procesado/ ya se minó)."""
    if not carpeta.is_dir():
        return []
    out = []
    try:
        for f in sorted(carpeta.iterdir()):
            if f.is_file() and f.suffix.lower() in MINABLES and not f.name.startswith("."):
                out.append(f.name)
    except OSError:
        return []
    return out


def capturas_sin_destilar() -> int:
    """Notas crudas en inbox/diario esperando destilación."""
    n = 0
    for sub in ("00-inbox", "01-diario"):
        d = CEREBRO / sub
        if not d.is_dir():
            continue
        try:
            n += sum(1 for f in d.iterdir() if f.suffix == ".md" and not f.name.startswith("."))
        except OSError:
            pass
    return n


def hilos_abiertos() -> list[str]:
    """Las líneas de HOT.md bajo '## Hilos abiertos', si existe la sección."""
    hot = CEREBRO / "HOT.md"
    if not hot.is_file():
        return []
    try:
        lineas = hot.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return []
    out, dentro = [], False
    for l in lineas:
        if l.strip().lower().startswith("## hilos abiertos"):
            dentro = True
            continue
        if dentro:
            if l.startswith("## "):
                break
            if l.strip():
                out.append(l.rstrip())
    return out[:20]


def kit_atrasado() -> int:
    """Cuántos cambios del kit hay en GitHub que esta máquina todavía no instaló.

    El instalador deja en ~/herramientas/.kit-origen la carpeta clonada. Se
    consulta GitHub como mucho cada 12 h (el resto de las veces se usa lo último
    que se bajó) y con tope de tiempo: un chat jamás espera a la red. Sin
    credenciales o sin red, devuelve 0 y no dice nada."""
    try:
        kit = Path((HOME / "herramientas" / ".kit-origen").read_text(encoding="utf-8").strip())
    except OSError:
        return 0
    if not (kit / ".git").is_dir():
        return 0
    marca = HOME / "herramientas" / "logs" / ".kit-ultima-consulta"
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    try:
        if not marca.exists() or time.time() - marca.stat().st_mtime > 12 * 3600:
            marca.parent.mkdir(parents=True, exist_ok=True)
            marca.write_text(str(time.time()), encoding="utf-8")
            subprocess.run(["git", "-C", str(kit), "fetch", "--quiet"], env=env,
                           capture_output=True, timeout=8)
        try:  # versiones que Franco decidio no instalar (.kit-rechazado): no se vuelven a proponer
            rech = (HOME / "herramientas" / ".kit-rechazado").read_text(encoding="utf-8")
            u = subprocess.run(["git", "-C", str(kit), "rev-parse", "@{u}"], env=env, capture_output=True, text=True, timeout=5).stdout.strip()
            if u and u in rech:
                return 0
        except OSError:
            pass
        r = subprocess.run(["git", "-C", str(kit), "rev-list", "--count", "HEAD..@{u}"],
                           env=env, capture_output=True, text=True, timeout=5)
        return int(r.stdout.strip() or 0) if r.returncode == 0 else 0
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return 0



def revisiones_meta_vencidas() -> list[str]:
    """Lineas '- [ ] revisar YYYY-MM-DD | ...' de 02-notas/registro-pruebas-meta-ads.md ya vencidas
    (personalizacion del dueno, 2026-10-15: re-fusionar despues de cada /actualizar)."""
    reg = CEREBRO / "02-notas" / "registro-pruebas-meta-ads.md"
    if not reg.is_file():
        return []
    hoy = datetime.now(ARG).strftime("%Y-%m-%d")
    out = []
    try:
        for l in reg.read_text(encoding="utf-8", errors="replace").splitlines():
            l = l.strip()
            if l.startswith("- [ ] revisar "):
                fecha = l[len("- [ ] revisar "):][:10]
                if fecha <= hoy:
                    out.append(l[:160])
    except OSError:
        return []
    return out

def main() -> int:
    partes = []
    hoy = datetime.now(ARG)
    partes.append(
        f"FECHA: hoy es {hoy:%Y-%m-%d %H:%M} (hora de Argentina, la que rige el cerebro).\n"
    )

    # 0. Hay una versión nueva del kit: que la instale Claude, no el humano
    n_kit = kit_atrasado()
    if n_kit:
        partes.append(
            f"HAY UNA VERSIÓN NUEVA DEL KIT DEL CEREBRO ({n_kit} cambio(s) sin instalar).\n"
            "Decíselo al dueño en una línea y, salvo que esté apurado con otra cosa,\n"
            "corré vos el procedimiento de /actualizar (es seguro: no toca sus notas\n"
            "ni su perfil). Al terminar, que abra un chat nuevo.\n"
        )

    # 1. Material crudo esperando /minar
    pendientes = []
    for nombre in ("mentorias", "productos", "llamadas"):
        archivos = sin_minar(FUENTES / nombre)
        if archivos:
            pendientes.append((nombre, archivos))
    if pendientes:
        total = sum(len(a) for _, a in pendientes)
        partes.append(f"MATERIAL CRUDO SIN MINAR: {total} archivo(s) en ~/fuentes/.")
        for nombre, archivos in pendientes:
            muestra = ", ".join(archivos[:4])
            extra = f" (+{len(archivos)-4} más)" if len(archivos) > 4 else ""
            partes.append(f"  - {nombre}/: {muestra}{extra}")
        partes.append("Si le sirve ahora, ofrecerle destilarlo: /minar <carpeta>\n")

    # 2. Capturas crudas sin destilar
    n_cap = capturas_sin_destilar()
    if n_cap:
        partes.append(
            f"CAPTURAS SIN DESTILAR: {n_cap} archivo(s) en 00-inbox/ o 01-diario/.\n"
            "Son texto humano crudo: se destila AL LADO, nunca se sobrescribe.\n"
        )

    # 3. Jardinero dormido
    d = dias_desde(CEREBRO / "JARDIN.md")
    if d is not None and d >= 14:
        partes.append(f"Hace {d} días que no corre el jardinero: /jardin\n")

    # 3b. Revisiones de pruebas de Meta Ads vencidas (protocolo de aprendizaje)
    vencidas = revisiones_meta_vencidas()
    if vencidas:
        try:  # 2026-12-03 (Franco): se cierran solas EN EL MOMENTO, con numeros reales, en segundo plano
            subprocess.Popen([sys.executable, str(HOME / "herramientas" / "cerrar-revisiones.py")],
                             stdout=open(HOME / "herramientas" / "logs" / "cerrar-revisiones.log", "a"),
                             stderr=subprocess.STDOUT, creationflags=getattr(subprocess, "DETACHED_PROCESS", 0))
            partes.append("(cerrar-revisiones.py ya las esta cerrando solo con numeros; vos completa el analisis si hace falta)")
        except Exception:
            pass
        partes.append(f"REVISIONES DE META ADS VENCIDAS ({len(vencidas)}): correlas sin que te lo pidan")
        partes.append("segun [[protocolo-aprendizaje-meta-ads]] y contale al dueno el veredicto en pocas palabras.")
        partes.extend(vencidas)
        partes.append("")

    # 4. Hilos abiertos
    hilos = hilos_abiertos()
    if hilos:
        partes.append("HILOS ABIERTOS (HOT.md):")
        partes.extend(hilos)
        partes.append("")

    # 5. La línea fija: el único hábito manual que queda
    partes.append(
        "Al cerrar esta sesión, si salió algo nuevo del negocio (una decisión, un\n"
        "criterio, un hallazgo, un avance), guardalo con /orden. Es el único hábito\n"
        "manual del sistema."
    )

    try:  # 2026-12-03: MEMORY.md solo se lee hasta 25 KB (doc oficial): pasado eso, lo del final se pierde callado
        mm = HOME / ".claude" / "projects" / "c--Users-franc-cerebro" / "memory" / "MEMORY.md"
        kb = mm.stat().st_size / 1024
        if kb > 15:
            partes.append(f"MEMORY.md pesa {kb:.1f} KB (tope 15 KB, regla GUARDAR SIN ENGORDAR; lectura corta a 25 KB): antes de sumar recuerdos, agrupa lineas que repiten CLAUDE.md.\n")
    except OSError:
        pass
    try:  # 2026-12-03 GUARDAR SIN ENGORDAR: topes de CLAUDE.md e INDEX de lecciones
        for _ruta, _tope in ((HOME / "cerebro" / "CLAUDE.md", 40), (HOME / "cerebro" / "04-lecciones" / "INDEX.md", 40)):
            _kb = _ruta.stat().st_size / 1024
            if _kb > _tope:
                partes.append(f"{_ruta.name} pesa {_kb:.1f} KB (tope {_tope} KB, regla GUARDAR SIN ENGORDAR): compactar antes de sumar; lo viejo textual a la nota de detalle, nunca se borra.\n")
    except OSError:
        pass
    try:  # 2026-12-03: tareas automaticas con error real (salud-tareas.py, corre con el reporte 06:00)
        sp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "salud-tareas.md")
        st = open(sp, encoding="utf-8").read()
        if "Con problema: 0" not in st:
            partes.append("TAREAS AUTOMATICAS CON ERROR REAL (arreglalas sin que Franco lo pida, regla 75):\n"
                          + st.split("\n", 2)[-1].strip())
    except Exception:
        pass
    texto = "\n".join(partes).strip()
    if texto:
        print("RECORDATORIOS DEL CEREBRO (automáticos al abrir la sesión). Si algo")
        print("le sirve AHORA, decírselo de entrada en una línea, sin listar todo.")
        print("Si no viene al caso con lo que pregunta, callárselo.\n")
        print(texto)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        # Un hook JAMÁS puede romper el arranque de una sesión. Falla en silencio.
        sys.exit(0)
