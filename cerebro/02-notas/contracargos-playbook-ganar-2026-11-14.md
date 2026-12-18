---
type: nota
created: 2026-11-14
tags: [finanzas, productos-digitales]
source: "yo, sesion 2026-11-14 (orden de Franco: ganar la mayor cantidad posible) + marcador leido en Shopify"
status: activa
moc: "[[moc-productos-digitales]]"
---

# Contracargos: playbook para ganar (lo que el auditor previo exige)

## Punto clave
Meta: ganar el maximo de contracargos. Marcador base 2026-11-14: 71 ganados, 45 perdidos (61%), 7 abiertos. Este playbook es la lista que el agente contracargo-auditor aplica ANTES de enviar y que contracargo-analista corrige cada semana con datos. Procedimiento: [[procedimiento-contracargos-diario]]. Hallazgos: [[manual-contracargos-marcador-y-hallazgos-2026-11-14]].

## Compuertas previas al envio (todas deben dar SI)
1. Motivo identificado (no recibido / no reconocida / fraude / duplicado / otro) y plazo anotado; se envia con margen (idealmente 48 h antes).
2. Prueba de ACCESO: registro de descargas (Digital Downloads / Impultienda) leido por artefacto. Con 0 descargas NO se afirma entrega: primero reenviar el acceso al cliente en el chat de la disputa (con el enlace, sin cambiar el correo del pedido) y esperar; si no hay via, mandar solo pedido y pago y anotar el riesgo.
3. Mail de entrega: fecha, hora y correo exacto (el de Shopify, coincide con el pedido).
4. Identidad: IP y pais del comprador vs pais de pago; nombre en el descriptor del cobro igual al de la tienda.
5. Politica de reembolso y garantia de 7 dias (URL de la tienda) y descripcion del producto como digital ("ebook / guia digital", nunca solo "libro").
6. Conversacion con el cliente: si escribio, adjuntar; si pidio reembolso, adjuntar que se le ofrecio ayuda y acceso.
7. Texto: hechos y fechas, sin tono defensivo, sin culpar, sin reembolso ni promesa de reembolso (regla 34), idioma que pide la plataforma, textarea principal completo.
8. Envio verificado: pagina en "Respuesta enviada" / "En espera para enviarse al banco" (flujo del procedimiento).

## Registro y medicion
Cada caso respondido deja una fila en [[contracargos-registro-casos]] (compuertas, veredicto del auditor, resultado). Sin fila no hay medicion y el playbook no mejora. HECHO medido 2026-12-06 (2 casos, HR y HU): en Impul Pay el estado 'A tu favor' que aparece al rechazar NO es final; el resultado G se anota recien cuando el estado se sostiene 7+ dias. En Impul Pay la compuerta 2 (descargas) quedo '?' en los 5 casos: el informe de actividad PDF se adjunta pero nadie lee sus descargas antes de escribir; leerlo y anotar el numero en la fila. Estado 2026-11-14: auditor probado en seco sobre un caso real; todavia 0 casos medidos con el.

HECHO medido 2026-12-13 (Impul Pay, 9 casos): 4 G / 2 P / 3 'A tu favor' provisorios; la compuerta 2 (descargas) quedo '?' en 8 de 9; antelacion (11-158 h) y reenvio de acceso NO separan ganados de perdidos; ninguna compuerta con 3+ casos. Un caso (#5067975) no se detecto como pendiente en 2 corridas: cruzar a diario la lista de abiertos de la plataforma con el registro. Auditor siempre ANTES de enviar y captura con ?country=XX del mercado del comprador (c5).

## Prevencion que baja la tasa (se vigila)
Sin preseleccion de ofertas; mail de entrega inmediato; boton de descarga visible en Estado del pedido y Agradecimiento; "ebook" en el nombre; responder al cliente que escribe el mismo dia con el enlace.

## Hipotesis a validar con el analista semanal (no son reglas hasta medirse)
- 0 descargas + reenvio de acceso antes del plazo sube la tasa de ganados.
- Investigacion previa de PayPal contestada por chat se gana mas que el contracargo formal.
- "Libro" sin "ebook" genera "esperaba papel".
- Impul Pay/Whop medido aparte (2026-12-06, leido en vivo): 1 G (#4053366 no recibido) / 2 P (#4871383 desconoce pago con admision de doble compra; #4828433 no sabia que era digital) / 2 abiertos. Los 2 perdidos fueron motivos de 'no reconocido / no descripto', no 'no recibido': hipotesis (2 casos) que en Impul Pay esos motivos necesitan prueba de descripcion digital visible en checkout y no solo informe de actividad.
- 'Libro' sin 'ebook' genera 'esperaba papel' / 'no era lo descripto': 2 casos (#780833 EG, #4828433 HU); falta 1 para regla.

- (2026-12-13, 0 casos cerrados) Descarga probada antes del reclamo + 'A tu favor' sostenido: SK #5017157 y #4901676 (1 descarga) deciden; si cierran G pasa a evidencia. Los 3 SK sin captura de mercado: si pierden, captura pasa a compuerta dura.

## Resultado esperado
Cada semana el analista actualiza esta nota con lo medido: que compuerta separa ganados de perdidos.
