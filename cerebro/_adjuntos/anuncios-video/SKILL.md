---
name: anuncios-video
description: Produce una TANDA de 5 videos para anuncios de productos digitales (PDF/ebook low-ticket) — 3 de Problema → Solución (30-40 s) y 2 de Prospección (45-60 s), 9:16, con la vista previa REAL del PDF, subtítulos por palabra, CTA con el nombre del producto y sin precio — y mejora sola aprendiendo patrones de los anuncios ganadores. Usar cuando el usuario diga /anuncios-video, "hace los ads", "videos para la oferta", "anuncios en video", "usa remotion", "armá los videos de esta oferta", "hacé la tanda de videos", "editá los anuncios", "analizá estos anuncios ganadores", "sumá este ganador a la biblioteca", o cuando una oferta tenga PDF y landing y falten los videos. Jamás sube a Meta ni prende nada; jamás gasta saldo sin OK.
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Skill
---

# anuncios-video: tandas de video para ofertas de PDF

Hereda el motor de `editor-video-ia` (copiado; esa skill no se toca). Cambia el trabajo: no corta una grabación,
**arma el anuncio de cero** desde guion + PDF real + voz (en off o persona de IA).

> Criterio de estructuras: la nota `estructuras-anuncio-oferta-2026-10-30` y `decisiones-oferta-2026-10-30` mandan
> si chocan con este archivo. Si no existen en este cerebro: seguir con `references/estructuras.md` y no inventarlas.
> Reglas que toca: 10, 11, 13, 14, 18, 20, 21, 22, 24 de CLAUDE.md.

Rutas: `SKILL` = esta carpeta. Python: `$SKILL/.venv/bin/python` (Windows: Git Bash; `.venv/bin` enlaza a `Scripts`).

## Qué es una tanda
5 videos en UN conjunto, sin renovación sola: **3 Problema → Solución** (mismo cuerpo y promesa; cambia SOLO el gancho:
dolor / absolución / curiosidad-número) y **2 Prospección** (ganchos e historias distintos). Tope 60 s. Detalle de tramos,
tiempos y reglas: `references/estructuras.md`.

## Prohibido en toda pieza
Testimonios, capturas de pago, cifras de ingresos o plazos, **precio**, promesas de resultado (curar, kilos, plazos,
ingresos), urgencia falsa, logos de marcas de terceros, "Comenta PALABRA". La demostración es la vista previa del PDF real.

## Orden de trabajo

### 0 · Primera vez
`bash "$SKILL/scripts/setup.sh"` (Remotion + faster-whisper + OpenCV; ~5-15 min, Whisper ~1,5 GB). Pide ffmpeg y Node en el
PATH. La transcripción de `prep.py` solo hace falta si hay material grabado.

### 1 · Ficha de entrada (en vez de entrevista)
Completar desde el vault; preguntar SOLO lo que falte y sea del dueño:
- producto: nombre del método tal como está en portada y landing, PDF real, **garantía real**;
- avatar y frases reales del mercado (`/voz-cliente`, investigación). Nada inventado;
- ángulo: sale de la investigación o de anuncios reales. Preguntar **cuántos** ángulos entran, no cuáles;
- origen: (b) voz en off + PDF + tarjetas (gratis, base recomendada) · (a) persona de IA (`/metodo-6c`, gasta saldo:
  cotizar, un clip de prueba, pedir OK) · (c) grabación del dueño;
- mercado, idioma, marca local (jamás la de una referencia).

### 2 · Leer patrones
Si existe `02-notas/patrones-ganadores-anuncios-video.md`, leerla y declarar en `tanda.md` cuáles patrones se aplican.
Si no existe, decirlo y usar las estructuras base. Ver `references/ganadores.md`.

### 3 · Guiones primero, solo texto
1 cuerpo + 3 ganchos (PS) y 2 historias (prospección), cada uno como `tanda.json` (formato en `scripts/compuerta.py`):
tramo / segundos / locución / imagen / texto en pantalla. Correr:
`$SKILL/.venv/bin/python $SKILL/scripts/compuerta.py tanda.json` (o `py -3` sin venv). Mostrar los guiones al dueño
**antes** de generar nada: corregir texto es gratis, regenerar piezas no. Cotejar cada dato del gancho con el PDF.

### 4 · Material
- Páginas del PDF real: `scripts/pdf_a_png.py <pdf> <proyecto>/public/pdf --paginas 5,12,20` (portada = `cover.png`).
  Elegir páginas que **resuelvan algo concreto** (el primer paso ya hecho). Mirarlas abiertas.
