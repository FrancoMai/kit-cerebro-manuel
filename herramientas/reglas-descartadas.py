"""Detecta reglas DESCARTADAS que siguen vivas en skills, agentes, comandos, CLAUDE.md o notas activas.
Nacio de un error real (2026-11-09): el kit de Lautaro reinstalo reglas que Franco ya habia descartado
(precio 'del dueno', tienda multi-idioma) y ninguna validacion de sintaxis lo vio.
Cada regla descartada se agrega a REGISTRO con una regex. Una linea que coincide solo se acepta si
ella (o las 2 vecinas) dicen que esta descartada/historica. Uso: py -3 ~/herramientas/reglas-descartadas.py
exit 1 si hay coincidencias vivas."""
import glob, os, re, sys

H = os.path.expanduser('~')
REGISTRO = [
    ('precio-del-dueno', r"precio[^\n.]{0,60}(lo decide|lo fija|decide|es del|del) (el )?(due[ñn]o|vos\b|Franco)|precios? los decid[ií]s vos|(OK|aprobaci[oó]n|autorizaci[oó]n) (de Franco|del due[ñn]o) (para|antes de) (cambiar |fijar |tocar )?(el )?precio",
     'Precios: los fija Claude solo con D5 (Franco 2026-11-09)'),
    ('multi-idioma', r"tienda multi-?idioma|metodo-multi-idioma|UNA tienda[^\n]{0,40}(idioma|multi)",
     'Multi-idioma DESCARTADO 2026-10-31: una tienda por oferta y por pais'),
    ('lautaro-aprueba', r"(aprueba|decide|esperemos a|OK de|decisi[oó]n es de) Lautaro",
     'Regla 27: el dueno es Franco, Lautaro no aprueba nada'),
    ('bot-en-vivo', r"(escala-madrugada|guardia_anuncios)[^\n]{0,40}modo vivo",
     'Regla 45: bots SOLO REPORTE'),
    # auditoria 2026-12-02: reglas viejas que seguian escritas y causaban errores repetidos
    ('tres-bumps', r"(exactamente|siempre|lleva[n]?|con) 3 order.?bumps?|en los 3 bumps",
     'Regla 58: 5 bumps + 4 upsells + 4 downsells (D52, 2026-11-25)'),
    ('veredicto-escalar', r"VEREDICTO:?[^\n]{0,40}/ ?ESCALAR",
     'ESCALAR a Franco no existe (2026-11-26)'),
    ('hora-paris', r"00:00 (Europe/)?Paris|start_time[^\n]{0,40}Europe/Paris",
     'ZONA HORARIA 2026-12-01: campanas a 00:00 America/Argentina/Buenos_Aires'),
    ('cuenta-francia', r"<ID>|cuenta[^\n]{0,25}\"?francia\"? <ID>",
     'Regla 60: cuenta francia muerta; SOLO CP CEREBRO <ID>'),
    ('ig-generico', r"Instagram generico en ingles por NICHO",
     'Identidad = Good Living Today en FB e IG (Franco 2026-11-17)'),
    ('prompt-por-argumento', r"claude(\.exe)?'?\)? +-p \$(prompt|p|pa)\b|\$claude -p \$(prompt|p|pa)\b",
     'PowerShell 5.1 corta el texto en la 1ra comilla: pasar un mensaje corto que apunte al archivo (2026-12-02)'),
    ('meta-verif-frase', 'escrib\\w*[^\\n]{0,40}META-VERIF|META-VERIF: start 00:00 OK',
     'Meta se verifica EN VIVO: payload-meta.py vivo --campana <id> (2026-12-02)'),
    ('graph-sin-blindaje', 'requests\\.post\\([^\\n]{0,80}adcreatives|urlopen\\([^\\n]{0,80}adcreatives',
     'Creativos por Graph SOLO via meta_ads._pedir (blindaje de mejoras IA, 2026-12-02)'),
    ('verificar-con-json', '(correr|con|en verde)[^\\n]{0,15}payload-meta\\.py verificar',
     'Meta se verifica con payload-meta.py vivo --campana <id> (2026-12-02)'),
    ('meta-apelacion', 'apelaciones = 100% API',
     'Borradores = 100% API; APELAR = Claude in Chrome en Chrome (Inicio de ayuda para empresas > Solicitar revision), en el acto; Graph no apela (Franco 2026-12-04)'),
    ('tarea-windows-interprete-pelado', '(/TR["\', ]+f?["\']?|-Execute\\s+["\']?)(py|python|pythonw)(\\.exe)?["\' ]',
     'Tarea de Windows: el programa es powershell.exe, cmd.exe o la ruta completa del interprete; nunca py/python pelado'),
    ('resolutor', 'cuando la respuesta tiene 90\\+ s',
     'una sesion por conversacion al instante'),
    ('Mejorar CTA se sacrifica', 'Mejorar CTA se sacrifica',
     'Receta vigente 2026-12-10: de cero, inline_comment + enhance_cta OPT_IN'),
    ('misma-cp-ampliar', 'MISMA (cuenta|CP)[^\\n]{0,60}(original|oferta|donde corre)|en SU cuenta, campo .cuenta.|la de la oferta \\(regla 60',
     'CUENTA UNICA (Franco 2026-12-11): todo se crea en CP CEREBRO; CP CEREBRO 2 solo metodo 10 y 10'),
    ('rechazado-se-borra', r'BORRA el rechazado \(|print\(.SIN VIDEO',
     'Rechazado: 1 apelacion y despues REEMPLAZO; se borra solo con el reemplazo creado; nunca menos anuncios (Franco 2026-12-11)'),
    ('ventas-solo-impultienda', 'la verdad es solo Impultienda; conciliar a diario',
     'verdad = Impultienda conciliada con Meta y demas fuentes (Franco 2026-12-12)'),
    ('bot-datos-incompletos', '= DATOS INCOMPLETOS|DATOS INCOMPLETOS \\(no se apaga',
     'bot nunca deja de decidir: ventas Impultienda por tienda (subdominio del anuncio) / gasto Meta; fuente que falla = reintentar por otra via'),
    ('meta-compras-esperar', 'Meta (ya )?cuenta .{0,30}compra\\(s\\) hoy: no se apaga',
     'Ventas = solo Impultienda; Meta = gasto y pista; incongruencia = reasignar con matematica; nunca frenar'),
    ('sg-tw-identidades', 'ADVERTENCIA, no bloquea',
     'SG/TW en geo: identidades beneficiario y pagador obligatorias; vacias o aviso Lugares = BLOQUEAR'),
    ('urgente-solo-plata', 'URGENTE solo plata, marca o irreversible',
     'URGENTE: plata, marca, irreversible, o la respuesta afirma algo que hizo Franco / elige accesos, credenciales o instalaciones fuera de lista blanca'),
    ('clon-por-boton', 'CLON POR BOTON 100%|la clona SIEMPRE el boton de Impultienda|clones esperan saldo de tokens',
     'Clon MANUAL con clon-tienda; boton de clonado de Impultienda prohibido mientras cobre tokens (Franco 2026-12-14)'),
    ('cuenta-unica-cp-cerebro', '(se crea|se CREA|se crean|va a|van a|SIEMPRE|solo) (en |a )?(la cuenta )?"?CP CEREBRO"?( \\(?(act_)?<ID>)|de la 11 en adelante[^\\n]{0,30}CP CEREBRO 2|activa el metodo 10 y 10|TOPE 10 POR CUENTA',
     'CUENTAS Y PAGINAS (Franco 2026-12-18): TESTEOS GLOBAL max 10/dia, ESCALA Winners, ESCALA GLOBAL S/O; CP CEREBRO y CP2 deshabilitadas'),
    ('pagina-good-life-today', '(SIEMPRE|toda campana va con|todo anuncio va con)[^\\n]{0,30}Good Li(fe|ving) Today|page_id: <ID>',
     'Pagina Create True Life <ID> (S/O <ID>), Franco 2026-12-18'),
    ('tarjeta-whop-meta', 'tarjeta (de )?Whop[^\\n]{0,30}(Meta|anuncios|cuenta publicitaria)',
     'TARJETA: nunca Whop en Meta, solo Mercury (Franco 2026-12-18)'),
]
OK = re.compile(r"NO APLICAR|DESCARTAD|descartad|archivad|hist[oó]ric|reemplazad|ya no (rige|vale|aplica)|no se usa|obsolet|SUPERSEDE|prohibido|jam[aá]s|nunca", re.I)
ALCANCE = (
    [H + '/.claude/skills/*/SKILL.md', H + '/.claude/commands/*.md', H + '/cerebro/.claude/agents/*.md',
     H + '/cerebro/CLAUDE.md', H + '/cerebro/02-notas/*.md', H + '/cerebro/03-mocs/*.md', H + '/cerebro/HOT.md',
     H + '/cerebro/.claude/skills/*/SKILL.md', H + '/herramientas/*.prompt.md', H + '/herramientas/*.ps1',
     H + '/.claude/projects/c--Users-franc-cerebro/memory/*.md'])
