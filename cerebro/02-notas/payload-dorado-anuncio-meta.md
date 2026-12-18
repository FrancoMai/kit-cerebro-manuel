---
type: nota
created: 2026-11-18
tags:
  - meta-ads
status: vigente
moc: moc-meta-ads
source: "yo, sesion 2026-11-18 (correccion de Franco sobre Fegato IT)"
---

# Payload dorado de anuncio Meta: un solo paso (2026-11-18)

## Punto clave
Un anuncio se crea UNA vez con todo lo de abajo, se publica y se lee lo PUBLICADO con la lista de 15 items. Si algo falla, se reenvia el creativo COMPLETO; nunca un campo suelto. Armador y auditor usan la MISMA lista: asi no se contradicen.

Se genera con payload-meta.py; no se escribe a mano (`py -3 ~/herramientas/payload-meta.py --oferta <carpeta> --tz-offset <offset>`).

## Orden fijo
0. Cuenta = la de cuenta-del-dia.py (Franco 2026-12-18: TESTEOS GLOBAL act_<CUENTA_META> testeos; ESCALA Winners act_<CUENTA_META> escalas; ESCALA GLOBAL S/O act_<CUENTA_META> S/O), hora Argentina -0300 (ZONA HORARIA 2026-12-01); sin conector MCP: por Graph API (meta_ads.py).
1. Campana: `promoted_object` null (regla 17), nombre de la ficha.
2. Conjunto: sin `publisher_platforms` ni `*_positions`; `start_time` = manana 00:00 en el numero leido del start_time, sin importar la zona de la cuenta (ej. 2026-11-19T00:00:00+0100).
3. Anuncios: listar los existentes ANTES (regla 65); crear con la plantilla.
4. Publicar SOLO con orden "lanza X" (regla 14), despues de correr `chequeo-lanzamiento.py` (el candado del hook se cumple con los sellos "videos" y "meta"; nunca se rodea).
5. Leer lo publicado y contar.

## Plantilla (los valores salen de la ficha; nada se retipea)
```
ads_create_ad:
  name: "PS - <oferta> - V<n>"   (PC - si es prospeccion)
  tracking_specs: [{"action.type":["offsite_conversion"],"fb_pixel":["<pixel de la ficha>"]}]
  conversion_domain: "<dominio de la landing>"
  creative (INLINE, completo):
    object_story_spec:
      page_id: <ID>  # Create True Life (Franco 2026-12-18); Sabiduria Oculta: <ID>
      video_data:
        video_id: <SOLO de anuncios-finales/VIGENTES.json, bytes verificados>
        image_url: <miniatura>            # omitirla = error 1443226
        message: <texto principal de la ficha>
        title: "🎁 -75% OFF · <oferta vigente de la ficha>"   link_description: "⭐⭐⭐⭐⭐ 5/5 - <frase corta en el idioma del mercado> ✅"   (UNA sola descripcion; ver Molde abajo)
        call_to_action: {type: SEE_DETAILS, value: {link: <URL exacta de la landing>}}
    url_tags: "utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}"
    destination_spec: {"destination_type":"WEBSITE_AND_SHOP_OPT_OUT"}   # objeto, dentro del creative
    (mejoras IA NO van en el creativo: degrees_of_freedom_spec las IGNORA, verificado 2026-11-18)
DESPUES de crear, en cada anuncio: ads_update_entity entity_type=ad, fields SOLO {"advantage_plus_creative_defaults":"OFF","advantage_plus_creative_features":["inline_comment"]} -> ads_activate_entity con los 3 object_ids.
NO enviar: is_creative_flex_feature_aware, standard_enhancements, asset_feed_spec, instagram_user_id, publisher_platforms.
```

## Lista unica de verificacion (se lee UNA vez, sobre lo PUBLICADO, con ads_get_creatives + ads_get_ad_entities)
1. Cantidad de anuncios = ficha (hoy 1-1-3).
2. Cuenta = TESTEOS GLOBAL / ESCALA Winners / ESCALA GLOBAL S/O segun cuenta-del-dia.py (Franco 2026-12-18).
3. start_time con la zona de la cuenta.
4. Nombre PS-/PC-.
5. video_id = el de VIGENTES.json; un solo video_data.
6. Sin asset_feed_spec; flex no es true.
7. Mejoras IA: solo inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), Franco 2026-12-05); "revelar detalles" apagado.
8. Link exacto de la landing + boton SEE_DETAILS.
9. title segun el molde (🎁 -75% OFF · oferta de la ficha).
10. link_description segun el molde (⭐⭐⭐⭐⭐ 5/5 - frase ✅), una sola, en video_data.
11. url_tags + tracking_specs + conversion_domain.
12. destination_spec WEBSITE_AND_SHOP_OPT_OUT.
13. Conjunto sin publisher_platforms ni positions.
14. Pagina = Create True Life (page_id <ID>; Sabiduria Oculta: su pagina <ID>) (Franco 2026-12-18; Good Living Today <ID> y Good Life Today <ID> nunca mas); sin instagram_user_id.
15. active_errors vacio.

