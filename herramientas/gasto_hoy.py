"""gasto_hoy.py - UNA sola fuente del gasto Meta de HOY por cuenta (Franco 2026-12-14).

Antes: la torre pedia insights por campana cada 60 s (3 cuentas) y el globo su propio insights por pais cada 4 min,
cada uno por su lado. Ahora: 1 llamada por cuenta (level=campaign + breakdowns=country, date_preset=today, fields
minimos) cada N minutos, guardada en logs/gasto-hoy.json, que leen torre, globo y quien lo necesite.
- Refresco perezoso: lo dispara quien lee, con candado entre procesos (nunca dos refrescos a la vez).
- Pasa por meta_ads._pedir: respeta el enfriamiento en disco, el espaciado, el libro y lee los encabezados de uso
  (X-Business-Use-Case-Usage, x-fb-ads-insights-throttle, x-app-usage).
- Ritmo segun el uso que informa Meta: <50% cada 5 min; 50-74% cada 10 min; >=75% cada 20 min; freno = espera al fin.
- Si Meta frena, se devuelve la ULTIMA cifra buena con su hora (nunca error en la tarjeta).
    py -3 gasto_hoy.py            muestra la foto (refresca si toca)
    py -3 gasto_hoy.py --forzar   refresca ya (respeta el freno)"""
import os, sys, json, time, datetime as dt

H = os.path.dirname(os.path.abspath(__file__))
if H not in sys.path:
    sys.path.insert(0, H)
ARCH = os.path.join(H, "logs", "gasto-hoy.json")
CANDADO = ARCH + ".lock"
CUENTAS = ["act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>"]   # Franco 2026-12-18: TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O (CP CEREBRO y CP2 deshabilitadas: hoy no gastan)
BASE_S = 300


def _leer():
    try:
        return json.load(open(ARCH, encoding="utf-8"))
    except Exception:
        return {"cuentas": {}}


def _escribir(d):
    tmp = ARCH + ".tmp"
    json.dump(d, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
    os.replace(tmp, ARCH)


def _tomar():
    """Candado entre procesos sin espera: True si este proceso refresca."""
    try:
        fd = os.open(CANDADO, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(os.getpid()).encode()); os.close(fd)
        return True
    except FileExistsError:
        try:
            if time.time() - os.path.getmtime(CANDADO) > 180:   # candado huerfano (proceso muerto)
                os.remove(CANDADO)
                return _tomar()
        except OSError:
            pass
        return False


def _soltar():
    try:
        os.remove(CANDADO)
    except OSError:
        pass


def _intervalo(pico):
    return 1200 if pico >= 75 else 600 if pico >= 50 else BASE_S


def refrescar(forzar=False):
    d = _leer()
    ahora = time.time()
    if not forzar and ahora < d.get("proximo", 0):
        return d
    if not _tomar():
        return d
    try:
        import meta_ads as m
        pico, err = 0, None
        for viejo in [k for k in d.get("cuentas", {}) if k not in CUENTAS]:   # Franco 2026-12-18: cuentas viejas fuera de la foto de hoy
            d["cuentas"].pop(viejo, None)
        for act in CUENTAS:
            try:
                filas, p = [], {"level": "campaign", "breakdowns": "country", "date_preset": "today",
                               "fields": "campaign_id,campaign_name,spend", "limit": 500}
                for _ in range(10):
                    r = m._pedir("GET", f"{act}/insights", p) or {}
                    filas += r.get("data", [])
                    pico = max(pico, int(m.ULTIMOS_LIMITES.get("_pico") or 0))
                    nx = (r.get("paging") or {}).get("cursors", {}).get("after")
                    if not nx or not (r.get("paging") or {}).get("next"):
                        break
                    p["after"] = nx
                camp, paises, dia = {}, {}, None
                for f in filas:
                    g = float(f.get("spend") or 0)
                    dia = f.get("date_start") or dia
                    c = camp.setdefault(f["campaign_id"], {"nombre": f.get("campaign_name", ""), "gasto": 0.0})
                    c["gasto"] = round(c["gasto"] + g, 2)
                    cc = f.get("country") or "??"
                    paises[cc] = round(paises.get(cc, 0) + g, 2)
                d["cuentas"][act] = {"dia": dia or dt.date.today().isoformat(), "campanas": camp, "paises": paises,
                                     "total": round(sum(paises.values()), 2), "t": time.time(),
                                     "hora": time.strftime("%H:%M")}
            except Exception as e:
                err = f"{act}: {type(e).__name__}: {str(e)[:140]}"
                if type(e).__name__ == "Enfriando" or "enfriamiento" in str(e).lower():
                    break
        espera = _intervalo(pico)
        if err:
            try:   # freno activo: no volver a intentar hasta que termine
                fr = json.load(open(os.path.join(H, "logs", "meta-ads-enfriamiento.json"), encoding="utf-8"))
                espera = max(espera, float(fr.get("hasta", 0)) - ahora + 5)
            except Exception:
                espera = max(espera, 600)
        d.update({"proximo": ahora + espera, "pico": pico, "error": err, "intento": time.strftime("%Y-%m-%d %H:%M:%S")})
        if not err:
            d["ok"] = time.strftime("%Y-%m-%d %H:%M:%S")
        _escribir(d)
        return d
    finally:
        _soltar()


def foto(refresco=True):
    """{cuentas:{act:{dia,campanas,paises,total,hora}}, ok, error, pico}. Solo cuentas con dia = hoy (hora local)."""
    d = refrescar() if refresco else _leer()
    hoy = dt.date.today().isoformat()
    d = dict(d)
    d["cuentas"] = {a: c for a, c in (d.get("cuentas") or {}).items() if c.get("dia") == hoy}
    d["hora"] = min((c["hora"] for c in d["cuentas"].values()), default=None)
    return d


if __name__ == "__main__":
    f = refrescar(forzar="--forzar" in sys.argv)
    for a, c in f.get("cuentas", {}).items():
        print(a, c["dia"], c["hora"], "total", c["total"], "campanas", len(c["campanas"]), "paises", len(c["paises"]))
    print("ok:", f.get("ok"), "| error:", f.get("error"), "| pico uso %:", f.get("pico"),
          "| proximo en", int(f.get("proximo", 0) - time.time()), "s")
