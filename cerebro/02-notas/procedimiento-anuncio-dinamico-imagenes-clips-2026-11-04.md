---
type: nota
created: 2026-11-04
tags: [meta-ads, cerebro-ia]
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
status: activa
moc: moc-cerebro-ia
aliases: ["Anuncio dinamico con imagenes y clips", "Video de planos cortos con Remotion"]
---

# Procedimiento: anuncio dinamico de planos cortos (imagenes IA + clips + PDF real)

## Punto clave
Un anuncio de ~37 s con 18 planos de 1,4 a 2,5 s costo **1,88 USD** en total: 10 imagenes IA del mismo perro, 5 clips Kling y el resto gratis (PDF real, graficos y textos en Remotion, voz). Es la alternativa al video animado de un solo cuadro clave ([[procedimiento-anuncio-animado-apimart-2026-11-04]]), que el dueno juzgo "horrible".

## Detalle
**Pasos (delegable a un bot o persona):**
1. Voz primero ([[procedimiento-voz-gemini-tts-2026-11-04]]) y tiempos por palabra: los cortes se ponen en la palabra justa.
2. Imagenes: `gpt-image-2`, 2K, 9:16, 0,015 USD cada una, con la foto real de la landing como `image_urls` para que el perro sea el MISMO en todas. Personas solo de espaldas o manos. Mirarlas todas juntas en una hoja de contacto antes de seguir (una salio contenta cuando debia estar ansiosa: no se uso).
3. Clips: `kling-v3`, 5 s, 9:16, 0,336 USD cada uno, sin audio; salen de las mejores imagenes (miedo, escondido, mano sosteniendo la pata, premio, caricia). Los 5 en paralelo.
4. Montaje en la skill `anuncios-video` (Remotion): un `Plano` por cada tramo (clip o imagen con zoom lento, golpe de zoom y destello al entrar), tarjetas de PDF real con el fondo desenfocado, escalera animada y contador de dias, carteles grandes, subtitulos de 1 a 3 palabras, y un sonido en cada corte. Texto superior y subtitulos abajo.
5. Revisar por fotogramas (un cuadro por plano) ANTES de renderizar, y de nuevo despues de cambiar la voz.
6. Si cambia la voz: reajustar todos los tiempos con un mapa lineal por palabras (tiempo viejo a tiempo nuevo) en vez de reescribir a mano; acortar a mano los planos de menos de 1,2 s (escalera y contador).

**Costos medidos:** 10 imagenes 0,15 + 5 clips 1,68 + voz y transcripcion ~0,05 = 1,88 USD. Tope autorizado por el dueno: 5 USD. Montaje y render: gratis.

**Errores que aparecieron (ya resueltos):** una tarjeta quedaba tapada por una imagen a pantalla completa (importa el orden de las capas); los subtitulos repetian el cartel del gancho (se ocultan en ese tramo); `render.sh` pide ruta de salida absoluta; `pdf_a_png.py` necesito instalar `pypdfium2` y `pillow` en el venv de la skill; la hoja de contacto con `ffmpeg ... tile` con nombres `i%d` se corta: armarla con Pillow.

**Limites declarados:** no pude oir el audio. La voz de esta version (Microsoft y luego OpenAI) fue rechazada: la que aprobo el dueno es la de Gemini, que todavia no esta montada en un video. Los clips Kling conservan algo de aspecto IA de cerca. El producto nunca aparece en los primeros 3 s.

## Aplicacion
Ya no es el camino de la tanda: el dueno aprobo el molde gratis de [[plantilla-anuncio-video-gratis-2026-11-04]]. Queda como opcion si se quisiera material generado con IA (costo medido arriba). Montaje en [[skill-anuncios-video-tandas-de-video-2026-11-04]].