Un borrador que se ve vacio en el editor NO es falla; solo cuenta lo publicado.

## Un solo paso
Crear completo desde la plantilla -> publicar (con orden) -> leer con la lista -> si algo falla, reenviar el creativo COMPLETO (jamas un campo suelto ni update parcial) -> releer solo lo corregido. Se verifica al final, no en cada paso.

Si el anuncio ya gasto, tiene ventas o es de una oferta activa (regla 44): no se reenvia encima sin orden de Franco; se crea el corregido como anuncio nuevo y se borra el viejo (regla 65).

## Molde de titulo, descripcion y texto (todo anuncio)
- Titulo = "🎁 -75% OFF · <oferta vigente>" (regalo primero; el texto es la oferta de la ficha, en el idioma del mercado).
- Descripcion = UNA sola: "⭐⭐⭐⭐⭐ 5/5 - <frase corta en el idioma del mercado> ✅", en video_data.link_description. asset_feed_spec (varias descripciones) no sirve en Ventas.
- Texto principal LARGO, hablandole literal al avatar de la investigacion: varios dolores, deseos, beneficios y promesa; un angulo/nivel de conciencia distinto por anuncio; idioma del mercado.
- CTA siempre "Ver detalles" (SEE_DETAILS).

## Detalles tecnicos del conector (verificados 2026-11-10 y 2026-11-18)
- destination_spec completo: {"native_commerce_experience":{"shop":{"action_metadata":{"type":"DEFAULT"},"enroll_status":"OPT_OUT"}},"destination_type":"WEBSITE_AND_SHOP_OPT_OUT"}. "WEBSITE" solo es invalido. "Destinos personalizados" (Tienda) siempre apagado.
- Mejoras IA: SOLO inline_comment; enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero) (Franco 2026-12-05: genera standard_enhancements = argumentos de venta).
- "Destinos personalizados > Optimizar destino del sitio web" SIEMPRE APAGADO en todo anuncio de toda oferta (Franco 2026-11-29, error repetido en varios chats). La UNICA mejora IA permitida es comentarios relevantes (inline_comment); mejorar la llamada a la accion (enhance_cta) va APAGADA (Franco 2026-12-05). Ojo: esa opcion NO aparece en advantage_plus_creative_enhancements ni en degrees_of_freedom_spec: el chequeo por API da verde aunque este prendida. Hasta tener el campo de API verificado, se revisa en el Administrador (Editar > Destinos personalizados) antes de dar el anuncio por listo.
- Mejoras IA (2026-11-18, causa raiz): degrees_of_freedom_spec dentro del creativo NO las prende. Via que funciona: ads_update_entity sobre el ANUNCIO con advantage_plus_creative_defaults OFF + advantage_plus_creative_features [inline_comment], solo esos campos; publicar con ads_activate_entity (vuelve a revision).
- Verificar SIEMPRE: ads_get_creatives fields [advantage_plus_creative_enhancements] debe listar inline_comment OPT_IN, enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero) y standard_enhancements: no se pide; si Meta la prende sola al publicar se TOLERA y no es falla, Franco 2026-12-05. El eco del envio NO vale.
- Borrador nunca publicado: NO status DELETED + activate (error 1487839). Se borra con ads_update_entity discard_draft_changes=true sin fields (vista previa -> repetir con confirmation_token). Contar con object_state=draft = 0.
- start_time acepta "AAAA-MM-DDT00:00:00+0100" (offset de la cuenta, no -03:00 de Argentina).
- Instagram = pagina de Facebook: instagram_user_id e instagram_actor_id son rechazados por el conector. No es bloqueo ni paso para Franco: se usa el default y se anota.
- Editor: elegir IG = "Usar pagina de Facebook" vuelve a prender Tienda; reapagar en Editar > Destinos personalizados y verificar por API shop OPT_OUT.
- Aviso "no se entregara en N ubicacion": falla solo si nombra Instagram (= conjunto con ubicaciones fijadas: quitar y dejar automaticas). Si nombra Columna derecha de Facebook es advertencia menor.
- Para ver Instagram: ads_get_ad_preview con INSTAGRAM_STANDARD; effective_instagram_media_id vacio es un indicio, no una falla. No forzar "Usar pagina de Facebook" con la extension de Chrome.

