---
type: leccion
created: 2026-11-08
tags: [cerebro-ia]
status: activa
recurrencias: 3
validada: 2026-11-08
moc: "moc-cerebro-ia"
source: "correccion de Franco, sesion /transcribir 2026-11-08 (reel de Instagram)"
---

# Link de video: bajar el audio y transcribir antes de decir que no se puede

## Punto clave
Un reel o video de Instagram/TikTok no se lee con un scraper: se baja el audio con yt-dlp y se transcribe en local. Decir "no pude transcribir" sin probar eso y sin mirar ~/herramientas es el mismo error de siempre: decir que no se puede antes de buscar la via.

## Qué pasó
Franco pidió transcribir un reel de Instagram. Probé firecrawl_scrape (no soporta Instagram) y WebFetch (devolvió solo la palabra "Instagram") y respondí "no pude transcribir el reel". Franco preguntó después qué herramienta o skill había para eso.

## Por qué pasó
No busqué en las herramientas del cerebro antes de responder. Existían: yt-dlp y ffmpeg instalados (verificado 2026-11-08 en PATH), ~/herramientas/audio_a_texto.py y la nota de la skill whisper-flow, que dice que para links o archivos de video va /transcribir. Es la tercera vez con la misma causa: [[2026-10-16-lo-hecho-en-otros-chats-se-busca-antes-de-decir-que-no-esta]] y [[2026-11-07-credencial-en-variable-de-usuario-antes-de-decir-que-falta]]. Por eso el arreglo va dentro de la skill /transcribir (checklist), no en un agente nuevo.

## Cómo evitar
Para un link de video (Instagram, TikTok, YouTube, reel):
1. Bajar solo el audio con yt-dlp a una carpeta nueva (ruta dentro de _staging/).
2. Transcribir el archivo local. Ojo: ~/herramientas/audio_a_texto.py importa mlx_whisper, que solo corre en Mac; en esta PC (Windows) no esta instalado, y faster_whisper si. En Windows, usar faster_whisper hasta que audio_a_texto tenga ese respaldo. No probado de punta a punta todavia.
3. Solo si yt-dlp y la transcripcion fallan, pedir el texto a Franco, diciendo que se probo y que fallo.

## Señal de detección
Estás por responder que no podés leer o transcribir un link de video (Instagram, TikTok, YouTube, reel) → bajá el audio con yt-dlp y transcribilo en local; pedí texto solo si eso falla, y decí qué probaste.
