---
type: leccion
created: 2026-12-10
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "Franco, chat cerebro-f2, 2026-12-10 (correccion); propuesta del aprendiz 2026-12-10"
---
# Anuncio por post id tambien lleva la receta de mejoras IA

## Punto clave
Todo anuncio, armado de cero o por post id (object_story_id), sale con "Lo mas destacado del sitio web" y "Coleccion" (opciones de visualizacion de formato) DESACTIVADAS. La tecnica da igual; tiene que quedar bien (Franco 2026-12-10). La lectura de la API no prueba nada: Meta borra lo que la app manda y el Administrador las muestra prendidas.

## Caso
2026-12-10, CP CEREBRO, prueba de la pagina nueva (5 campanas, 15 anuncios): un agente general-purpose armo los anuncios por post id. Por Graph todo salia OPT_OUT, pero Franco vio en el Administrador prendidas "Lo mas destacado del sitio web" y "Coleccion". 3er strike del mismo error (2026-11-20, 2026-12-02, 2026-12-10).

## Causa raiz
- El armado se hizo fuera de meta-armador y sin meta-auditor; nadie miro el resultado como lo ve Franco.
- Medido 2026-12-04/05: por post id con creativo de nuestra app, Meta borra website_media_spec y deja "Lo mas destacado" prendido. El unico camino que la dejo apagada (aprobado por Franco 05/12) fue el anuncio DE CERO por el MCP (ads_create_ad inline), y en CP CEREBRO el MCP no esta habilitado (is_ads_mcp_enabled=false, 2026-12-10).

## Que hacer
- Armado de anuncios Meta = SIEMPRE meta-armador + meta-auditor, nunca general-purpose.
- Antes de "listo": las dos opciones apagadas vistas como las ve Franco (borrador por MCP que muestre website_media_spec, o 1 anuncio en el Administrador). payload-meta.py vivo VERDE es necesario pero no alcanza.
- Si por API no quedan apagadas en esa cuenta: armar de cero por MCP donde este habilitado, o apagarlas en el Administrador (Claude in Chrome, de dia, pocas acciones). Nunca dejarlas prendidas ni dar por listo sin verlo.
- Corregir anuncios ya publicados con gasto = regla CAMBIO MASIVO (avisar antes).

Relacionadas: [[2026-12-02-meta-multianunciante-ausente-es-prendido]] [[2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia]]
