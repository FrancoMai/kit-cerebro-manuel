# Propuesta 2026-11-18: PAYLOAD DORADO + UN SOLO PASO (Meta, anuncios)

Accion: ADD de una nota nueva (02-notas/payload-dorado-anuncio-meta.md) + UPDATE de la leccion 2026-11-17-meta-anuncios-simples-nunca-flexibles (pasa a ser la unica leccion de "como se arma un anuncio") + SUPERSEDE de 5 propuestas sueltas de hoy. Recurrencia: SI, 5+ veces la misma causa (3 strikes superado): checklist unico dentro de meta-armador/meta-auditor, sin agente nuevo.

## Senal
Se arregla un campo del anuncio (flex, mejoras IA, link, titulo, Instagram, cantidad) y se desacomoda otro; Franco ve en el editor algo distinto de lo que dijo la API.

## Causa raiz (verificada)
No hay UN payload completo: las reglas viven en 6+ lecciones y 2 agentes, el armador reteclea el creativo cada vez, y los updates parciales (ads_update_entity con un campo, "3 updates separados" en meta-armador linea 59) pisan lo ya puesto. Encima cada vuelta se verifico con un proxy distinto (API, borrador, editor, publicado).

## Hallazgos de contradicciones (a corregir en el mismo parche)
1. meta-armador linea 59 ("3 updates separados") contradice "creativo inline completo" de la leccion: se elimina.
2. meta-armador linea 18 apaga extras con update suelto (opt_out_features): se reemplaza por reenviar el creativo completo.
3. meta-auditor 0a dice "el borrador no se audita"; meta-armador linea 54 certifica leyendo lo publicado; la propuesta 2026-11-18-meta-verificar-editor-real-y-reaplicar-creativo-completo exige verificar-borrador-meta.py obligatorio. Decision: la verdad es LO PUBLICADO (Franco 2026-11-18); el verificador es opcional. Esa propuesta se SUPERSEDE (no aplicar su linea de INDEX ni su parche "verificador obligatorio").
4. Hora: meta-armador linea 55 dice "manana 00:00 AR"; la hora es la de la CUENTA (francia = UTC+1, "+0100"), no -0300.

## Nota nueva: 02-notas/payload-dorado-anuncio-meta.md (contenido)
Frontmatter: type nota, created 2026-11-18, tags [meta-ads], status vigente, moc moc-meta-ads, source "yo, sesion 2026-11-18". H1 + "## Punto clave": un anuncio se crea UNA vez con todo esto; se publica; se lee lo publicado con la lista de abajo; si falla algo, se reenvia el creativo COMPLETO.

ORDEN FIJO: 0) cuenta <ID> + zona de la cuenta (ads_get_ad_accounts: timezone; francia = +0100) -> 1) campana (promoted_object null, nombre) -> 2) conjunto (sin publisher_platforms ni *_positions; start_time = manana 00:00 con la zona de la cuenta, ej. 2026-11-19T00:00:00+0100; mismo start en campana) -> 3) anuncios (listar existentes antes, regla 65) -> 4) publicar (ads_activate_entity por tipo; el candado del hook exige sellos: correr chequeo-lanzamiento.py ANTES, no al final) -> 5) leer lo publicado y contar.

