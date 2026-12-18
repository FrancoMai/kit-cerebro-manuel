# Propuesta aprendiz 2026-11-10: validez del anuncio se prueba temprano y se lee en active_errors

Accion: UPDATE (linea 68 de INDEX.md y leccion 2026-11-10-meta-ads-checklist-fijo-de-anuncio-fecha-identidad-destino-copy) + parches de agente/nota. Recurrencia: 2da vez de "verificado por payload/proxy" (ver regla 9 de CLAUDE.md); aun no 3 strikes, pero va como compuerta dentro de meta-armador/meta-auditor, no agente nuevo.

## Senal de deteccion
Se arma un anuncio de Meta en borrador por conector y se declara "limpio/verificado" sin haber leido validation_status ni active_errors; o el primer intento de publicar ocurre despues de armar todos los anuncios.

## Causa raiz (una frase)
El checklist de armado se dio por valido leyendo el payload (UTM, CTA, pixel, texto) y nunca se probo contra la unica prueba real de validez (validation_status / active_errors / publicar), que se dejo para el final.

## Cronologia del error
1. Regla vigente del manual: 3 descripciones en 3 entradas de asset_feed_spec.descriptions. Eso vuelve al anuncio creatividad dinamica; en conjunto no dinamico Meta rechaza (1885998).
2. El creative inline por conector deja standard_enhancements junto a las funciones individuales: error 3858504; ads_update_entity no puede cambiar degrees_of_freedom_spec ni advantage_plus_creative_defaults. Se arreglo ~1 h despues a mano en Ads Manager.
3. El 3858504 tapaba al 1885998: salio recien al corregir el primero.
4. Se dijo "ads 02-05 limpios, active_errors [] / publish_error null" con estado viejo o leyendo el payload; lecturas posteriores dieron HAS_ERRORS.
5. Primer intento de publicar: tras los 5 borradores, con ads_activate_entity mal formado (sin entity_id/entity_type) varias veces antes de leer el error real.

## Leccion propuesta (<=1.500 caracteres)
---
type: leccion
created: 2026-11-10
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Meta: la validez del anuncio se prueba con el primero y se lee en active_errors

## Punto clave
Un borrador "completo" segun el payload no es un borrador valido. La unica prueba es validation_status distinto de HAS_ERRORS y active_errors vacio en CADA anuncio. Un error puede tapar a otro: releer despues de cada correccion.

## Accion
1. Crear solo el anuncio 1 en el borrador; leer su validation_status y active_errors. Con 0 errores, armar los demas. Con errores, corregir antes de seguir (el arreglo vale para los 5).
2. "Verificado" = lectura fresca de validation_status y active_errors de cada anuncio, el mismo turno en que se afirma. Nunca decir "limpio" con un estado viejo ni solo por payload.
3. Descripciones multiples (asset_feed_spec.descriptions) exigen conjunto con creatividad dinamica (error 1885998 si no). Elegir UNA via coherente (conjunto dinamico, o 1 descripcion por anuncio) antes de armar. La eleccion es de Franco (regla 10).
4. Error 3858504 "standard enhancements": el conector no lo corrige (ads_update_entity no toca degrees_of_freedom_spec); se arregla en Ads Manager (Vista previa avanzada > Contenido Advantage+ > Mejoras esenciales, guardar con estado distinto). Prever esto en el primer anuncio, no al final.
5. ads_activate_entity lleva siempre entity_id y entity_type; ante un error, leer el mensaje real antes de reintentar.

Ejemplo: lanzamiento 2026-11-10, 5 anuncios armados antes del primer intento de publicar; 2 errores apilados, ~1 h perdida.

## Linea de INDEX (UPDATE de la linea 68, anexar)
... Probar el PRIMER anuncio del borrador y leer validation_status/active_errors antes de armar el resto; "verificado" = esa lectura fresca en cada anuncio. [[2026-11-10-meta-ads-prueba-de-validez-temprana-active-errors]]

## Linea de checklist (<=220 caracteres)
2026-11-10 | meta-armador, meta-auditor | Arma el anuncio 1, lee validation_status y active_errors y recien con 0 errores arma el resto; "verificado" = esa lectura fresca en cada anuncio. [[2026-11-10-meta-ads-prueba-de-validez-temprana-active-errors]]

## Parches exactos (no aplicados)
- meta-armador.md, punto 6: reemplazar "3 descripciones en 3 entradas separadas de asset_feed_spec.descriptions" por "descripciones multiples solo si el conjunto es de creatividad dinamica; si no, 1 descripcion por anuncio. Decision de Franco, probada en el anuncio 1". Agregar antes del armado en bloque: "Crear el anuncio 1, leer validation_status y active_errors; seguir solo con 0 errores".
- meta-auditor.md, compuerta de cierre: "Leer validation_status y active_errors de CADA anuncio (lectura fresca). Cualquier HAS_ERRORS o active_errors no vacio = BLOQUEAR, aunque el payload este correcto".
- reglas-armado-campanas-meta.md, "Checklist fijo por anuncio": misma correccion de la regla de descripciones; marcarla "no probada contra publicacion real hasta resolver la via"; agregar el dato del error 3858504 (arreglo en Ads Manager, no por conector).

## Fila para registro-pruebas-meta-ads
Aplica a prueba de armado/publicacion: Donde se cayo: publicacion de los borradores (errores 1885998 y 3858504). Por que: regla de 3 descripciones incompatible con conjunto no dinamico + standard_enhancements del creative inline; ambos descubiertos al publicar, no al armar. Regla que cambia: probar anuncio 1 y leer active_errors antes de armar el resto; descripciones segun tipo de conjunto.

## Contradice a la regla 10?
No: el cambio de la regla de copy/estructura queda como propuesta; Franco decide dinamico vs 1 descripcion.
