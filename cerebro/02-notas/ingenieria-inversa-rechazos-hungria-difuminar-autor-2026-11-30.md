---
type: nota
created: 2026-11-30
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-29/30 (Franco aprobo el resultado)"
---
# Ingenieria inversa: rechazos de Hungria S/O, difuminar solo autor y titulo

## Punto clave
Rechazo por "figura publica o marca" en S/O = el autor real y el titulo del libro impresos abajo en la portada. Arreglo aprobado por Franco: sin pedir revision, difuminar SOLO esas dos lineas, verificar con OCR que quede 0, subir un anuncio "v2" identico y borrar el rechazado. Herramienta: `py -3 ~/herramientas/ocr-difuminar-video.py <in> <out>`.

## Que se hizo (4 anuncios, 2 campanas)
1. Grep en el cerebro con "difumin/autor" -> diario 2026-11-29 (Rumania) y la nota de Turquia. 3 llamadas para encontrar el antecedente.
2. Leer el anuncio rechazado y su creativo (copy, UTM, CTA) -> buscar el mp4 local en `estado.md` de la oferta (video_id -> archivo).
3. OCR de 11 cuadros: el texto sale en y~1475-1545 (autor + subtitulo), en 0-1 s y desde 6 s.
4. Difuminar solo los textos con palabras clave (no todo el OCR como en Rumania, que tambien tapo "ahora en rumano"): caja unida, sostenida 6 cuadros.
5. Verificar con OCR 1 de cada 3 cuadros = 0 + mirar 1 miniatura chica.
6. Subir video + miniatura -> anuncio v2 con copy identico -> publicar -> borrar el viejo (el borrado queda en borrador: hay que PUBLICARLO tambien) -> borradores de la cuenta = [].
7. Segunda campana: ads 1 usaba el MISMO video original -> se reuso el video ya arreglado (0 reproceso).

## Errores y costos
| Que | Costo | Causa | Regla |
|---|---|---|---|
| Procesar 2 videos en un solo comando se paso de 10 min y quedo en segundo plano | espera + 2 turnos | OCR por cuadro (~4-5 min por video) | Lanzar el difuminado con run_in_background desde el inicio y, mientras, armar lo que no depende (anuncios con video ya arreglado) |
| El script vivia en _staging | buscar y adaptar cada vez | arreglo aprobado sin pasar a herramienta | Ya esta en ~/herramientas/ocr-difuminar-video.py con autochequeo y miniatura |
| Borrar = borrador | 1 llamada extra | la cuenta tiene modo borrador | DELETED + ads_activate_entity con los object_ids del borrado, en la misma tanda |
| Chat largo (~240k) | tokens | 4 copias del copy completo en las llamadas | Ver mejoras |

## Mejoras para la proxima (velocidad y tokens)
- Mapa video_id -> mp4 local: lo da `estado.md` de la oferta; ir directo ahi.
- Un video arreglado sirve para TODA campana que use el mismo video_id original: primero listar todos los rechazados de la oferta en la cuenta, agrupar por video, procesar cada video una vez.
- Correr los videos en paralelo y en segundo plano; publicar todos los v2 en UNA llamada y los borrados en otra.
- Copy: leer el creativo una vez y reusar el mismo texto (no volver a pedir campos que no hacen falta: object_story_spec + url_tags alcanzan).
- No leer capturas grandes: alcanza 1 cuadro de 270x480.
- Si vuelve a rechazar: el siguiente sospechoso es "Mostantol magyarul is elerheto" ("ahora disponible en <idioma>"), que Franco pidio dejar.

## Razonamiento que funciono
- Franco pidio "igual que antes": primero se busca el antecedente en el cerebro, no se inventa.
- Se tomo de Rumania el metodo (OCR + blur + v2 + borrar), pero el alcance lo puso Franco (solo nombre y autor): orden directa > copia literal del caso viejo.
- Verificacion por artefacto: OCR del mp4 final, no "el script corrio".

Relacionado: [[ingenieria-inversa-clon-sabiduria-oculta-tr-2026-11-23]] [[2026-11-28-meta-apelacion-abierta-sigue-disapproved]]
- 2026-12-05: POV2 ads 3 HU (camp VARIACIONES POV) rechazado -> v2 <ID> con autor difuminado (ocr-difuminar-video.py), viejo DELETED. Leccion: video sin 'source' por API = identificar el mp4 local comparando miniaturas de Meta vs cuadros (dif 1,2 vs 5+); meta_ads.py no acepta SEE_DETAILS y el conector no esta habilitado en CP CEREBRO -> via ADS_POST de pagina (_staging/italia-so-rehacer-2026-12-02/armar2.py) + object_story_id.
