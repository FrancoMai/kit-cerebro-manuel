---
propuesta: UPDATE (2 reglas; fusionar en leccion existente 2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia + nueva 2026-11-24-meta-campana-no-esta-lanzada-hasta-ver-anuncios-vivos)
fecha: 2026-11-24
---
# Propuesta aprendiz

## Senal de deteccion
(1) Franco ve un anuncio armado con copy sin todos los emojis o sin algun detalle (titulo, texto principal, descripcion, estrellas). (2) Se lanza una campana y se avisa a Franco que espere aprobacion, o se la da por lanzada con anuncios en revision/rechazados.

## Causa raiz
(1) Al armar o clonar anuncios se "resume" el copy en vez de copiarlo caracter por caracter (emojis incluidos). (2) No existe un paso de seguimiento: el armador termina al publicar y nadie vuelve a mirar el estado vivo de Meta.

## Leccion (borrador, <=1.500 caracteres)
---
type: leccion
created: 2026-11-24
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Copy completo y seguimiento de aprobacion
## Punto clave
El copy del anuncio cuenta entero: emojis, titulo, texto principal, descripcion y estrellas. Y un anuncio no esta lanzado hasta verlo aprobado.
## Accion
1. Al armar o clonar: copiar el copy literal del molde/original, emojis incluidos; comparar caracter por caracter con lo publicado (ads_get_creatives) antes de dar listo.
2. Tras publicar: revisar el estado vivo a los 15 min. En revision = volver a mirar a los 15 min, y asi hasta que todos queden activos o programados.
3. Si Meta rechaza uno: leer la causa (active_errors, ads_get_errors), rehacer, borrar lo anterior (regla 65) y repetir el ciclo hasta todo perfecto.
4. Nunca pedirle a Franco que espere la aprobacion ni cerrar el turno con anuncios en revision.

## Linea de INDEX
- [meta-ads] Estas por armar/clonar un anuncio o por publicar una campana: copy literal con TODOS los emojis y detalles; tras publicar re-revisar cada 15 min hasta todos activos, rechazo = rehacer solo (regla 65) -> [[2026-11-24-copy-anuncio-completo-y-revision-post-lanzamiento]]

## Linea de checklist (<=220)
2026-11-24 meta-armador: copia el copy literal con todos los emojis y detalles; tras publicar revisa cada 15 min hasta todos activos y rehace solo los rechazados [[2026-11-24-copy-anuncio-completo-y-revision-post-lanzamiento]]

## Parches exactos
- meta-armador, seccion POST-PUBLICACION (linea 62 del bloque de pasos): reemplazar "RECHAZO: ... AVISAR A FRANCO" por "RECHAZO: entender la causa, rehacer y borrar lo anterior (regla 65) sin avisar para esperar; revisar cada 15 min hasta ver TODOS activos/programados".
- meta-armador, puntos 5 y 6: agregar "copiar emojis y todo detalle del copy original; ninguno se omite (titulo, texto principal, descripcion, estrellas)".
- skill lanzar-oferta y clonar-oferta, paso de Meta: mismo texto; el cierre exige estado vivo de todos los anuncios (no IN_PROCESS) antes de "listo".
- meta-auditor: chequeo nuevo "copy publicado == copy origen, emojis incluidos" y "todos los anuncios activos/programados".

## Recurrencia
Parcial: ya hay leccion 2026-11-24-meta-campana-no-esta-lanzada-hasta-ver-anuncios-vivos (misma familia: 2da vez) y payload dorado (copy). Si se repite, 3 strikes = checklist dentro de meta-armador (ya propuesto arriba), no agente nuevo.

## Accion
UPDATE
