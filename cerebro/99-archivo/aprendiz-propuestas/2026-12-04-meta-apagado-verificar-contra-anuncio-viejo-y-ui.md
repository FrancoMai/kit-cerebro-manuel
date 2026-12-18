# Propuesta: apagado de mejoras Meta se verifica contra anuncio viejo y en la UI 10+ min despues (UPDATE)
Senal: un toggle de Meta (ej. "Lo mas destacado del sitio web") vuelve a "Activada" en anuncios nuevos aunque la API acepto el OPT_OUT.
Causa raiz: se dio por apagado leyendo la respuesta de la API, sin comparar contra un anuncio viejo que estaba bien ni mirar la UI tras el reproceso de Meta.
Leccion (04-lecciones/2026-12-04-meta-apagado-verificar-contra-anuncio-viejo-y-ui.md; type leccion, tags meta-ads):
## Punto clave
Meta acepta el OPT_OUT y minutos despues lo borra. Apagado = (1) payload igualado campo por campo al de un anuncio VIEJO que estaba bien, de LA MISMA cuenta, leido en su borrador MCP (no por Graph, que no devuelve website_media_spec ni destination_spec); (2) UI 10+ min despues muestra Desactivada. Si la API propia da error (#3), probar la via del anuncio viejo (MCP), no reintentar igual.
Caso: CP CEREBRO 2, 2026-12-04; el apagado manual sumaba destination_spec.native_commerce_experience.product_browsing OPT_OUT.
INDEX: Toggle Meta vuelve a Activada tras OPT_OUT -> igualar al anuncio viejo sano de la cuenta (borrador MCP) y ver UI a 10+ min [[2026-12-04-meta-apagado-verificar-contra-anuncio-viejo-y-ui]]
Checklist: 2026-12-04 meta-armador/meta-vigia: antes de decir apagado, iguala el payload al de un anuncio viejo sano de la misma cuenta y mira la UI 10+ min despues; error #3 = via MCP.
## Moldes a cambiar (propagar-regla.py buscar "destacado del sitio")
Checklist: 2026-12-04 meta-armador: antes de decir apagado, iguala el payload al de un anuncio viejo sano de la misma cuenta y mira la UI 10+ min despues.
- meta-auditor.md l.95: misma frase como chequeo BLOQUEA.
- herramientas/blindaje_meta.py l.11: sumar product_browsing OPT_OUT; si la app da #3, delegar a via MCP. Patron viejo: "sin MANUAL Meta lo descarta" (incompleto, no basta).
Accion: UPDATE (regla existe en moldes; falta criterio de verificacion). Recurrencia: 3er strike de mejoras IA Meta (12-02, 12-03, 12-04) = checklist en meta-armador, no agente nuevo.
