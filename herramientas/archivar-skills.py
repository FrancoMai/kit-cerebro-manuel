# archivar-skills.py (Franco, 2026-12-03). Skills que quedan GUARDADAS pero fuera de la carpeta que Claude carga,
# para que ningun chat las use por error. El instalador del kit (/actualizar) las vuelve a copiar: por eso
# /actualizar corre este script al final. Para reactivar una: sacarla de la lista y moverla de vuelta.
import os, shutil, datetime
SK = os.path.expanduser('~/.claude/skills'); AR = os.path.expanduser('~/.claude/skills-archivo')
ARCHIVADAS = {
    'escala-madrugada': 'el que escala y apaga es luca_bot.py (regla 45)',
    'bot-de-escala': 'el que escala y apaga es luca_bot.py (regla 45)',
    'montar-landing-shopify': 'ya no se vende por Shopify: todo en Impultienda',
    'higgsfield-product-photoshoot': 'imagenes con APIMart (portadas y principal) e IA de Impultienda',
}
os.makedirs(AR, exist_ok=True)
for n, motivo in ARCHIVADAS.items():
    src = os.path.join(SK, n)
    if not os.path.isdir(src):
        print(f'ok   {n}: ya archivada'); continue
    dst = os.path.join(AR, n)
    if os.path.exists(dst):  # el kit trajo una version nueva: se guarda con fecha, nada se pierde
        dst += '-' + datetime.date.today().isoformat()
    shutil.move(src, dst)
    print(f'archivada {n} -> {dst} ({motivo})')
open(os.path.join(AR, 'LEEME.md'), 'w', encoding='utf-8').write(
    '# Skills archivadas (no las carga Claude)\n\n' + '\n'.join(f'- {n}: {m}' for n, m in ARCHIVADAS.items()) +
    '\n\nLas maneja ~/herramientas/archivar-skills.py (corre al final de /actualizar).\n')
