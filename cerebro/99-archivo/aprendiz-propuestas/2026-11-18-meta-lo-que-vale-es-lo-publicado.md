# Propuesta 2026-11-18: UPDATE de 2026-11-17-meta-anuncios-simples-nunca-flexibles (metodo nuevo: manda lo PUBLICADO)

Accion: UPDATE. Reemplaza la regla "el readback de la API solo NO aprueba / verificar-borrador-meta.py leyendo el editor" y la linea 87 de INDEX. Reemplaza tambien lo propuesto el mismo dia en `2026-11-18-borrador-meta-prueba-es-la-vista-de-franco.md` y `2026-11-18-meta-verificar-editor-real-y-reaplicar-creativo-completo.md` (quedan descartadas si esta pasa). Recurrencia: 5+ vueltas de la misma causa (borrador vs realidad); el cierre es cambiar el metodo, no sumar otro chequeo.

## Senal de deteccion
El borrador creado por API se ve vacio, flexible o sin textos en el editor, y se pierde tiempo "arreglando" un borrador.

## Causa raiz
Se trataba el borrador del editor como la verdad, pero el borrador por API puede verse vacio sin ser error; la verdad es el anuncio publicado.

## Leccion (UPDATE del archivo existente, reemplazar "Arreglo verificado")
## Punto clave
Metodo de Franco (2026-11-18, vale para CADA campana): (a) un borrador por API que se ve vacio en el editor NO es error; (b) se carga por API, se publica, y se revisa el anuncio PUBLICADO (texto, titulo, descripcion, link, boton, cantidad de anuncios) con ads_get_creatives y ads_get_ad_entities; (c) si algo esta mal se corrige y se revisa de nuevo.
## Accion
1. No perder tiempo en el borrador: cargar completo, publicar, leer lo publicado.
2. Para corregir un anuncio ya publicado: ads_update_entity con creative inline completo (video_data con image_url miniatura obligatoria, title, link_description, message, CTA SEE_DETAILS + link; url_tags; destination_spec WEBSITE_AND_SHOP_OPT_OUT; degrees_of_freedom_spec solo enhance_cta e inline_comment OPT_IN). Queda en borrador y se publica con "Revisar y publicar" del Administrador (ver propuesta de la via del editor).
3. Releer lo publicado tras cada correccion; cerrar solo con lectura limpia.

## Linea de INDEX (reemplaza la linea 87)
- **Creas o apruebas anuncio Meta** -> cargar por API, publicar y revisar lo PUBLICADO (texto, titulo, descripcion, link, boton, cantidad) con ads_get_creatives/ads_get_ad_entities; borrador vacio no es error; corregir y releer. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Linea de checklist (<=220)
- 2026-11-18 | meta-armador, meta-auditor | Se aprueba lo PUBLICADO leido por API (texto, titulo, descripcion, link, boton, cantidad); el borrador vacio no cuenta como error. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Parches exactos
- meta-auditor.md linea 49: reemplazar "APROBAR exige salida OK de verificar-borrador-meta.py ... El readback de la API solo = CORREGIR." por "APROBAR exige lectura del anuncio PUBLICADO con ads_get_creatives y ads_get_ad_entities (compuerta 0a completa + titulo, descripcion, cantidad). verificar-borrador-meta.py pasa a opcional."
- meta-auditor.md compuerta 0a (linea 15), cierre: cambiar "Si falta algo que el conector no deja leer..." por "Se lee sobre el anuncio publicado; el borrador no se audita".
- meta-auditor.md lineas 26 y 30 (10 y 14): "verificado en el borrador" -> "verificado en el anuncio publicado"; quitar BLOQUEAR por borrador vacio.
- meta-armador.md linea 54: cambiar "certifica el checklist leyendo el borrador ANTES de activar" por "carga por API, publica y certifica leyendo lo publicado; corrige y relee".
- Nota: el candado de lanzamiento bloqueo ads_activate_entity; Franco autorizo la via del editor ("Revisar y publicar"). Esa autorizacion es de este caso; no es regla general hasta que Franco lo diga.

## Fila para INDEX/checklist de recurrencia
5+ strikes de la misma causa: ya es checklist dentro de meta-armador/meta-auditor (arriba), sin agente nuevo.
