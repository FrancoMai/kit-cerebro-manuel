# Propuesta aprendiz 2026-12-04: campo que la app no puede leer (error #3) no se declara apagado

Accion: UPDATE (no ADD). Fusionar en la leccion propuesta `2026-12-04-meta-verde-api-no-prueba-mejoras-ia-en-la-ui` (misma carpeta, aun sin escribir en 04-lecciones) como punto de Accion nuevo; no crear leccion aparte.
Recurrencia: SI, 4ta vez de la causa "mejoras IA dadas por apagadas sin mirar la UI" (2026-12-02 multianunciante, 2026-12-02 secuencia/destacado, 2026-12-04 onsite_destinations, 2026-12-04 website_media_spec) = checklist mecanico dentro de meta-armador, meta-vigia y payload-meta.py. No hace falta agente nuevo.

## Senal de deteccion
Un GET de un campo del creativo da `error #3 'Application does not have the capability'`, o el campo enviado no vuelve al releerlo (Meta lo descarta en silencio). Ejemplo: creative_sourcing_spec.website_media_spec = "Lo mas destacado del sitio web" en Origenes de anuncios.

## Causa raiz
Claude tomo como hecho que el campo se apago porque lo ENVIO, cuando la app no podia escribirlo ni leerlo, y no lo comparo con el Administrador antes de decir "listo".

## Leccion (punto a sumar en la Accion de la leccion de destino)
- Campo que la app no puede leer (error #3) o que Meta descarta al crear = estado DESCONOCIDO. No se reporta como apagado. Al cierre se le dice a Franco "PENDIENTE UI: <opcion>, en N anuncios" y se ofrece 1 de 2 caminos. 1) Claude in Chrome lo apaga en la UI, con pocas acciones y sin hacerlo de noche (SEGURIDAD META). 2) Pedir el permiso de app que falta.
- Si payload-meta vivo da VERDE, eso solo vale para los campos que pudo leer. Tiene que listar aparte los que quedaron SIN VERIFICAR.
- No reintentar por otras vias que ya se midieron como trabadas: en el MCP, advantage_plus_creative_opt_out_features no acepta 'website_media', y ads_update_entity con un creativo nuevo cae en el falso error 3858720 (pide CTA con object_story_id). Dos intentos iguales significan cambiar de via.
- format_transformation_spec con data_source none SI apaga Secuencia, pero NO apaga "Lo mas destacado del sitio web" de Origenes de anuncios. Se midio en CP CEREBRO 2 el 2026-12-04, con la captura de Franco.

## Linea de INDEX (meta-ads; reemplaza la de la propuesta de destino)
- Mejoras IA: VERDE de API no prueba la UI; campo con error #3 o descartado = PENDIENTE UI, nunca "apagado" [[2026-12-04-meta-verde-api-no-prueba-mejoras-ia-en-la-ui]]

## Linea de checklist (meta-armador, meta-vigia, meta-auditor)
- 2026-12-04 | meta-armador, meta-vigia | Campo con error #3 o que no vuelve al releer = PENDIENTE UI a Franco; nunca "apagado" ni "listo" [[2026-12-04-meta-verde-api-no-prueba-mejoras-ia-en-la-ui]]

## Moldes a cambiar (`propagar-regla.py buscar "destacado del sitio"`, 12 moldes)
1. ~\cerebro\.claude\agents\meta-armador.md, l.101, y meta-vigia.md, l.42 (SECUENCIA Y LO MAS DESTACADO): cambiar la primera frase por "SECUENCIA (Franco 2026-12-02): se apaga con format_transformation_spec [...]. LO MAS DESTACADO DEL SITIO WEB (Origenes de anuncios) = creative_sourcing_spec.website_media_spec: la app no lo lee (error #3) y Meta lo descarta al crear (medido 2026-12-04). Al cierre va como PENDIENTE UI, nunca como apagado."
2. meta-armador.md l.10 y meta-vigia.md l.11 (MEJORAS IA, MECANICO): cambiar "les pone solo multianunciante, Secuencia y Lo mas destacado en OPT_OUT" por "pone en OPT_OUT multianunciante y Secuencia; Lo mas destacado del sitio web NO se puede asegurar por API (PENDIENTE UI)".
3. meta-auditor.md l.95: la misma frase del punto 1. Si un campo esta SIN VERIFICAR, el auditor no puede APROBAR "mejoras OK".
4. ~\herramientas\payload-meta.py l.142: el VERDE agrega " | SIN VERIFICAR por API: website_media_spec (Lo mas destacado del sitio web) = PENDIENTE UI". Ademas, todo GET que de error #3 en un campo lo suma a esa lista y no lo calla.
5. ~\herramientas\blindaje_meta.py l.16: cambiar el comentario "Secuencia y Lo mas destacado del sitio = esto" por "Secuencia = esto; Lo mas destacado del sitio web (website_media_spec) NO: Meta lo descarta, ver la UI (2026-12-04)".
6. ~\.claude\projects\c--Users-franc-cerebro\memory\feedback-mejoras-ia-receta-ui-y-tienda.md, ultima vineta (REGRESION): cambiar "'Lo mas destacado del sitio web' y Secuencia se apagan con format_transformation_spec" por "Secuencia se apaga con format_transformation_spec; Lo mas destacado del sitio web no (medido en la UI 2026-12-04): PENDIENTE UI".
7. ~\cerebro\02-notas\ficha-lanzamiento-vigente.md l.34 y payload-dorado-anuncio-meta.md l.110: sumar "Lo mas destacado del sitio web = PENDIENTE UI hasta verlo (la app no lo lee)".

Patron viejo para `propagar-regla.py viejo`: "Secuencia y Lo mas destacado del sitio = esto" y "Secuencia y Lo mas destacado en OPT_OUT".

## Pendiente tecnico (no es regla)
Averiguar que permiso de app o que nivel de acceso habilita creative_sourcing_spec (error #3). Mientras no se resuelva, apagarlo en la UI por Claude in Chrome en CP CEREBRO 2, con pocas acciones y ritmo humano, despues del OK de Franco si son muchos anuncios publicados (CAMBIO MASIVO = AVISAR ANTES).

APRENDIZAJE: lo que la app no puede leer ni escribir no se declara hecho; se informa como pendiente de UI o de permiso.
