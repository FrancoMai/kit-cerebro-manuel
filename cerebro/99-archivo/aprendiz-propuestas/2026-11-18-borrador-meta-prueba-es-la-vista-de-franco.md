ACCION: UPDATE de 04-lecciones/2026-11-17-meta-anuncios-simples-nunca-flexibles.md (ya existe en INDEX linea 87; no hay linea nueva de INDEX, se ajusta la existente)

## Senal de deteccion
Franco abre su Administrador de Anuncios y ve formato flexible, sin link a la web y sin textos, aunque verificar-borrador-meta.py (Chrome de trabajo) y meta-auditor (API) dieron APROBADO. Fegato IT, camp <ID>, anuncios <ID> / <ID> / <ID>, cuenta francia, 2026-11-18.

## Causa raiz (EN INVESTIGACION, no cerrada)
Mi prueba de aprobacion no coincide con lo que ve Franco. Hipotesis sin confirmar: (a) el flag is_creative_flex_feature_aware=true del borrador hace que SU vista abra como flexible; (b) el Chrome de trabajo ve otra sesion/borrador que el de Franco. Causa estructural segura: la prueba final se hizo en MI navegador y por API, nunca en lo que ve el dueno.

## Parche a la leccion (agregar al final, max 1.500 caracteres)
## Recurrencia 2026-11-18 (5a vez): APROBADO por mi y no coincide con Franco
- Dos aprobaciones (verificar-borrador-meta.py + meta-auditor API) no prueban lo que ve Franco. Causa de fondo: EN INVESTIGACION (hipotesis: flag is_creative_flex_feature_aware=true; o Chrome de trabajo con sesion/borrador distinto).
- Regla: la prueba final de un borrador es lo que ve Franco (captura de SU vista o su confirmacion), no solo mi navegador ni la API. Sin eso, decir "verificado en mi navegador/API", nunca "APROBADO".
- Si Franco dice que ve algo distinto, creerle (regla 35), no re-declarar aprobado: comparar cuenta, sesion y id de borrador del Chrome de trabajo contra los suyos.
- Ante la 5a recurrencia: leer is_creative_flex_feature_aware en el creative y comparar contra la UI; si el flag es true, es la causa y se corrige por patron fijo.

## Linea de INDEX (reemplaza la 87, sin cambiar la senal)
- **Creas o apruebas anuncio Meta** -> patron fijo, Advantage+ OFF en 3 updates, verificar-borrador-meta.py OK Y la vista de Franco coincide (no basta mi navegador ni la API). [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Linea de checklist (<=220 caracteres)
2026-11-18, meta-armador/meta-auditor: antes de decir APROBADO en un borrador, confirmar que coincide con la vista del dueno; si el dueno ve otra cosa, creerle y buscar la diferencia. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Actualizacion 2026-11-18 (correccion de Franco, hechos medidos)
- Franco solo mira su Google Chrome normal, cuenta francia, ve el unico borrador: tras recargar sigue viendo anuncios flexibles, sin link y sin copys.
- Medido hoy: la API (object_state=draft) muestra los 3 anuncios con link, texto, SEE_DETAILS, destination_spec shop OPT_OUT, is_creative_flex_feature_aware=true. El Chrome de trabajo muestra todo bien pero con 'Revisar y publicar (5)': los borradores son por usuario/sesion, asi que puede ser OTRO usuario que Franco. La extension Claude in Chrome NO esta conectada: no se puede ver la pantalla de Franco.
- Hipotesis nueva (c): Chrome de trabajo y Franco NO comparten capa de borrador; lo que aprueba mi navegador no es lo que Franco ve. Sospechar esto antes de re-declarar aprobado. Causa raiz: EN INVESTIGACION.
- Regla agregada: la prueba final se hace en la sesion real de Franco (extension Claude in Chrome conectada a su Chrome normal, cuenta francia). Sin extension conectada, el estado maximo es "verificado en API/Chrome de trabajo, SIN confirmar en la vista de Franco"; nunca APROBADO. Conteo distinto de borradores (5 vs 1) entre ambos = senal de sesiones distintas.
- Linea de checklist (<=220) que reemplaza a la de arriba: 2026-11-18, meta-armador/meta-auditor: la prueba final de un borrador Meta es la sesion real del dueno (Claude in Chrome conectado); sin eso, no decir APROBADO; si ve otra cosa, creerle. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Parche a agentes (a confirmar tras investigar)
meta-auditor, compuerta 0a: agregar "reportar verificado en Chrome de trabajo/API, no APROBADO final, hasta que coincida con la vista de Franco". meta-armador, cierre: misma frase. Exacta linea a fijar por el orquestador al leer los .md.

## Recurrencia
Si: 5a vez de la misma familia (borrador Meta mal vs. lo aprobado). Pasa del umbral de 3 strikes: ya hay checklist y hook; lo nuevo es cambiar la vara de aprobacion, no un agente nuevo.
