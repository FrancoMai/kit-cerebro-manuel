"""Volumen de musica suave para anuncios (Franco 2026-11-19).
Musica base baja; en frases clave baja solo ~-7 dB (no silencio) con rampas
de 0,6 s en curva coseno (sin saltos); cierre sube suave a x1,8 en 1,2 s.
Uso: expr = volumen_expr(claves, fin_voz)  ->  volume='<expr>':eval=frame
"""
import os
BASE = float(os.environ.get('MV', '0.05'))      # 2026-11-19: mas baja (antes 0.06)
DUCK = float(os.environ.get('KM', '0.55'))      # 2026-11-19: baja ~-5 dB, sutil (antes 0.45)
RAMPA = float(os.environ.get('RAMPA', '1.2'))   # segundos de transicion
CIERRE = float(os.environ.get('CIERRE', '1.5')) # antes x3.5 de golpe

def _env(a, b, r):
    # 0 fuera, 1 dentro de [a,b], con bordes coseno de r segundos
    sube = f"(0.5-0.5*cos(PI*clip((t-({a}-{r}))/{r},0,1)))"
    baja = f"(0.5-0.5*cos(PI*clip((({b}+{r})-t)/{r},0,1)))"
    return f"min({sube},{baja})"

def volumen_expr(claves, fin_voz, base=BASE, duck=DUCK, r=RAMPA, cierre=CIERRE):
    d = '0'
    for a, b in claves:
        d = f"max({d},{_env(a, b, r)})"
    fin = f"(0.5-0.5*cos(PI*clip((t-{fin_voz})/2.0,0,1)))"
    return f"{base}*(1-(1-{duck})*{d})*(1+({cierre}-1)*{fin})"
