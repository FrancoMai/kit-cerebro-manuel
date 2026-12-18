"""reponer-blindaje.py - deja meta_ads.py enganchado a blindaje_meta.py (idempotente).
Por que: meta_ads.py viene del kit de Lautaro y /actualizar lo puede pisar; el blindaje de mejoras IA
(regla de Franco 2026-12-02) vive aparte y esto lo vuelve a enganchar solo. Lo corren escala-vuelta.ps1
(01:00) y /actualizar. Salida: YA / REPUESTO / ERROR."""
import os, re, sys
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "meta_ads.py")
s = open(F, encoding="utf-8").read()
DEF = ("\n\ndef _blindaje(metodo, ruta, cuerpo):  # BLINDAJE-MEJORAS-IA\n    import blindaje_meta\n"
       "    return blindaje_meta.blindar_pedido(metodo, ruta, cuerpo)\n")
LLAMADA = "    cuerpo = _blindaje(metodo, ruta, cuerpo)  # BLINDAJE-MEJORAS-IA (reponer-blindaje.py)\n"
cambio = False
if "def _blindaje(" not in s:
    i = s.index("\ndef _pedir(")
    s = s[:i] + DEF + s[i:]
    cambio = True
if "cuerpo = _blindaje(metodo, ruta, cuerpo)" not in s:
    m = re.search(r"\n(    _mirar_enfriamiento\(\)\n)", s[s.index("\ndef _pedir("):])
    if not m:
        print("ERROR: no encontre _mirar_enfriamiento() en _pedir"); sys.exit(1)
    k = s.index("\ndef _pedir(") + m.end()
    s = s[:k] + LLAMADA + s[k:]
    cambio = True
if cambio:
    open(F, "w", encoding="utf-8").write(s)
print("REPUESTO" if cambio else "YA")

# OJOS-9333 (Franco 2026-12-12): /actualizar pisaba ojos.py con el del kit (puerto 9222, perfil vacio
# chrome-ojos) y manos.py/ojos.py abrian un Chrome sin sesion pidiendo login de Impultienda/Claude.
import shutil as _sh, os as _os
_o = _os.path.expanduser("~/herramientas/ojos.py")
if "PUERTO = 9222" in open(_o, encoding="utf-8").read():
    _sh.copy(_o, _o + ".kit-pisado")
    _sh.copy(_o + ".blindado", _o)
    print("OJOS REPUESTO a 9333")
_m = _os.path.expanduser("~/.claude/skills/montar-impultienda/SKILL.md")
if _os.path.exists(_m) and "Iniciá sesión ahí" in open(_m, encoding="utf-8").read():
    _sh.copy(_m, _m + ".kit-pisado")
    _sh.copy(_os.path.expanduser("~/herramientas/montar-impultienda-SKILL.blindado.md"), _m)
    print("SKILL montar-impultienda REPUESTA (sin pedir login)")
