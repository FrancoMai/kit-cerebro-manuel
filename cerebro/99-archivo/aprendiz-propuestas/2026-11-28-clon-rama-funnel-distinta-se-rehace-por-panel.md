---
type: propuesta-aprendiz
created: 2026-11-28
accion: UPDATE (INDEX linea 97 + checklist clon-tienda y clon-auditor); leccion nueva
recurrencia: 1ra vez de esta causa (ramas mal cargadas ya en leccion 2026-11-08: misma familia, no 3 strikes)
---

## Senal de deteccion
Clon: ver_postcompra muestra una rama (aceptado/rechazado) apuntando a otra oferta que el original y el agente la marca AVISO "no se puede por conector".

## Causa raiz
El agente trato un limite del conector como bloqueo en vez de rodearlo por el panel (regla 48), y aceptó un clon distinto al original (regla 70).

## Leccion propuesta: 04-lecciones/2026-11-28-clon-rama-funnel-distinta-se-rehace-por-panel.md
---
type: leccion
created: 2026-11-28
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Rama del funnel post-compra distinta al original: se rehace por el panel

## Punto clave
En un clon, toda rama del funnel post-compra debe ser igual a la del original. Si no lo es, no es AVISO: se rehace por el panel borrando solo la hoja que no tiene HTML ni A/B.

Caso (ejemplo): clon de una oferta, la rama rechaza del primer upsell colgaba de otra oferta; el conector no la movia sin borrar.

## Accion
1. ver_postcompra del original y del clon; anotar cada rama.
2. Si la oferta colgada mal es plantilla (sin HTML propio ni test A/B): Chrome de trabajo (regla 69), /offer/<id>, Eliminar.
3. conectar_oferta_postcompra para la rama libre.
4. En el editor, 'Crear downsell' en el nodo correcto, elegir el producto, Guardar; reconectar la otra rama.
5. modificar_oferta_postcompra para el precio (precio_final se calcula sobre el tachado).
6. ver_postcompra: ramas = original. Recien ahi APROBAR.
Nunca borrar una hoja con HTML o A/B: esa se reconecta, no se borra.

## Linea de INDEX (UPDATE, agregar al final de la linea 97)
‖ [Clon con una rama distinta al original] no es AVISO: borrar en el panel solo la hoja sin HTML/A-B, recrear con 'Crear downsell' en el nodo correcto y verificar con ver_postcompra. [[2026-11-28-clon-rama-funnel-distinta-se-rehace-por-panel]]

## Linea de checklist (clon-tienda; misma en clon-auditor como BLOQUEAR) (len 205)
- 2026-11-28 clon-tienda: rama del funnel post-compra distinta al original = rehacela por el panel (borrar solo hoja sin HTML/A-B, Crear downsell, ver_postcompra igual) [[2026-11-28-clon-rama-funnel-distinta-se-rehace-por-panel]]

## Parches
- clon-tienda, seccion del funnel post-compra: agregar la linea de checklist de arriba.
- clon-auditor, chequeo de postcompra: "rama distinta al original = BLOQUEAR (devolver a clon-tienda), nunca AVISO".
