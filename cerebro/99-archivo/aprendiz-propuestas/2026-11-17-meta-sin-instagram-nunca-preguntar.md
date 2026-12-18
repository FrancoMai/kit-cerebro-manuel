ANULADA 2026-11-17 (NO APLICAR): leia "sin Instagram" como ubicacion apagada. Vale [[2026-11-17-meta-instagram-siempre-prendido-con-pagina-facebook]]: Instagram SIEMPRE prendido con la pagina de FB; solo se descarta la CUENTA de IG.

# Propuesta aprendiz 2026-11-17: Meta sin Instagram, nunca preguntar

Accion: UPDATE (INDEX linea 77 y linea 15) + ADD leccion. RECURRENCIA: 2da-3ra vez (ya estaba en INDEX 77 "Duda de Instagram: no preguntar" y en memoria feedback-meta-sin-instagram-solo-pagina.md). Por 3 strikes: checklist dentro de meta-armador y meta-auditor, no agente nuevo.

## Senal de deteccion
Al armar/auditar en Meta aparece "IG no asignado a la cuenta", aviso de Instagram en el editor, o falta instagram_user_id.

## Causa raiz
La regla "solo pagina de FB" vivia en memoria e INDEX pero no en el checklist propio de meta-armador/meta-auditor, y una memoria vieja ("pagina e Instagram fijos") la contradecia.

## Leccion (04-lecciones/2026-11-17-meta-anuncios-solo-pagina-facebook-ig-nunca-falla.md)
---
type: leccion
created: 2026-11-17
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-17"
---
# Anuncios de Meta: solo pagina de Facebook; la falta de Instagram nunca es falla ni pregunta

## Punto clave
Todo anuncio va solo con la pagina de Facebook: conjunto con publisher_platforms=["facebook"], creativo sin instagram_user_id. Que el IG no este asignado o que el editor avise de Instagram NO es falla, NO se pregunta a Franco y NO se anota como pendiente.

Caso (ejemplo): al rearmar una oferta, se pregunto a Franco si asignar el IG y se dejo "falta OK de Franco para el IG" en estado/HOT/diario. Franco ya lo habia dicho.

Accion: antes de preguntar algo de identidad en Meta, correr consultar-cerebro "meta instagram". Si dos memorias chocan, manda la mas nueva (2026-11-17 "sin Instagram"); corregir la vieja.

## Linea de INDEX (reemplaza el final de la linea 77; agregar en linea 15 "solo publisher_platforms facebook")
- **Ves "IG no asignado", aviso de Instagram o falta instagram_user_id en Meta** -> solo pagina de FB (publisher_platforms facebook, sin instagram_user_id); nunca es falla, pendiente ni pregunta a Franco. [[2026-11-17-meta-anuncios-solo-pagina-facebook-ig-nunca-falla]]

## Checklist (meta-armador y meta-auditor)
2026-11-17 | meta-armador, meta-auditor | Arma y audita anuncios solo con la pagina de FB: publisher_platforms facebook, sin instagram_user_id; IG ausente nunca es falla ni pregunta. [[2026-11-17-meta-anuncios-solo-pagina-facebook-ig-nunca-falla]]

## Parches (no aplicados)
- .claude/agents/meta-armador.md, seccion de identidad/checklist: agregar la linea de checklist; borrar cualquier paso que pida o verifique IG.
- .claude/agents/meta-auditor.md, compuertas: "Instagram ausente = OK; Instagram presente o publisher_platforms con instagram = CORREGIR".
- Memoria feedback-pagina-meta-siempre-good-living-today.md: cambiar "pagina e Instagram fijos" por "pagina fija, sin Instagram (ver feedback-meta-sin-instagram-solo-pagina)".
