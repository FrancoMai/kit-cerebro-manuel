# markets-calc.py (2026-12-03). Calcula y VERIFICA precios de Markets sin que la IA haga cuentas.
# Causa: el bot de Markets (IA) cargo el mismo valor para todos los bonos (CHF 22, NOK 280 c/u) 5 veces
# aunque el prompt lo explicaba. Las cuentas las hace este script; la IA solo copia el resultado.
# Uso:
#   py -3 markets-calc.py convertir EUR CHF 9 6.49 5.49        -> valores redondos en CHF, en el mismo orden
#   py -3 markets-calc.py verificar EUR CHF 9:8.5 6.49:6 5.49:5 -> OK o FALLA por item (origen:cargado)
# Cotizacion: frankfurter.app (BCE); si la moneda no esta, open.er-api.com. Sale 1 sola linea por item.
import sys, json, urllib.request

def tasa(o, d):
    if o == d: return 1.0
    for url, k in ((f'<URL>', 'rates'),
                   (f'<URL>', 'rates')):
        try:
            j = json.load(urllib.request.urlopen(url, timeout=20))
            if d in j.get(k, {}): return float(j[k][d])
        except Exception:
            pass
    sys.exit(f'SIN COTIZACION {o}->{d}: no cargar nada, reintentar')

def redondo(v):
    # escalones redondos segun magnitud: 8.5, 6, 105, 1.290, 129.000
    if v < 10: p = 0.5
    elif v < 100: p = 1
    elif v < 1000: p = 5
    elif v < 10000: p = 10
    elif v < 100000: p = 100
    else: p = 1000
    r = round(v / p) * p
    return int(r) if r == int(r) else r

def main(a):
    if len(a) < 4: sys.exit(__doc__ or 'ver encabezado')
    modo, o, d = a[0], a[1].upper(), a[2].upper()
    t = tasa(o, d)
    print(f'tasa {o}->{d} = {t:.4f}')
    falla = 0
    for x in a[3:]:
        if modo == 'convertir':
            v = float(x); print(f'{v} {o} -> {redondo(v * t)} {d}')
        else:
            orig, carg = (float(y) for y in x.split(':'))
            esperado = orig * t
            desvio = abs(carg - esperado) / esperado if esperado else 1
            ok = desvio <= 0.25
            falla += not ok
            print(f"{'OK   ' if ok else 'FALLA'} {orig} {o} -> cargado {carg} {d} (esperado ~{redondo(esperado)}, desvio {desvio:.0%})")
    if modo == 'verificar':
        print('VEREDICTO:', 'OK' if not falla else f'FALLA en {falla} item(s): corregir antes de cerrar')
        sys.exit(1 if falla else 0)

if __name__ == '__main__':
    main(sys.argv[1:])