PLANTILLA (todos los valores salen de la ficha; nada retipeado):
```
ads_create_ad:
  name: "PS - <oferta> - V<n>"   (PC - si es prospeccion)
  tracking_specs: [{"action.type":["offsite_conversion"],"fb_pixel":["<pixel de la ficha>"]}]
  conversion_domain: "<dominio de la landing>"
  creative (INLINE, completo):
    object_story_spec:
      page_id: <Good Living Today>
      video_data:
        video_id: <ultimo video aprobado, estado.md>
        image_url: <miniatura>            # omitirla = error 1443226
        message: <texto principal de la ficha>
        title: "🎁 -75% OFF · <oferta vigente>"
        link_description: "⭐⭐⭐⭐⭐ 5/5 - <frase corta idioma del mercado> ✅"
        call_to_action: {type: SEE_DETAILS, value: {link: <URL exacta landing>}}
    url_tags: "utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}"
    destination_spec: {"destination_type":"WEBSITE_AND_SHOP_OPT_OUT"}   # objeto, dentro del creative
    degrees_of_freedom_spec: solo enhance_cta e inline_comment OPT_IN; todo lo demas OPT_OUT (incluye reveal_details_over_time)
  NO enviar: is_creative_flex_feature_aware, standard_enhancements, asset_feed_spec, instagram_user_id, publisher_platforms.
```

LISTA UNICA DE VERIFICACION (se lee UNA vez, sobre lo PUBLICADO, con ads_get_creatives + ads_get_ad_entities; la usan armador Y auditor):
1 cantidad de anuncios = ficha (1-1-3); 2 cuenta = francia; 3 start_time con zona de la cuenta; 4 nombre PS-/PC-; 5 video_id = ultimo aprobado, 1 solo video_data; 6 sin asset_feed_spec / flex false; 7 mejoras IA solo las 2; reveal_details apagado; 8 link exacto + SEE_DETAILS; 9 title con 🎁 y oferta; 10 link_description con ⭐⭐⭐⭐⭐ ... ✅; 11 url_tags + tracking_specs + conversion_domain; 12 destination WEBSITE_AND_SHOP_OPT_OUT; 13 conjunto sin publisher_platforms/positions; 14 page = Good Living Today, sin instagram_user_id; 15 active_errors vacio.
Un borrador que se ve vacio en el editor NO es falla; solo cuenta lo publicado.

UN SOLO PASO: crear completo desde la plantilla -> publicar -> leer con la lista -> si algo falla, reenviar el creativo COMPLETO (jamas un campo suelto, jamas el update parcial) -> releer solo lo corregido. Se verifica al final, no en cada paso.

## Causa raiz en una frase
Un payload completo no existia: cada vuelta se retipeaba y se parchaba un campo suelto, pisando otro.

## Leccion (UPDATE de 2026-11-17-meta-anuncios-simples-nunca-flexibles; reemplaza su cuerpo, <=1500 car.)
```
---
type: leccion
created: 2026-11-17
tags: [meta-ads]
moc: moc-meta-ads
status: vigente
source: "yo, sesion 2026-11-18 (correccion de Franco, Fegato IT)"
---
# Anuncio de Meta: un payload dorado, un solo paso (2026-11-18)
## Punto clave
Todo anuncio se crea de una vez con el payload completo de [[payload-dorado-anuncio-meta]], se publica y se lee lo publicado con UNA lista. Si algo falla se reenvia el creativo completo; nunca un campo suelto.
## Error
Fegato IT: 5+ vueltas (flex, mejoras IA, revelar detalles, link/boton, Instagram, 6 anuncios, titulo sin emoji, hora -0300, candado). Cada arreglo suelto desacomodaba otro campo y cada vuelta se verifico con un proxy distinto.
## Accion
1. Armar: copiar la plantilla; los valores salen de la ficha, no se retipea.
2. Orden: cuenta/zona -> campana -> conjunto -> anuncios -> publicar -> leer.
3. Verificar una vez, sobre lo publicado, con la lista de la nota; armador y auditor usan la MISMA lista.
4. Correccion = creativo completo con image_url, nunca update parcial.
5. Hora = zona de la cuenta (francia +0100).
Casos: Fegato IT camp <ID>.
```

