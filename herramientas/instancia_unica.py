"""instancia_unica.py - candado de instancia unica para todo proceso de larga vida o periodico (Franco 2026-12-14).
Regla: todo proceso de larga vida = instancia unica + guardia (ficha-regla-forma-trabajo).
Uso, primera linea del programa:
    import instancia_unica; instancia_unica.tomar("vigilante")      # si ya hay otro vivo, este sale en silencio (exit 0)
El candado es un archivo logs/instancias/<nombre>.lock bloqueado por el sistema mientras el proceso vive (msvcrt): si el
proceso muere, Windows lo suelta solo (nunca queda un candado huerfano). Adentro queda el PID para verlo a mano.
Los servidores con puerto (torre 8787, globo, telegram-escucha 47653) ya son unicos por puerto exclusivo; el guardia
(gerente/guardia_duplicados.py, cada 5 min en el vigilante) barre lo que se escape."""
import os, sys, time

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "instancias")
_vivos = []


def tomar(nombre, salir=True):
    os.makedirs(DIR, exist_ok=True)
    f = open(os.path.join(DIR, nombre + ".lock"), "a+")
    try:
        if os.name == "nt":
            import msvcrt
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        f.close()
        if salir:
            sys.exit(0)
        return False
    try:   # PID visible (bytes >= 1; el byte 0 es el bloqueado)
        with open(os.path.join(DIR, nombre + ".pid"), "w") as p:
            p.write(f"{os.getpid()} {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    except OSError:
        pass
    _vivos.append(f)   # mantener abierto toda la vida del proceso
    return True


if __name__ == "__main__":   # prueba: py -3 instancia_unica.py prueba 30  (la segunda copia sale al instante)
    tomar(sys.argv[1] if len(sys.argv) > 1 else "prueba")
    print("tengo el candado", os.getpid(), flush=True)
    time.sleep(int(sys.argv[2]) if len(sys.argv) > 2 else 30)
