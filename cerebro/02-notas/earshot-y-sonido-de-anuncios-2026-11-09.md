---
type: nota
created: 2026-11-09
tags: [cerebro-ia, meta-ads]
source: "yo, sesion 2026-11-08 (instalacion pedida por Franco; reel de Instagram con las 3 herramientas)"
status: activa
moc: "moc-cerebro-ia"
aliases: ["Earshot y sonido de anuncios"]
---

# Earshot y sonido de anuncios

## Punto clave
Todo video final de anuncio pasa `earshot critique` antes de decir "listo". Mide volumen, cierres, musica, sonido en cada corte y realismo. Da veredicto `launch-grade` o lista de arreglos con segundos. Es medicion, no oido: el sonido sigue sin escucharse desde el chat.

## Detalle
- **Earshot** (CLI, Python, MIT): `earshot critique <video.mp4> --out <archivo>.json`. Tarda ~30 s. Binario en `~/.local/bin/earshot`, modelos en `~/.cache/earshot` (~1,1 GB). Chequeo de salud: `earshot doctor --load`.
- Compara con 7 peliculas de referencia que trae earshot, no con los anuncios de Franco.
- Criterio de paso: veredicto `launch-grade`, 0 criticos y 0 mayores.
- Opcion `llm` (sube el audio a Google): no usar sin OK de Franco. No registrarlo como MCP.
- **Openverse**: `scripts/openverse.py "consulta" <carpeta> --n 8 --max-seg 3`. Solo licencias CC0 y CC BY. Tope 20 resultados sin clave (con 40 responde 401). Deja `creditos.json` con autor y licencia.
- **Sonidos UI CC0** (uisfx): 936 efectos en `assets/sfx-uisfx-cc0/sounds/` (12 packs de 78). Dominio publico, sin atribucion obligatoria.
- **Real SFX** no se instalo como skill completa: solapa con anuncios-video y su setup baja dependencias. Solo se tomaron sus sonidos.

## Aplicacion
- Agente `creador-creativos`: corre earshot sobre el mp4 final (paso 9). Si no pasa, corrige y vuelve a correr. Si no puede, reporta "NO CORRIDA".
- Agente `video-auditor` (momento POSTERIOR): compuerta 6, sin `launch-grade` = CORREGIR.
- Skill `anuncios-video`: seccion "Sonidos y control de audio".
- Pendiente: probar el flujo completo con un video nuevo.

## Musica viral congruente (Franco, 2026-11-09)
- Orden de Franco: musica viral de TikTok del mercado (Polonia: kworb.net/charts/tiktok/pl.html, Spotify "TikTok Hits Polska"), pero SOLO si pega con lo que se vende (cocina familiar/ninos: alegre, jugueton).
- Herramienta nueva: `py -3 -I ~/herramientas/musica_congruente.py <carpeta|pistas> [--concepto "..."]`. Earshot escucha cada pista SOLA (match + eleccion forzada contra oscura/triste/techno/meditacion/romantica/epica). PASA si z>=2.5 y >=70%. Una linea por pista.
- Probado: Happy Alley pasa (z+4,1, 99%); Super Friendly no (z+2,9, 48%); musica-35s/55s no (suenan romanticas).
- El ranking viral de Polonia hoy es sped-up/phonk/trance: casi nada encaja con recetas infantiles. Elegir del ranking SOLO lo que pase la herramienta; si nada pasa, usar pista libre que pase.
- Earshot sobre el mp4 mezclado oye casi solo la voz: juzgar la musica en su archivo, no en la mezcla.
- Aviso (decide Franco, regla 10): canciones comerciales en anuncios de Meta pueden ser silenciadas o reclamadas; la opcion segura es Sound Collection de Meta / Commercial Music Library de TikTok. No se descargo ninguna cancion con copyright.
