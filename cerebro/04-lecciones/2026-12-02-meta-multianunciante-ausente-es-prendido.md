---
type: leccion
created: 2026-12-02
tags: [meta-ads]
status: activa
moc: moc-meta-ads
validada: 2026-12-02
---
# Meta: multianunciante ausente = prendido, y el verificador miraba el campo equivocado

## Punto clave
Franco vio multianunciante, "lo mas destacado del sitio web" y "formato secuencias" prendidos en muchos anuncios. Causas: (1) la plantilla payload-meta.py no mandaba contextual_multi_ads OPT_OUT y Meta lo prende por defecto; (2) payload-meta.py verificar buscaba degrees_of_freedom_spec.creative_features, pero Meta lo devuelve como creative_features_spec, asi que site_extensions y carousel_to_video nunca se vieron. Arreglado: plantilla, verificador (ausente = ROJO) y hook-armado-meta.py que frena el anuncio.

## Que hacer
- Todo creativo: contextual_multi_ads OPT_OUT; solo enhance_cta + inline_comment.
- Verificar pidiendo contextual_multi_ads en fields; si no viene, es ROJO.
- Arreglar lo publicado: creativo nuevo con el mismo posteo (object_story_id) y url_tags, de a uno con pausas al azar.
- SECUENCIA Y LO MAS DESTACADO DEL SITIO (Franco 2026-12-02, medido en el Administrador): NO estan en degrees_of_freedom_spec. Van en el creativo como "format_transformation_spec":[{"data_source":["none"],"format":"carousel"},{"data_source":["none"],"format":"sa_collection"},{"data_source":["none"],"format":"video_slideshow"}] (+ creative_sourcing_spec.destination_screenshot_spec OPT_OUT). Ausente = Meta los prende. La API puede decir todo OPT_OUT y el Administrador mostrarlos Activados: verificar SIEMPRE format_transformation_spec y mirar 1 anuncio en el Administrador.
- Correccion de opciones de Meta: probar en 1 anuncio y mirar el Administrador; recien ahi en masa, y al final abrir 1 al azar en el Administrador. La API sola no alcanza (2026-12-02).

- Caso 2026-12-02: 6 anuncios nuevos en CP CEREBRO (2 ofertas RO) creados por Graph API salieron sin format_transformation_spec = Secuencia y Lo mas destacado PRENDIDOS; el hook solo cuidaba el conector MCP.
- Toda proteccion de Meta va en el punto por donde pasa TODO POST de creativo (blindaje_meta.py dentro de meta_ads._pedir), nunca en un solo camino.
- Prueba valida = `py -3 ~/herramientas/payload-meta.py vivo --campana <id>` en VERDE. Una frase en estado.md (META-VERIF) no prueba nada.
