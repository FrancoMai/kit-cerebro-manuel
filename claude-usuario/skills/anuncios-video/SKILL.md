---
name: anuncios-video
description: Produce una TANDA de videos para anuncios (cantidad de la ficha vigente: hoy 3; el reparto 3 PS + 2 prospeccion es historico) de productos digitales (PDF/ebook low-ticket) — 3 de Problema → Solución (30-40 s) y 2 de Prospección (45-60 s), 9:16, con la vista previa REAL del PDF, subtítulos por palabra, CTA con el nombre del producto y sin precio — y mejora sola aprendiendo patrones de los anuncios ganadores. Usar cuando el usuario diga /anuncios-video, "armá los videos de esta oferta", "hacé la tanda de videos", "editá los anuncios", "analizá estos anuncios ganadores", "sumá este ganador a la biblioteca", o cuando una oferta tenga PDF y landing y falten los videos. Jamás sube a Meta ni prende nada; jamás gasta saldo sin OK.
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Skill
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py videos-creativos --pieza skill-anuncios-video` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


> Antes de producir, nombra las herramientas y tecnicas que usaria el mejor profesional de este rubro para esta pieza y usalas; no actues un personaje.
> Copy: 1) escribi la version base; 2) magnifica el argumento central x10; 3) escribi el contraargumento mas fuerte del cliente y respondelo en el texto; 4) segui el proceso de un copywriter profesional (investigacion de voz del cliente -> gancho -> prueba -> oferta), nunca 'mejoralo' a secas. Nombre y promesa de Franco siguen literales.


- ESTILO COMPETENCIA (Franco 2026-11-27, manda sobre lo viejo de este archivo en ofertas nuevas/modeladas): leer y cumplir la tabla de [[regla-estilo-competencia-videos-ebooks-que-cambia-y-que-no]]. Tanda de 3 = 1 CLASICO (molde Fegato IT que vendio) + 2 NUEVOS (F1-F4, libro >=70 %, TikTok solo gancho + 1-2 tomas, dato por pagina, CTA de curiosidad). Ebook PRINCIPAL en infografia realista; bonos/upsells collage de Impultienda; en anuncios solo la PORTADA de los bonos y los UPSELLS NUNCA; portada del libro desde el segundo 0 tambien en los 2 nuevos aunque el gancho sea TikTok (D31). Precios, cantidades y landing no cambian.

# anuncios-video: tandas de video para ofertas de PDF

> BRIEF compartido (analista-anuncios, 2026-11-10): antes de crear o lanzar anuncios leer `02-notas/aprendizajes-creativos-meta-ads.md` (reglas medidas por anuncio: firme / tendencia / hipotesis) y el de la oferta si existe. Lo firme se aplica; lo hipotesis se prueba a proposito.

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
**Clips o B-roll repetidos en un mismo creativo** (Franco, 2026-11-21, lo repetis seguido): ninguno. Cada toma de B-roll sale de un video fuente distinto. ANTES de renderizar, correr el conteo `len(set(fuente por toma)) == n tomas`; si falla, cambiar clips y recontar. Ademas, el libro (portada y paginas) se muestra mas que el B-roll (al menos la mitad del tiempo) y el B-roll va entre paginas. Ver [[formato-edicion-video-obligatorio-2026-11-16]].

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
- Imagen del problema del gancho (`public/img/`): si se genera, con APIMart (Higgsfield archivado 2026-12-03).
- Voz: locución aprobada por el dueño en `public/voz.wav`, o persona de IA en `public/cam.mp4` (`MODO = "video"`).
- Subtítulos: `src/words.ts` con los tiempos reales por palabra. `scripts/palabras.py voz.wav <...>/src/words.ts` lo genera con
  Whisper (**NO PROBADO**: baja ~1,5 GB la primera vez; revisar a mano nombres, números y monedas). `prep.py`/`cut.py`/`reel_prep.py`
  son del motor original y esperan una carpeta `template/` que esta skill no trae: no usarlos sin adaptarlos.

### 5 · Montaje
`py -3 scripts/nuevo_video.py <tanda>/<video>` crea `<tanda>/<video>/remotion/` (copia de `template-anuncio/` + `node_modules` enlazado; probado)
y `src/video.tsx` YA arranca como el **molde aprobado** (`references/plantilla-v3.tsx`): se edita solo su bloque CONFIG.
**NO armar el anuncio con `Idea`/`PdfPreview`/`CtaBoton` de `src/anuncio.tsx`**: eso es el arranque viejo (tarjeta + PDF quieto =
diapositiva; así salió el primer video de Franco). Un anuncio con ese estilo no pasa `medir_video.py` (ver GUIA-EDICION-VIDEO.md).
Piezas heredadas en `lib.tsx`/`reel.tsx`: `Row`, `Stat`, `Quote`, `SubsV`, `Sounds`.
Antes de renderizar: tabla corte -> frase -> transición/animación -> página o portada visible; cada fila debe cuadrar (compuerta 19 de video-auditor).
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
No tocar `editor-video-ia`. No gastar saldo sin cotizar y OK. Marca, alcance y secuencia los decide el dueño: van
como advertencia de una línea, no aplicados. No copiar texto, marca, música ni clips ajenos. Sin desnudez ni
sexualización si hay persona de IA. Lo que no se construyó se declara.

## Modo corto ref25 (Franco, 2026-11-07): VIDEO PRIMERO
Clips de video real por defecto (foto = ultimo recurso), paginas/fondos animados, cortes secos permitidos, 25 s. Ver `references/modo-ref25.md` y medir con `scripts/medir_video.py --ref25`. Siempre declarar "sonido no escuchado".

## Molde aprobado por el dueño (2026-11-04, manda sobre los pasos 4 a 7)
Lo opera el agente `creador-creativos` (`~/.claude/agents/creador-creativos.md`). Herramientas nuevas: `scripts/voz_gemini.py`, `scripts/tiempos_voz.py`, `scripts/sonido_anuncio.py`, `scripts/render_seguro.sh`. `references/plantilla-v3.tsx` tiene los tiempos como constantes arriba; `plantilla-v3-aprobada-anuncio1.tsx` es la copia exacta del anuncio aprobado.
Leer `02-notas/plantilla-anuncio-video-gratis-2026-11-04.md`. Montaje: copiar `references/plantilla-v3.tsx` a `src/video.tsx` (imports de `./lib`, `./theme`, `./words`); sonidos en `assets/sfx-pack/` hacia `public/s/` (origen: pack del dueño, sin licencia declarada); música y estruendos con `assets/sonido-musica.py`. Voz: Gemini TTS (`procedimiento-voz-gemini-tts`), no edge-tts. `palabras.py` falla en Windows: tiempos con pausas reales del audio. Render con `--concurrency=3`, `render.sh` no: filtra los errores.

## Sonidos y control de audio (2026-11-08)
- `scripts/openverse.py "consulta" <carpeta> [--n 8] [--max-seg 3]`: baja efectos cortos (whoosh, click, golpe) de Openverse solo con licencia CC0 o CC BY (sin NC/ND/SA). Escribe `creditos.json` con autor y licencia. Sin clave; tope 20 resultados por consulta (con 40 la API responde 401).
- `assets/sfx-uisfx-cc0/sounds/`: 936 efectos de UI en 12 packs (78 c/u), dominio público CC0 (`LICENSE-AUDIO`, `README.md`). Sin atribución obligatoria.
- `earshot critique <video.mp4> --out <json>` (CLI en `~/.local/bin/earshot`, modelos en `~/.cache/earshot`): mide loudness, sincronía con eventos visuales y realismo de sonido. Pasar sobre el mp4 final antes de dar "listo". Veredicto `launch-grade` y 0 críticos/mayores = pasa. Tarda ~30 s. No usar la opción `llm` (sube el audio a Google) sin OK de Franco. No registrarlo como MCP.

## Portada desde el segundo 0 (Franco, 2026-11-14, D31)
PORTADA DESDE EL SEGUNDO 0 (Franco 2026-11-14, D31, TODOS los anuncios de video nuevos; criterio de Luca): la portada del libro (la de la landing) se ve desde el 0,0 s en una esquina/lado junto al B-roll del gancho (el video del gancho ocupa la escena, la portada ya esta puesta); luego B-roll del resultado y paginas del libro (la comida terminada y debajo la pagina que la resuelve). Anuncio super simple, previsualizacion palpable del contenido, directo a la venta. Ver [[decisiones-oferta-franco-2026-11-14]].

## Sin marca de agua (Franco, 2026-11-16, regla 64)
Ningun video lleva marca de agua, logo, handle ni texto fijo. Unico sello permitido: la portada del libro en miniatura abajo a la derecha, SOLO cuando la portada grande no esta en pantalla (si la portada grande esta, no va miniatura). Musica bajita, voz prioritaria; en frases clave (dolor, promesa, producto, CTA) la musica baja o queda en silencio. Clips de TikTok: reconvertir a H.264, 30 fps, sin audio antes de montar. Antes de aprobar, hoja de cuadros completa. Lo lleva video-auditor (compuertas 14 a 17).

- MUSICA (Franco 2026-11-19, todas las ofertas, 3ra vez): mezclar la musica SOLO con `~/herramientas/musica_suave.py` (volume=<expr>:eval=frame); prohibido volume fijo, afade o ducking a mano. Medir la regla 7-ter del video-auditor antes de entregar.

- B-ROLL VARIADO (Franco 2026-11-19, todas las ofertas): PROHIBIDO armar un creativo con un solo video de TikTok. Cada anuncio usa B-roll de al menos 4 videos de TikTok distintos, y ningun video fuente ocupa mas del 35% del tiempo de B-roll. Anotar en la tabla frase-clip la fuente de cada tramo y contarlas antes de renderizar. (2026-11-21) Fuentes TikTok bajadas >= tomas; el script aborta si una fuente se usa en 2 tomas del mismo video.
