---
type: nota
created: 2026-11-04
tags: [meta-ads, cerebro-ia]
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
status: activa
moc: moc-cerebro-ia
aliases: ["Anuncio animado con APIMart", "Video animado Kling con voz sintetica"]
---

# Procedimiento: anuncio animado hecho todo con IA (APIMart + ffmpeg)

## Punto clave
Un anuncio animado de ~37 s cuesta ~1,2 USD si se animan solo los tramos emocionales con **un cuadro clave** y el resto son paginas reales del PDF. Kling V3 por APIMart genera video **mudo por defecto**: el audio se pide con `audio: true` y cuesta un 50 % mas. La voz en off sale gratis con la voz sintetica es-AR de Microsoft y todo se monta con ffmpeg.

## Detalle
**Pasos (delegable a un bot o persona):**
1. Una imagen clave con `apimart_imagen.py` (gpt-image-2, 1K, 9:16): 0,0085 USD. En ingles, estilo de personajes 3D de pelicula familiar (nunca nombrar estudios), sin texto dentro de la imagen.
2. Clips con `apimart_video.py <imagen> <salida> <prompt.txt> --modelo kling-v3 --dur 5 --extra '{"aspect_ratio":"9:16"}'`. Agregar `"audio":true` solo en un clip. Todos los clips parten de la MISMA imagen (distinto movimiento: sobresalto, acercamiento, calma) para que el personaje sea identico.
3. Voz: `pip install edge-tts`; `py -3 -m edge_tts --voice es-AR-ElenaNeural --rate="+8%" --text "..." --write-media sN.mp3` por tramo (tambien existe es-AR-TomasNeural). Medir cada duracion y alinear los tramos de video a esas duraciones.
4. Montaje: `pip install imageio-ffmpeg` (ffmpeg incluido). Tramos: gancho (clip), agitacion (clip + el mismo clip en reversa para llenar), solucion (paginas reales del PDF con zoom suave y barra con rotulo), cierre (clip + ultimo cuadro congelado + boton). Texto en pantalla con drawtext (Arial bold), audio = voz + sonido propio del clip a volumen 0,30.
5. Verificar por artefacto: duracion, stream de audio, 8 cuadros repartidos, y que el dueno lo escuche.

**Costos medidos (2026-11-04):** imagen 0,0085 USD; Kling V3 5 s sin audio 0,336 (0,0672/s, coincide con el precio de lista); con audio 0,504 (0,1008/s); voz y montaje 0. Anuncio completo con 3 clips: 1,18 USD.

**Limites conocidos:**
- No pude escuchar el audio: solo comprobe que existe y su volumen.
- `verbatim.py` no verifica comentarios de YouTube (ver [[voz-cliente-perros-pirotecnia-2026-11-04]]).
- Voz sintetica gratuita de Microsoft: se nota artificial (el dueno la juzgo "muy robotica"); desde 2026-11-04 la voz es Gemini TTS: [[procedimiento-voz-gemini-tts-2026-11-04]]. El dueno tambien descarto este video animado de un solo cuadro; el camino vigente es [[procedimiento-anuncio-dinamico-imagenes-clips-2026-11-04]].
- El README del metodo 6C dice 4 a 5 USD por minuto: la estimacion de 0,03 USD/s de Omni era mala.

## Aplicación
Es el camino para los 5 anuncios de [[tanda-01-anuncios-ruidos-sin-panico-2026-11-04]] con tope de 10 USD. Precios: [[apimart-precios-oficiales-2026-11-02]]. Alternativa con persona hablando: [[metodo-6c-persona-ia-habla-a-camara]].