- Imagen del problema del gancho (`public/img/`): si se genera, cotizar y pedir OK (`/higgsfield-product-photoshoot`).
- Voz: locución aprobada por el dueño en `public/voz.wav`, o persona de IA en `public/cam.mp4` (`MODO = "video"`).
  Voz en off sin costo: `py -3 scripts/voz_edge.py <texto.txt> <proyecto>/remotion/public/voz.wav --voz <voz> --dura <s>`
  (edge-tts; sube la velocidad hasta que entre en el tramo). Si no entra al +30 %, NO se corta: se acorta el texto o se alarga el tramo.
  Servicio de Microsoft no oficial: si se quiere voz de cuenta propia, pedir clave a Franco. Probado con gancho PL (ver `references/caso-nuggets-pl.md`).
- Clips de fondo (B-roll para el gancho, opción económica): `py -3 scripts/bajar_clips.py "<busqueda en ingles>" <n> <carpeta>`.
  Solo licencia libre (Pexels; deja `fuentes.json`). NUNCA clips de Instagram, TikTok ni YouTube. Pexels bloquea urllib: el script usa curl. Probado.
- Subtítulos: `src/words.ts` con los tiempos reales por palabra. `scripts/palabras.py voz.wav <...>/src/words.ts` lo genera con
  Whisper (**NO PROBADO**: baja ~1,5 GB la primera vez; revisar a mano nombres, números y monedas). `prep.py`/`cut.py`/`reel_prep.py`
  son del motor original y esperan una carpeta `template/` que esta skill no trae: no usarlos sin adaptarlos.

### 5 · Montaje
`py -3 scripts/nuevo_video.py <tanda>/<video>` crea `<tanda>/<video>/remotion/` (copia de `template-anuncio/` + `node_modules` enlazado; probado)
y se edita SOLO `src/video.tsx` (PS por defecto;
`references/ejemplo-prospeccion.tsx` para prospección). Piezas propias en `src/anuncio.tsx`: `Gancho`, `ImagenProblema`,
`Idea`, `PdfPreview`, `CtaBoton`. Piezas heredadas en `lib.tsx`/`reel.tsx`: `Row`, `Stat`, `Quote`, `SubsV`, `Sounds`.
Un render por vez (máquina chica). Ritmo y estilo: `references/estilo.md`; zonas seguras 9:16: texto entre y=220 y y=1590.

### 6 · Revisar por fotogramas
`bash "$SKILL/scripts/stills.sh" <carpeta> 1.0 5.5 12.3 ...` → un segundo en medio de cada tramo. **Abrir la imagen**:
texto desbordado, subtítulos tapando el PDF, páginas ilegibles, producto en el primer cuadro (PS) o en la historia (prosp).

### 7 · Render
`bash "$SKILL/scripts/render.sh" <carpeta> "<salida>.mp4"` (normaliza a -14 LUFS). Música solo si el dueño la trae.
Revisar con sonido en el celular (no se puede oír desde acá: decirlo).

### 8 · Compuerta y entrega
`references/compuerta.md` completa + `compliance-checker` sobre guion y texto en pantalla. Entregar la carpeta de la tanda
con `tanda.md`: qué prueba cada video, patrón aplicado, mecanismo del gancho, fecha de revisión (3-5 días) → se anota en
`registro-pruebas-meta-ads` (regla 19). Subir a Meta es OTRO paso (`/meta-ads`, en pausado, UTM de la regla 20,
Instagram verificado por la regla 18). Esta skill no prende ni sube nada.

## Biblioteca de ganadores (el ciclo de aprendizaje)
Carpeta `~/fuentes/anuncios-ganadores/` (una subcarpeta por anuncio con `ficha.md` y `hoja.jpg`).
Pedido "analizá este ganador": seguir `references/ganadores.md` (medir, no opinar; privacidad de terceros).
**1 ganador = hipótesis · 2 = señal · 3+ coincidentes = patrón**; los patrones se destilan en UNA nota. Lo de terceros es
"referencia de mercado" hasta que el dueño lo confirme o sus pruebas lo respalden (regla 11).

## Límites
No tocar `editor-video-ia`. Remotion es gratis hasta 3 personas: si el equipo crece, licencia de empresa. Formato fijo 9:16 (4:5 solo si Franco lo pide). No gastar saldo sin cotizar y OK. Marca, precio, alcance y secuencia los decide el dueño: van
como advertencia de una línea, no aplicados. No copiar texto, marca, música ni clips ajenos. Sin desnudez ni
sexualización si hay persona de IA. Lo que no se construyó se declara.
