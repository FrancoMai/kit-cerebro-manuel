---
type: nota
created: 2026-10-23
tags: [finanzas, cerebro-ia]
source: "Franco, sesion 2026-10-23"
status: activa
moc: "[[moc-productos-digitales]]"
---

# Procedimiento diario de contracargos (Shopify, Impultienda y Whop)

## Punto clave
Cada contracargo cuesta ~35 USD (15 de cargo + la venta). Tasas hoy: Emprende Global 2.31%,
Entreprendre avec sagesse 3.05% (10% de pagos retenido), Salud Viva 1.52%. Una tarea programada
corre todos los dias, mira las tres tiendas de Shopify y las de Impultienda y responde TODO a tiempo,
sin preguntarle nada a Franco (regla 25). Ganar siempre no se puede garantizar; lo que si se
garantiza es no perder ninguno por no responder y bajar la tasa con prevencion.

## Donde mirar
- Shopify (Chrome de trabajo, puerto 9333, sesion ya iniciada): Emprende | Global (planner-global),
  Entreprendre avec sagesse (entreprendreavecsagesse-store), Salud Viva | Global (saludvivaglobal).
  Lista: Pedidos con filtro `chargeback_status:"needs_response"` (URL
  /orders?query=chargeback_status%3A%22needs_response%22+status%3A%22any%22). Tambien los de estado
  "Investigacion abierta".
- Impultienda (impultienda.ar, sesion en el mismo Chrome): mirar el panel de pagos/disputas de cada
  tienda y los avisos de contracargo del procesador.

## Reglas de respuesta
1. Contracargo formal con fecha limite: presentar evidencia SIEMPRE, antes de la fecha.
2. Investigacion previa (pre-disputa, programas de la red): tambien se responde con toda la evidencia.
   NUNCA se reembolsa (orden de Franco, 2026-10-23); se pelea hasta que Shopify o Impultienda decida.
3. Evidencia a armar (digital, sin envio): pedido con fecha y monto; mail y nombre del cliente; IP y
   pais (coinciden con el pago); producto digital entregado: acceso/enlace de descarga enviado y
   fecha; politica de reembolso y garantia de 7 dias (URL de la tienda); si el cliente escribio, esa
   conversacion; si pidio reembolso y se le ofrecio, adjuntarlo; descriptor del cobro.
4. Disputa por "producto no recibido": probar la entrega con el registro de descargas de Digital
   Downloads/Digital Products y el mail de entrega. Por "no reconocida": nombre de la tienda en el
   descriptor, mail de confirmacion y IP del comprador.
5. Despues de responder, anotar en el diario: tienda, pedido, motivo, accion, fecha limite.

## Prevencion (lo que realmente baja la tasa)
- Selleasy: nunca "Preseleccionar productos ofrecidos" (apagado en Emprende Global el 2026-10-23).
- Mail de entrega inmediato con enlace y soporte visible; garantia de 7 dias clara en la pagina.
- NO reembolsar (orden de Franco, 2026-10-23): al cliente que escribe se le responde el mismo dia con el enlace y la ayuda para acceder.
- Revisar descriptor del cobro y que el nombre de la tienda coincida con lo que se ve en el anuncio.

## Auditores (Franco, 2026-11-14: ganar la mayor cantidad posible)
- ANTES de enviar: agente contracargo-auditor aplica las 8 compuertas de [[contracargos-playbook-ganar-2026-11-14]]; solo se envia con APROBAR.
- Cada domingo 10:30: tarea Cerebro-Contracargos-Semanal (agente contracargo-analista) hace la ingenieria inversa de ganados y perdidos, informa en _staging/contracargo-analista/ y corrige el playbook con datos.

## Tarea programada
Windows Task Scheduler, diaria, ejecuta ~/herramientas/contracargos-diario.ps1 (claude -p con el
prompt de ~/herramientas/contracargos-diario.prompt.md). Registra el resultado en el diario del
dia y guarda con /orden.

## Orden de Franco (2026-10-23): GANAR CADA CONTRACARGO
Cada contracargo se pelea a toda costa a favor de la tienda: presentar evidencia completa antes del
vencimiento (mail de entrega y registro Delivery de la app, acceso/descarga, IP y fecha de la compra,
mensajes con el cliente, politica de reembolso y terminos, descripcion del producto digital). NUNCA
se reembolsa. Un caso se da por perdido solo cuando se peleo con todo y Shopify o Impultienda deciden a favor del cliente (se anota por que).
Estado al 2026-10-23: NINGUN contracargo respondido todavia (9 abiertos); la tarea diaria corre por primera vez el 24/10.


## Flujo de envio verificado (2026-11-08)
- Pagina de disputa: campo "Hay algun otro detalle... (Obligatorio)" = textarea principal. Escribir, salir del campo (Tab) y recien ahi "Enviar ahora".
- "Enviar ahora" abre una hoja "Antes de enviar..." con su propio boton "Enviar". Confirmar ahi.
- Verificar por artefacto: la pagina pasa a "Respuesta enviada" y "En espera para enviarse al banco". Recien ahi se da por enviado.
- Prueba de servicio: se adjunta una captura de Digital Downloads (cantidad de descargas real). Si el pedido tiene 0 descargas, NO afirmar entrega: mandar solo pedido y pago.
- Scripts de la corrida: _staging/contracargos-2026-11-08/ (responder.js, enviar-disputa.js). No citar desde notas.

