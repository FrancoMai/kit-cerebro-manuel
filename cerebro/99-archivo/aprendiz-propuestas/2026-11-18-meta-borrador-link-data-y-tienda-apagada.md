# Propuesta 2026-11-18: borrador Meta sin link, sin copys y con Tienda ON

Accion: UPDATE de la linea 77 del INDEX (area meta-ads) + leccion nueva corta. Recurrencia: 2da vez en el area "borrador Meta mal armado" (checklist 2026-11-10 e IG 2026-11-17); aun no es 3 strikes de la misma causa. La causa es nueva (campo que lee el editor), asi que va como checklist dentro de meta-armador, no agente nuevo.

## Senal de deteccion
Abris el borrador en el editor de Meta y ves: anuncio sin URL, sin texto, y "Tienda" prendida (destino WEBSITE_AND_SHOP), aunque ads_get_ad_entities muestra el creativo cargado.

## Causa raiz
El conector llenaba solo video_data; el editor lee link_data, y elegir "Usar pagina de Facebook" como perfil IG vuelve a prender Tienda.

## Leccion propuesta (archivo 04-lecciones/2026-11-18-meta-borrador-video-data-vs-editor-y-tienda.md)

```
---
type: leccion
created: 2026-11-18
tags: [meta-ads]
status: activa
moc: moc-meta-ads
validada: 2026-11-18
---
# Borrador Meta: cargar por API no es lo que muestra el editor (link, copys, Tienda)

## Punto clave
Cargar el anuncio por el conector no alcanza: el editor lee otros campos y el paso de IG prende Tienda. Se verifica el resultado final por API, en el orden correcto.

## Que paso
Fegato IT, borrador armado: Franco vio sin link a la web, sin copys y con la configuracion IA "Tienda" prendida (2026-11-18).

## Orden correcto
1. ads_update_entity con video_data completo: message, title, link_description, CTA SEE_DETAILS con link, url_tags, pixel y las 2 mejoras IA.
2. En el editor, perfil IG = pagina de Facebook (esto prende Tienda sin avisar).
3. Editar > Destinos personalizados: apagar Tienda.
4. Verificar por API: destination_spec shop = OPT_OUT y exactamente 3 anuncios.

## Aviso "no se entregara en 1 ubicacion"
Mirar que ubicacion nombra. Si dice Columna derecha de Facebook (pide imagen), no es Instagram apagado: no tocar ubicaciones. Solo es falla si nombra Instagram.

## Accion
meta-armador sigue los 4 pasos y no dice "listo" sin el paso 4. verificar-borrador-meta.py distingue la ubicacion nombrada.
```

## Linea de INDEX (UPDATE de la linea 77, agregar al final)
`Despues de cargar por API: orden video_data -> IG = pagina FB en editor -> apagar Tienda (Destinos personalizados) -> verificar destination_spec shop OPT_OUT y 3 anuncios; el aviso de ubicacion solo es error si nombra Instagram (Columna derecha no). [[2026-11-18-meta-borrador-video-data-vs-editor-y-tienda]]`

## Linea de checklist (<=220 caracteres, sin oferta)
2026-11-18 | meta-armador | Tras cargar el borrador: IG = pagina FB, apagar Tienda, verificar por API shop OPT_OUT, link, copys y 3 anuncios; "1 ubicacion" solo falla si nombra Instagram. [[2026-11-18-meta-borrador-video-data-vs-editor-y-tienda]]

## Parches exactos
- meta-armador (.claude/agents/meta-armador.md), seccion de armado del borrador, tras el paso de ads_update_entity/ads_create_ad: agregar los 4 pasos de arriba como checklist y exigir copys + link + url_tags en video_data.
- meta-armador, seccion de cierre: "no declarar borrador listo sin verificar por API destination_spec shop = OPT_OUT y conteo 3".
- Herramienta ~/herramientas/verificar-borrador-meta.py: al evaluar el aviso "no se entregara en N ubicacion", leer la ubicacion nombrada; fallar solo si es Instagram; si es Columna derecha de Facebook, reportar como advertencia menor. Agregar chequeo de shop OPT_OUT. (Corrige tambien el texto de la leccion 2026-11-17 si la generaliza a cualquier aviso.)

## Fila para registro de pruebas
No aplica (no es prueba de rendimiento).

## Recurrencia
No es 3 strikes de la misma causa. Si se repite un borrador que el editor muestra distinto a la API, escalar a causa raiz y checklist fijo con el script como puerta.

APRENDIZAJE: Un borrador de anuncios no esta listo por lo que devuelve la API al cargarlo: el editor lee otros campos y elegir IG = pagina de Facebook prende Tienda; apagarla en Destinos personalizados y verificar destination_spec shop = OPT_OUT, link, copys y el conteo de anuncios.
