ANULADA 2026-11-17 (NO APLICAR): leia "sin Instagram" como ubicacion apagada. Vale [[2026-11-17-meta-instagram-siempre-prendido-con-pagina-facebook]]: Instagram SIEMPRE prendido con la pagina de FB; solo se descarta la CUENTA de IG.

# Propuesta: no preguntar por Instagram en anuncios Meta

Accion: UPDATE (no ADD). Fecha: 2026-11-17. Origen: correccion de Franco en el chat ("Ya te dije que el Instagram no va. Usamos solo la pagina de Facebook. No").

## Senal de deteccion
Claude va a armar, lanzar o revisar anuncios de Meta y pregunta a Franco por la cuenta de Instagram, la identidad IG o si usar IG.

## Causa raiz
La leccion 2026-11-10 (checklist fijo, item 2) dice que la identidad de Instagram "se anota como dato" y deja la puerta abierta a consultarla; la regla vigente (2026-11-17, memoria feedback-meta-sin-instagram-solo-pagina) ya cerro el tema: solo pagina de Facebook.

## Cambio propuesto (leccion existente)
Archivo: 04-lecciones/2026-11-10-meta-ads-checklist-fijo-de-anuncio-fecha-identidad-destino-copy.md
Linea 27 (item 2 "Identidad de Instagram"): reemplazar el texto por:

"2. Identidad: solo pagina de Facebook Good Living Today (ID <ID>), sin Instagram. Jamas preguntar a Franco por Instagram ni por identidad IG; si el conector lo pide, se resuelve sin IG y se sigue."

Punto clave a agregar al tope de la leccion: "Meta = solo pagina de Facebook. Instagram no va: no se pregunta, no se configura."

## Linea de INDEX
No cambia (04-lecciones/INDEX.md linea 15 ya dice identidad = pagina de Facebook sin instagram_user_id). Se agrega al final de la linea 77 de INDEX: "Si la duda es Instagram: no preguntar, usar solo la pagina."

## Linea de checklist (max 220 caracteres)
2026-11-17 | Anuncios Meta (armador, lanzar-oferta, auditor Meta): solo pagina Facebook Good Living Today; nunca preguntar por Instagram. -> [[2026-11-10-meta-ads-checklist-fijo-de-anuncio-fecha-identidad-destino-copy]]

Caracteres: ~205.

## Parche exacto de procedimiento
Ninguno en agentes ni skills; el cambio es solo de la leccion. Si el armador tiene un paso que pide confirmar IG, ese paso debe leer la linea 27 actualizada (verificar en la proxima auditoria de validar-agentes).

## Recurrencia
Primera vez con esta causa exacta. Sin 3 strikes: no hace falta agente nuevo.