## Autorizacion permanente (Franco, 2026-11-14)
Franco autorizo a Claude a hacer TODO solo para resolver contracargos y responder los mails de clientes, sin preguntarle nada: tareas Cerebro-Contracargos-Diario, Cerebro-Atencion-Diaria y Cerebro-Contracargos-Semanal siempre activas. Unico limite: nunca reembolsar (regla 34) ni mover plata. Franco recibe UN resumen por dia (archivo _staging/resumen-diario/<fecha>.md, que Claude le lee en el primer mensaje del dia).

## Whop (Franco, 2026-11-25, regla dura)
Las tiendas de Impultienda cobran con Impul Pay = Whop (84% de la venta), asi que sus contracargos viven en Whop, no en Shopify. La tarea diaria revisa TAMBIEN Whop, cada dia, con el mismo metodo de Shopify:
- Donde: Chrome de trabajo (regla 69, `turnos.py`), sesion de whop.com de <TU_LLC>; panel de pagos/disputas. Cruzar con Impultienda (impultienda_ver_pago, listar_ventas, utm) para sacar pedido, producto, IP, pais, entrega y descargas.
- Metodo identico: responder TODO antes del plazo con la evidencia completa de las reglas 1-5 de arriba; el `contracargo-auditor` aprueba antes de enviar (playbook de 8 compuertas); con 0 descargas, reenviar acceso (impultienda_reenviar_entrega, sin cambiar el mail) y no afirmar entrega; NUNCA reembolsar (regla 34).
- Registro: misma tabla [[contracargos-registro-casos]] con la columna plataforma = Whop; mismo resumen diario y mismo marcador. El analista semanal los cuenta aparte para ver si Whop se gana mas o menos que Shopify.
- Primera corrida: anotar en este paso la ruta exacta del panel de disputas de Whop y como se sube la evidencia (hoy no esta verificado), para que las siguientes no la busquen.
- Si Whop no deja subir evidencia por el panel, usar el chat de soporte de whop.com (Ctrl+I) como se hizo con la verificacion; nunca frenar ni pedirle a Franco.

## Ruta Whop verificada (2026-11-26)
Centro de resolucion: whop.com/dashboard/biz_AegO6uGHi9zQh6/resolution-center/. Para responder, el camino que funciona es Impul Pay (impultienda.ar/dashboard/impulpay) > Disputas y reclamos > Rechazar con evidencia: texto + hasta 3 adjuntos PDF/PNG/JPG de 5 MB. No hay chat en el formulario. Impultienda no muestra descargas ni IP por conector: capturar el log de envios de Ventas realizadas.
- (2026-11-27) En el formulario "Rechazar con evidencia" usar SIEMPRE "Adjuntar informe de actividad (PDF)": Impultienda arma el PDF con compra, IP, entrega y descargas. Con eso + texto de datos visibles, #4053366 quedo "A tu favor" en minutos. Subir JPG por script dio "Failed to fetch": no hace falta.
- (2026-12-06) El "A tu favor" que Impul Pay muestra apenas se rechaza NO es final: #4871383 y #4828433 pasaron a "A favor del comprador" al dia siguiente. Registrar "pendiente" y marcar G/P recien en corridas posteriores.
- (2026-12-10) Evidencia de la venta: impultienda.ar/dashboard/<subdominio>/ventas/realizadas, clic en la orden (cliente, ciudad, seguimiento del email, historial de descargas). El upsell post-compra es una orden hija y ahi no se ve: no nombrar su producto ni afirmar su descarga. La captura del checkout tomada desde Argentina sale en espanol y USD: no sirve como prueba de lo que vio el comprador. Fechas en el texto como "5 Dec 2026" (05/12 se lee como 12 de mayo). Antes de escribir, buscar al comprador en la casilla de soporte. La captura de la tienda se toma como visitante del pais (checkout con ?country=XX) ANTES de enviar y se nombra "the store's product page"; una vez rechazado, el reclamo se cierra en Whop y no admite mas adjuntos. La 2da pasada del auditor va antes de enviar.
- (2026-12-16) Por script: antes de "Reenviar email a esta direccion" pisar window.confirm (el dialogo nativo congela la pestana); no tocar el boton "Informe" de la venta (tambien la congela): el PDF se adjunta desde el formulario del reclamo. Tienda S/O SK = skryta-mudrost, S/O HU = rejtettbolcsesseg.
- (2026-12-17) Whop directo SI se lee desde el Chrome de trabajo: la lista del centro de resolucion muestra contadores ("Requiere respuesta", "En revision", "Cerrada") y el estado final por caso ("Solicitud de reembolso rechazada" = ganado si se sostiene 7 dias; "Cliente reembolsado" = fallo para el comprador). Revisarlo en cada corrida.