## Linea de INDEX (<=40 palabras; reemplaza las lineas 87 y 88 de meta-ads)
- **Creas, corriges o apruebas un anuncio Meta** -> payload completo de [[payload-dorado-anuncio-meta]] en un paso; publicar y leer lo publicado con la lista unica; falla = reenviar creativo completo, nunca campo suelto; hora de la cuenta. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Linea de checklist (<=220, sin oferta)
2026-11-18 meta-armador, meta-auditor: Crea desde [[payload-dorado-anuncio-meta]], publica, lee lo publicado con su lista unica; si falla reenvia el creativo completo, nunca un campo suelto; hora = zona de la cuenta.

## Parches exactos (agentes/skills; ninguno aplicado)
- meta-armador, linea 14-18: reemplazar "CONFIG CERRADA" + "DESPUES de crear..." por: "Crear con el payload de payload-dorado-anuncio-meta; leer lo publicado con su lista; correccion = creativo inline completo". Borrar la regla de apagar extras con ads_update_entity suelto.
- meta-armador, linea 55 ("1) start_time = manana 00:00 AR"): cambiar a "manana 00:00 en la zona de la cuenta (francia +0100); leerla con ads_get_ad_accounts".
- meta-armador, linea 59 ("3 updates separados"): ELIMINAR; sustituir por "un solo creativo inline completo".
- meta-armador, linea 60: citar la lista unica; verificar-borrador-meta.py queda opcional.
- meta-auditor, lineas 0a y 14: reemplazar los puntos por "aplicar la lista unica de verificacion de payload-dorado-anuncio-meta (items 1-15) sobre lo publicado"; agregar items 3 (zona), 4 (nombre PS-/PC-), 13 (publisher_platforms) que hoy faltan en 0a. No pedir verificar-borrador-meta.py.
- meta-auditor, linea 26 (item 10): quitar "ver 0a" duplicado, citar la nota.
- skills lanzar-oferta y meta-ads (seccion armado de anuncios): una linea "Armar anuncios = payload-dorado-anuncio-meta (orden fijo, un paso)"; creativos: en la seccion de entrega a Meta, misma linea. Correr chequeo-lanzamiento.py ANTES de activar (el candado del hook se cumple por sellos, no se rodea).
- hook-armado-meta.py: ya frena lo esencial; sugerir (no aplicado) que tambien niegue start_time sin offset de la cuenta.

## Compuerta de techo / fusiones
Lecciones meta-ads activas: ~19 archivos con "meta" en el nombre (>= 8) -> proponer fusionar por recurrencia, con confirmacion de Franco (regla 5): (a) 2026-11-10-checklist-fijo + 2026-11-17-simples-nunca-flexibles + 2026-11-17-instagram-siempre-prendido + 2026-11-18-titulo-y-descripcion-con-molde-fijo -> una sola "como se arma un anuncio" (la actualizada arriba); (b) 2026-10-12-meta-ads-instagram-sin-cuenta queda reemplazada por la de Instagram siempre prendido; (c) 2026-10-12-meta-ads-anuncios-inmutables-tener-todo-antes pasa a ser ejemplo dentro de (a). Las de bot/cuenta/descorche no se tocan.

## Propuestas de hoy que quedan SUPERSEDIDAS por esta (descartar al aplicar)
2026-11-18-meta-verificar-editor-real-y-reaplicar-creativo-completo (verificador obligatorio contradice "manda lo publicado"), 2026-11-18-meta-titulo-y-descripcion-de-la-oferta-con-emoji (queda dentro de la plantilla), 2026-11-18-meta-borrador-link-data-y-tienda-apagada y 2026-11-18-meta-lo-que-vale-es-lo-publicado (se absorben). Revisar con auditor-aprendizajes que no queden dos lineas de INDEX para lo mismo.

## Fila para registro-pruebas-meta-ads
No aplica (no es una prueba de embudo).

APRENDIZAJE: Toda tarea repetitiva en Meta se hace desde UNA plantilla completa guardada en una nota; se publica, se verifica una vez sobre lo publicado con una sola lista compartida por armador y auditor, y una falla se corrige reenviando el objeto completo, nunca un campo suelto.