SALTAR = ('registro-reglas', 'reglas-descartadas', 'registro-pruebas-meta-ads', 'ingenieria-inversa-clon-', 'ingenieria-inversa-lanzamiento-', '.respaldo', 'claude-md-texto-movido')


def main():
    n = 0
    for pat in ALCANCE:
        for f in sorted(glob.glob(pat)):
            if any(x in f for x in SALTAR):
                continue
            try:
                L = open(f, encoding='utf-8').read().replace('\r\n', '\n').split('\n')
            except Exception:
                continue
            if re.search(r'NO APLICAR|DESACTIVADO|DESCARTADO|REEMPLAZADA', chr(10).join(L[:30])):
                continue
            if pat.endswith('02-notas/*.md') and re.search(r'^status:\s*(archivada|reemplazada|obsoleta)', '\n'.join(L[:15]), re.M):
                continue
            for i, l in enumerate(L):
                for rid, rx, desc in REGISTRO:
                    if re.search(rx, l, re.I):
                        ctx = ' '.join(L[max(0, i - 2):i + 3])
                        if OK.search(ctx):
                            continue
                        n += 1
                        print('VIVA [%s] %s:%d: %s\n   -> %s' % (rid, os.path.relpath(f, H), i + 1, l.strip()[:140], desc))
    print('reglas descartadas vivas: %d' % n)
    return 1 if n else 0


if __name__ == '__main__':
    sys.exit(main())
