---
type: nota
created: 2026-11-04
tags: [meta-ads, cerebro-ia]
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
status: activa
moc: moc-cerebro-ia
aliases: ["Voz en off con Gemini TTS", "Voz argentina alegre para anuncios"]
---

# Procedimiento: voz en off argentina con Gemini TTS

## Punto clave
La voz que el dueno aprobo ("una volada") es **Gemini TTS, modelo `gemini-2.5-flash-preview-tts`, voz `Zephyr`**, pidiendole el tono por texto (acento rioplatense, alegre, rapida, sin pausas largas). Reemplaza a la voz gratis de Microsoft (`es-AR-ElenaNeural`), que el dueno juzgo "muy robotica". La clave de Google sale gratis de AI Studio y vive en `~/herramientas/.env` como `GEMINI_API_KEY`.

## Detalle
**Pasos (delegable a un bot o persona):**
1. Clave: el dueno la crea en aistudio.google.com (Claves de API) y la pega en `~/herramientas/.env` en la linea `GEMINI_API_KEY=`. Nunca va al chat ni se imprime; para comprobarla solo se lista `GET /v1beta/models` y se mira que responda.
2. Llamada: `POST https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent` con header `x-goog-api-key`. Cuerpo: `contents[0].parts[0].text` = instruccion de estilo + guion; `generationConfig.responseModalities = ["AUDIO"]`; `speechConfig.voiceConfig.prebuiltVoiceConfig.voiceName = "Zephyr"`.
3. Respuesta: `candidates[0].content.parts[0].inlineData.data` en base64 = PCM crudo (`audio/L16;codec=pcm;rate=24000`, mono, 16 bits). Se envuelve en WAV con el modulo `wave`. OJO: `gemini-3.8-flash-tts` devuelve el WAV ya armado (`audio/wav`): si se lo envuelve otra vez queda con doble cabecera. Mirar siempre el `mimeType`.
4. Instruccion de estilo que funciono (se antepone al guion): "Decilo con acento argentino rioplatense, como una chica joven de Buenos Aires que le cuenta algo importante a una amiga en un video de Instagram. Alegre, calida, con energia y sonrisa en la voz, ritmo rapido y agil, pegado, sin pausas largas entre frases, entonacion muy natural y expresiva, nada de lectura robotica. Arranca con fuerza y cierra con entusiasmo:".
5. Guion para voz: numeros en letras ("treinta y uno", "cinco pasos"), sin comillas angulares, preguntas con signos.
6. Transcribir gratis: `gemini-3.5-flash-lite` con el audio en `inlineData` (44 s en 5 s, 130 palabras contra 131 de whisper-1, sin tiempos por palabra). `gemini-3.8-flash` tardo mas de 3 minutos: no usarlo. Tiempos por palabra para los subtitulos: `faster-whisper` local da error de memoria (segfault) en esta maquina Windows; usar `whisper-1` por APIMart (`POST /v1/audio/transcriptions`, `response_format=verbose_json`, `timestamp_granularities[]=word`, ~0,01 USD) y alinear con el guion por texto (difflib), interpolando las palabras que no se detecten.

**Medido (2026-11-04):** el mismo guion de 91 palabras duro 30,4 s con 2.5 Zephyr (**~180 palabras por minuto**; antes yo habia dicho ~144 por error), contra 48 a 52 s con `gemini-3.8-flash-tts` (Kore y Zephyr), que sale lento aunque se pida rapido. Las 5 voces de los guiones v3 dieron 30, 37, 30, 40 y 40 s (165 a 192 palabras por minuto).

**Que se descarto y por que:** `es-AR-ElenaNeural` (edge-tts, gratis): "muy robotica" segun el dueno, y Franco se rio de la voz. `gpt-4o-mini-tts` coral por APIMart (con instrucciones, pausas comprimidas): probada, sin veredicto claro del dueno. ElevenLabs y MiniMax Speech: no estan en APIMart (verificado en vivo contra los 313 modelos de su lista el 2026-11-04); APIMart si tiene `suno` (musica), `gpt-4o-mini-tts`, `tts-1-hd` y `gpt-audio-mini`.

**Limites declarados:** no pude oir el audio, el veredicto es del dueno. El modelo esta en preview (puede cambiar o cobrar). **Plan gratis:** la doc oficial de precios marca Gemini 2.5 Flash TTS y la entrada de audio de 3.5 Flash-Lite como "Free of charge". **Limites vistos en el panel de AI Studio del dueno (2026-11-04):** 2.5 Flash TTS y 3.8 Flash TTS, 10 pedidos por dia cada uno y 3 por minuto; 3.5 Flash-Lite, 500 por dia y 15 por minuto. Son por proyecto, no por clave (doc oficial): mas claves no suman cuota. Una tanda son 5 voces: alcanza sin sumar cuentas si el guion ya esta aprobado. La doc oficial de Google Cloud lista espanol de Mexico, no argentino: el acento sale solo de la instruccion de estilo. Un reel de un creador (referencia de mercado, no criterio del dueno) dice que ElevenLabs regala unos 10 minutos de audio al mes y que prefiere Google TTS por el control de estilo, ritmo e interpretacion; solo lo segundo esta verificado en la doc.

## Aplicacion
Toda voz en off de un anuncio de esta oferta sale de este camino, antes de pensar en persona de IA (`/metodo-6c`, ~1 a 3 USD mas). La voz es parte de [[tanda-01-anuncios-ruidos-sin-panico-2026-11-04]] y del montaje de [[skill-anuncios-video-tandas-de-video-2026-11-04]]. Referencia de ritmo del mercado: el reel analizado hablaba a ~189 palabras por minuto y sonaba natural: el problema de la voz robotica era el modelo, no la velocidad.

## Polaco y rotacion de claves (2026-11-07)
- `voz_gemini.py` ahora rota entre GEMINI_API_KEY, GEMINI_API_KEY_2... del .env al dar 429 (la clave 2 siguio andando cuando la 1 agoto cuota: algunas claves son de proyectos distintos).
- Voz en polaco: `VOZ_IDIOMA=pl py -3 voz_gemini.py voz guion.txt salida.wav` usa un estilo polaco. El estilo con acento argentino deforma el polaco (palabras mal leidas, a veces sin audio).
- Auditoria: `oir` (Flash-Lite) parafrasea; usar ademas faster-whisper local en polaco (leer el wav con wave+numpy, resample 24k a 16k).
- "nabialu" tras una coma se leia "na bialu": reescribir como "bez nabialu".
