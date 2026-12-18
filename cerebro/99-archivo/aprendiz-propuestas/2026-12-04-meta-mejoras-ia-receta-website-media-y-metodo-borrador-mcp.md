# Propuesta aprendiz 2026-12-04 (FUSIONADA): mejoras IA de Meta, receta medida y metodo para hallar el campo

Accion: UPDATE. Fusiona y reemplaza a `2026-12-04-meta-verde-api-no-prueba-mejoras-ia-en-la-ui.md` y `2026-12-04-meta-campo-que-la-app-no-lee-no-se-declara-apagado.md` (misma carpeta; se escribe UNA sola leccion). Recurrencia: 5ta vez de la causa "mejoras IA dadas por apagadas sin campo validado" = checklist mecanico en meta-armador/auditor/vigia + blindaje_meta.py/payload-meta.py; no agente nuevo.

## Senal de deteccion
API/payload-meta da VERDE pero el Administrador muestra ACTIVADA "Lo mas destacado del sitio web", Secuencia o Coleccion; o un campo enviado no vuelve al releer (Meta lo descarto en silencio) o da error #3.

## Causa raiz
Se mando el campo sin la forma exacta que Meta guarda (website_media_spec sin action_metadata MANUAL se descarta) y se tomo el envio como prueba, sin comparar con un anuncio apagado a mano.

## Leccion (04-lecciones/2026-12-04-meta-mejoras-ia-receta-medida-y-metodo-borrador.md)
---
type: leccion
created: 2026-12-04
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Mejoras IA de Meta: receta medida y como encontrar el campo real
## Punto clave
Regla unica en TODA cuenta (cada una muestra las opciones en lugar distinto): solo enhance_cta + inline_comment prendidas; Secuencia, Coleccion y Destacado del sitio SIEMPRE apagadas. Destacado se apaga con creative_sourcing_spec.website_media_spec = {enroll_status: OPT_OUT, action_metadata: {type: MANUAL}}; sin action_metadata Meta lo descarta.
## Accion
- Todo creativo sale con esa forma (blindaje_meta.py ya la manda) + format_transformation_spec y destination_screenshot_spec OPT_OUT.
- Campo nuevo o dudoso: Franco/Claude in Chrome apaga 1 anuncio a mano; leer ese creativo por el borrador del conector MCP (muestra mas que la API) y copiar la forma exacta.
- Campo que no se puede leer = SIN VERIFICAR, nunca "apagado" (regla 9).
Ejemplo: CP CEREBRO 2, 2026-12-04.

## Linea de INDEX (meta-ads)
- Administrador muestra Destacado/Secuencia/Coleccion pese a VERDE -> website_media_spec OPT_OUT + action_metadata MANUAL; campo dudoso = apagar 1 a mano y leerlo por borrador MCP [[2026-12-04-meta-mejoras-ia-receta-medida-y-metodo-borrador]]

## Linea de checklist (meta-armador, meta-auditor, meta-vigia)
- 2026-12-04 | meta-armador/auditor/vigia | Toda cuenta: solo enhance_cta+inline_comment; website_media_spec OPT_OUT con action_metadata MANUAL; campo dudoso: comparar con 1 anuncio apagado a mano via borrador MCP

## Moldes a cambiar
(armado con `propagar-regla.py buscar "destacado del sitio"`)
- .claude/agents/meta-armador.md L101, .claude/agents/meta-auditor.md L95, .claude/agents/meta-vigia.md L42, 02-notas/payload-dorado-anuncio-meta.md L110: agregar al final de la linea "SECUENCIA Y LO MAS DESTACADO DEL SITIO": `Destacado del sitio (Origenes de anuncios) = creative_sourcing_spec.website_media_spec {"enroll_status":"OPT_OUT","action_metadata":{"type":"MANUAL"}} (sin action_metadata Meta lo descarta; medido 2026-12-04). Regla igual en toda cuenta aunque la UI lo ubique distinto. Campo dudoso: apagar 1 anuncio a mano y leer el creativo por el borrador MCP.`
- 02-notas/ficha-lanzamiento-vigente.md L34: sumar `Destacado = website_media_spec OPT_OUT + action_metadata MANUAL (blindaje_meta.py).`
- herramientas/hook-armado-meta.py L131 y herramientas/payload-meta.py L99: exigir website_media_spec con action_metadata MANUAL (hoy solo piden destination_screenshot_spec).
- memory/feedback-mejoras-ia-receta-ui-y-tienda.md: ya tiene la SOLUCION (L23); NOOP.
- Patron viejo para `propagar-regla.py viejo`: "destination_screenshot_spec OPT_OUT" como UNICO apagado de Destacado del sitio, y "la API no acepta OPT_OUT" (propuesta onsite_destinations, superada).
