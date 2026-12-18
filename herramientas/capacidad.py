"""capacidad.py - SIN LIMITES FIJOS (Franco 2026-12-14): el limite de trabajadores en paralelo lo pone la PC, no un numero.
Se lanza otro trabajador mientras la PC aguante sin perder calidad: RAM libre >= RAM_MIN_MB y CPU < CPU_MAX %.
Si la PC empieza a fallar (RAM baja o CPU saturada), se frena solo hasta que se libere. Medido con psutil.
Uso: py -3 capacidad.py  -> imprime 'si' o 'no' y el motivo.  En codigo: from capacidad import hay_lugar"""
import psutil
RAM_MIN_MB = 2500   # cada trabajador claude + MCP usa ~0,6-1 GB; dejar margen para Windows (PC de 31 GB, 16 nucleos)
CPU_MAX = 85


def hay_lugar():
    ram = psutil.virtual_memory().available // 2**20
    cpu = psutil.cpu_percent(interval=2)
    ok = ram >= RAM_MIN_MB and cpu < CPU_MAX
    return ok, f"RAM libre {ram} MB (min {RAM_MIN_MB}), CPU {cpu:.0f}% (max {CPU_MAX})"


if __name__ == "__main__":
    ok, m = hay_lugar()
    print("si" if ok else "no", m)
