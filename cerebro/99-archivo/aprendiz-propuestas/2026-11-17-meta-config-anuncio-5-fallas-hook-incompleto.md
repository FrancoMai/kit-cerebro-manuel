# Propuesta: config de anuncio Meta, 5 fallas (UPDATE)

Accion: UPDATE de [[2026-11-17-meta-anuncios-simples-nunca-flexibles]] (linea 87 del INDEX) + parche a meta-armador, orquestador y hook. Recurrencia: 2da vez el mismo dia (flex + ahora CTA/URL/mejoras/revelar); 3er strike = checklist dentro de meta-armador y hook, no agente nuevo.

## Senal
Franco abre el Administrador y ve: mejoras IA distintas de enhance_cta + inline_comment, "revelar detalles con el tiempo" activo, URL de landing equivocada u omitida, boton distinto de "Ver detalles", anuncios flexibles o video que no es el ultimo auditado.

## Causa raiz
El armador creaba con valores por defecto del conector y nadie leia el borrador contra una lista cerrada; hook-armado-meta.py solo valida UTM/tracking, no CTA, URL exacta de la oferta ni mejoras.

## Leccion (UPDATE, agregar a la existente, <=1500 car.)
Todo anuncio Meta, al armarlo, cumple LOS 5 a la vez y se lee del borrador antes de "listo":
1. degrees_of_freedom_spec: SOLO enhance_cta e inline_comment OPT_IN; todo el resto OPT_OUT (incluido "revelar detalles con el tiempo").
2. link = URL exacta de la landing de ESA oferta (de la ficha unica), en TODOS los anuncios.
3. call_to_action SEE_DETAILS ("Ver detalles").
4. Anuncio simple, nunca flexible.
5. UN solo video por anuncio: el ULTIMO render realmente auditado (sello del video-auditor en estado.md), nunca uno viejo.
Franco: no se le pregunta, ya se sabe hacer; no puede repetirse.

## Linea INDEX (reemplaza la 87)
- **Creas un anuncio en Meta** -> 5 fijos: solo enhance_cta + inline_comment (sin "revelar con el tiempo"), URL exacta de la landing de la oferta, boton Ver detalles, simple (no flexible), 1 video = el ultimo auditado; releer DRAFT. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Checklist (<=220 car.)
- 2026-11-17 | meta-armador, orquestador | Al armar un anuncio: solo mejoras enhance_cta+inline_comment, URL exacta de la landing, boton Ver detalles, no flexible, 1 video = ultimo auditado; leer el DRAFT. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Parches exactos (no aplicados)
- meta-armador, seccion de creacion de anuncio: agregar los 5 puntos como lista cerrada y paso final "releer borrador y comparar uno a uno; reportar tabla campo/valor".
- orquestador, paso previo a activar: leer el DRAFT de cada anuncio (no confiar en el informe del armador) y comparar con los 5 puntos.
- hook-armado-meta.py: agregar chequeos que frenen si falta call_to_action.type==SEE_DETAILS, si el link no coincide con la URL de la landing de la ficha unica, si degrees_of_freedom_spec tiene OPT_IN fuera de enhance_cta/inline_comment, o si hay mas de un video / flex=true.
- meta-auditor: BLOQUEA por cualquiera de los 5.

## Fila registro-pruebas-meta-ads
No aplica (no es prueba de embudo).