## Antes de crear (tener todo, no crear con datos provisorios)
Presupuesto, pagina (ads_get_user_pages y elegir Create True Life <ID>; S/O <ID>), pixel visible desde la CUENTA (ads_get_datasets; el hook no lo ve), link definitivo, texto y titulo. Si algo cambia: rearmar limpio, borrar lo reemplazado (regla 65) y contar al final. Un borrador roto propio se descarta dentro del editor con solo esos anuncios seleccionados; nunca "Descartar borradores" de arriba (se lleva los ajenos) ni se deja "para el dueno".

## Reglas generales que siguen valiendo
- NUNCA decir "el conector no puede" sin probarlo (ads_update_entity y leer con ads_get_ad_entities). Si no hay via para algo menor, se sigue con el default; jamas un paso manual para Franco (regla 48).
- Instagram SIEMPRE prendido: "no usamos Instagram" = no usamos una CUENTA de Instagram. Prohibido publisher_platforms, *_positions e instagram_user_id.
- Tras publicar: leer estado vivo (ACTIVE, sin rechazo). Si Meta rechaza: informar la causa exacta, corregir con el creativo completo, republicar y releer.
- Meta no deja editar un creativo ya creado: por eso se crea completo una vez.

Historia (archivada en 99-archivo, ya absorbida aqui): checklist-fijo 2026-11-10, instagram-sin-cuenta 2026-10-12, instagram-siempre-prendido 2026-11-17, titulo-y-descripcion 2026-11-18, anuncios-inmutables 2026-10-12.
Relacionadas: [[2026-11-17-meta-anuncios-simples-nunca-flexibles]] (leccion viva), [[reglas-armado-campanas-meta]].

## Cierre y trampas del conector (Pressione Alta IT, 2026-11-19, medido)
- CIERRE OBLIGATORIO: editar un anuncio YA ACTIVO (mejoras IA, start_time) deja el cambio en BORRADOR sin publicar. Antes de decir "listo": ads_get_ad_entities object_state=draft (sin filtering, no lo soporta) sobre campana/conjunto/anuncios = 0 pendientes; si hay, meta-auditor + ads_activate_entity con entity_id + entity_type (obligatorios aunque vayan object_ids) y releer.
- Todas las ediciones Meta en UNA tanda y recien despues UN meta-auditor: cada ads_update_entity invalida su APROBAR (esta oferta: 11 meta-auditor, 5 meta-armador por editar de a una).
- ads_get_creatives no acepta ad_ids (usar creative_ids); degrees_of_freedom_spec no es campo valido en creativos.


- MULTIANUNCIANTE Y MEJORAS IA (Franco 2026-12-02, regla dura, error repetido): todo creativo lleva "contextual_multi_ads":{"enroll_status":"OPT_OUT"} (si falta, Meta lo PRENDE solo). Solo inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), Franco 2026-12-05); "Lo mas destacado del sitio web" (site_extensions), "Formato secuencias" (carousel_to_video) y todo lo demas OPT_OUT. Meta devuelve degrees_of_freedom_spec.creative_features_SPEC (el verificador solo miraba creative_features y no lo veia). Verificar con payload-meta.py vivo --campana <id> (lee Meta en vivo; reemplaza a verificar con .json, 2026-12-02) pidiendo fields advantage_plus_creative_enhancements,degrees_of_freedom_spec,contextual_multi_ads. Corregir lo publicado = creativo nuevo con object_story_id = effective_object_story_id del viejo (conserva likes/comentarios) + mismos url_tags, cambiado de a uno con pausas al azar; sin standard_enhancements (Meta ya no lo acepta).
- SECUENCIA Y LO MAS DESTACADO DEL SITIO (Franco 2026-12-02, medido en el Administrador): NO estan en degrees_of_freedom_spec. Van en el creativo como "format_transformation_spec":[{"data_source":["none"],"format":"carousel"},{"data_source":["none"],"format":"sa_collection"},{"data_source":["none"],"format":"video_slideshow"}] (+ creative_sourcing_spec.destination_screenshot_spec OPT_OUT). Ausente = Meta los prende. La API puede decir todo OPT_OUT y el Administrador mostrarlos Activados: verificar SIEMPRE format_transformation_spec y mirar 1 anuncio en el Administrador.

## Receta APROBADA por Franco (2026-12-10)
Referencia perfecta: anuncio "PC - V3 cantidades PT - APP PUBLICA CTA" (ex CP CEREBRO, Portugal Tablas). App Claude Cerebro 2.0 PUBLICADA; anuncio DE CERO (object_story_spec, nunca object_story_id); inline_comment + enhance_cta OPT_IN, todo lo demas OPT_OUT (standard_enhancements que Meta prende sola: tolerada). Vale para TODOS los anuncios en todas las cuentas. Ver [[conclusion-campanas-sin-gasto-app-en-desarrollo-2026-12-10]].
