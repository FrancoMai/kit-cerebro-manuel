"""Candado de guardado del cerebro (Franco, 2026-12-11).

Permite correr /orden, /aprende y /jardin en muchos chats a la vez sin pisarse:
la parte lenta (pensar, notas nuevas propias) corre en paralelo; solo los
archivos COMPARTIDOS (HOT, MOCs, INDEX, diario, registros) y el commit van en fila.

Uso:
  py -3 ~/herramientas/orden-candado.py tomar --chat ID [--espera 900]
  py -3 ~/herramientas/orden-candado.py liberar --chat ID
  py -3 ~/herramientas/orden-candado.py estado
  py -3 ~/herramientas/orden-candado.py reponer   (tras /actualizar)

El candado es una carpeta en .git (no se commitea). Se crea de forma atomica
(mkdir), asi dos chats nunca lo toman a la vez. Se vence solo a los 10 min
(chat colgado). 'tomar' espera su turno reintentando cada 5 s.
"""
import argparse, json, os, shutil, sys, time
from pathlib import Path

VAULT = Path.home() / "cerebro"
LOCK = VAULT / ".git" / "orden-candado"
INFO = LOCK / "dueno.json"
VENCE = 600  # segundos
NN = chr(10) * 2


def leer():
    try:
        return json.loads(INFO.read_text(encoding="utf-8"))
    except Exception:
        return None


def vencido():
    try:
        lim = (leer() or {}).get("vence", VENCE)
        return time.time() - LOCK.stat().st_mtime > lim
    except FileNotFoundError:
        return False


def tomar(chat, espera, vence=VENCE):
    fin = time.time() + espera
    avisado = False
    while True:
        try:
            LOCK.mkdir()
            INFO.write_text(json.dumps({"chat": chat, "desde": time.time(), "vence": vence}), encoding="utf-8")
            print(f"TOMADO por {chat}. Releer los archivos compartidos ANTES de editarlos.")
            return 0
        except FileExistsError:
            d = leer() or {}
            if d.get("chat") == chat:
                os.utime(LOCK)
                print(f"YA ERA TUYO ({chat}), renovado.")
                return 0
            if vencido():
                shutil.rmtree(LOCK, ignore_errors=True)
                print(f"Candado vencido de {d.get('chat')} liberado.")
                continue
            if time.time() > fin:
                print(f"OCUPADO por {d.get('chat')} tras {espera}s. Reintentar.")
                return 2
            if not avisado:
                print(f"En fila: guarda {d.get('chat')}. Espero mi turno...", flush=True)
                avisado = True
            time.sleep(5)


def liberar(chat):
    d = leer()
    if not LOCK.exists():
        print("No habia candado.")
        return 0
    if d and d.get("chat") != chat:
        print(f"NO es tuyo (es de {d.get('chat')}). No se toca.")
        return 1
    shutil.rmtree(LOCK, ignore_errors=True)
    print("LIBERADO.")
    return 0


def reponer():
    """Tras /actualizar: vuelve a poner el bloque CANDADO-ORDEN si el kit lo borro."""
    cmd = Path.home() / ".claude" / "commands"
    bak = sorted(cmd.glob("orden.md.respaldo-*"))
    bloque = None
    for f in [cmd / "orden.md"] + bak[::-1]:
        s = f.read_text(encoding="utf-8")
        if "**CANDADO-ORDEN" in s:
            i = s.index("**CANDADO-ORDEN"); bloque = s[i:s.index(NN, i) + 2]; break
    if not bloque:
        print("ERROR: no encontre el bloque en ningun respaldo"); return 1
    for nombre, ancla in [("orden.md", "5. Actualiza los MOCs"), ("aprende.md", "7. Commit sem"), ("jardin.md", None)]:
        f = cmd / nombre
        s = f.read_text(encoding="utf-8")
        if "CANDADO-ORDEN" in s:
            print(f"{nombre}: ya estaba"); continue
        s = s.replace(ancla, bloque + ancla, 1) if ancla and ancla in s else s.rstrip() + NN + bloque
        f.write_text(s, encoding="utf-8"); print(f"{nombre}: REPUESTO")
    return 0


def estado():
    if not LOCK.exists():
        print("LIBRE")
    else:
        d = leer() or {}
        print(f"OCUPADO por {d.get('chat')} hace {int(time.time()-LOCK.stat().st_mtime)}s"
              + (" (VENCIDO)" if vencido() else ""))
    return 0


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("accion", choices=["tomar", "liberar", "estado", "reponer"])
    p.add_argument("--chat", default=os.environ.get("CLAUDE_CODE_SESSION_ID", "sin-id"))
    p.add_argument("--espera", type=int, default=900)
    p.add_argument("--vence", type=int, default=VENCE, help="segundos hasta vencer (tareas largas)")
    a = p.parse_args()
    sys.exit({"tomar": lambda: tomar(a.chat, a.espera, a.vence),
              "liberar": lambda: liberar(a.chat),
              "estado": estado, "reponer": reponer}[a.accion]())
