---
type: nota
created: 2026-11-14
tags: [productos-digitales]
source: "yo, sesion 2026-11-14 (decision de Franco). Medios por pais: doc oficial de Whop leida el 2026-11-14 (artifact de Franco) y base de conocimiento de Impultienda. Medio principal de cada pais: criterio de Claude, de memoria, sin verificar en vivo"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Impul Pay o Stripe por pais", "Pasarela segun el pais de la oferta"]
---

# Impul Pay o Stripe segun el pais de la oferta

## Punto clave
Al lanzar una oferta nueva o replicar una ganadora en otro pais, la pasarela sale de la tabla de abajo. Impul Pay (Whop) SOLO en paises donde ya trae todos los medios locales que usa el comprador, sin pedirle nada a Whop. Todo lo demas, Stripe. Objetivo (Franco): no perder ventas por falta de un medio local. Reemplaza el "Impul Pay OFF en todas" del instructivo de Stripe, solo para los paises de la lista Impul Pay.

## Tabla de decision
| Pais del mercado | Pasarela | Por que |
|---|---|---|
| Paises Bajos | Impul Pay | iDEAL |
| Belgica | Impul Pay | Bancontact |
| Brasil | Impul Pay | Pix, Boleto |
| Mexico | Impul Pay | SPEI, OXXO |
| Colombia | Impul Pay | PSE, Nequi, Bancolombia, Efecty, Bre-B |
| Portugal | Impul Pay | MB WAY, Multibanco |
| Filipinas | Impul Pay (SIEMPRE, Franco 2026-11-24) | GCash, automatico, en PHP, solo pagos unicos (doc oficial Whop, leida 2026-11-24). Stripe de la cuenta NO tiene GCash: checkout PH solo tarjeta (visto con ?country=PH 2026-11-24) |
| India | Impul Pay (Franco 2026-11-24: preferia Impul Pay si iguala a Stripe; SUPERADO por 00b del 2026-12-05: decidir por friccion total y dias de cobro) | Tarjeta + UPI en INR, igual que daba Stripe (checkout ?country=IN verificado 2026-11-24). Netbanking y billeteras (Paytm) no los da ninguna de las dos. Upsells: tarjeta 1 clic, UPI se reaprueba, igual en ambas (FAQ Impultienda). Seguir ventas en la revision |
| Italia, Francia, Reino Unido, Irlanda, Canada, Australia, EE. UU. | Impul Pay | sin medio local dominante: tarjeta y billeteras alcanzan |
| Polonia | Stripe | falta Blik (cerrado en Whop) |
| Espana | Stripe | falta Bizum (Impul Pay no lo ofrece) |
| Austria | Stripe | falta EPS (Whop no lo ofrece) |
| Alemania | Stripe | faltan Klarna Pay Now y Sofort |
| Suecia, Noruega, Dinamarca, Finlandia | Stripe | faltan Swish, Vipps, MobilePay. Dinamarca revisada 2026-11-25: se queda en Stripe. MobilePay en Stripe NO se puede: la cuenta es de EE.UU. y Stripe lo da solo a cuentas de 29 paises europeos (doc oficial Stripe, payment-method-support). En Whop la doc dice que MobilePay DK/FI sale solo, sin aprobacion (sin marca ¹; 2,7%+0,30 USD), pero la base de Impultienda dice que Impul Pay NO lo ofrece en DK/FI: sin prueba real no se cambia. Aprobacion baja con Impul Pay en NO, SE, DK. Impul Pay cobra. Detalle: _staging/oferta-sabiduria-oculta-dk/mobilepay.md |
| Peru | Impul Pay (SIN VERIFICAR en checkout) | Yape automatico en Whop; PagoEfectivo pide aprobacion (doc oficial 2026-11-24) |
| Chile | Impul Pay (SIN VERIFICAR en checkout) | Mercado Pago, Sencillito, Servipag automaticos; Webpay pide aprobacion. Stripe tampoco tiene Webpay (doc oficial 2026-11-24) |
| Japon | STRIPE por ahora (verificado en vivo 2026-11-25) | PayPay existe en Whop (JP, JPY, 1 a 999.999 yenes, 2,7% + 0,30 USD, solo pago unico) PERO NO esta activo: el soporte de Whop dijo que los planes JPY de Impultienda solo habilitan tarjeta (hay que agregar paypay al enabled o include_platform_defaults). Con Impul Pay el checkout JP mostro solo tarjeta + Apple Pay. Reportado a Impultienda 2026-11-25. PayPay no sirve para upsells de 1 clic. Pasar a Impul Pay SOLO cuando el checkout muestre PayPay (el comprador debe estar en Japon por IP: ?country=JP no alcanza; probar con location JP) |
| Argentina | Mercado Pago | Impul Pay no cobra en pesos. Tienda AR = SOLO Argentina (Franco 2026-11-29); otros paises en espanol van en tienda nueva |
| Cualquier otro pais no listado | Stripe | hasta verificar sus medios en el artifact de Whop |
| Hungria, Grecia, Chequia, Croacia, Eslovaquia, Estonia (HOY) | Impul Pay (realidad 2026-12-10) | Excepcion a "no listado = Stripe": hoy cobran con Impul Pay. Por el criterio 00b (Franco 2026-12-05) el destino probable es Stripe si no se pierde un medio local; cual se pasa y cuando lo elige Franco (torre, 2026-12-10). |

## Tabla vigente para OFERTAS NUEVAS por pais (Franco 2026-12-10; manda sobre la tabla de arriba)
- IMPUL PAY: Filipinas, TW-HK, Mexico, Colombia, Peru, Chile, LatAm espanol, Brasil, Hungria, Chequia, Grecia, Italia, Portugal, Croacia, Eslovaquia, NL+BE, India, Turquia, Arabe, Reino Unido+Canada, Irlanda, Australia, EE.UU.
- STRIPE: Polonia, Espana, Austria, Alemania, Suecia, Noruega, Dinamarca, Finlandia, Japon, Corea del Sur (KakaoPay, NaverPay, PAYCO, Samsung Pay solo en Stripe; verificado 2026-12-10).
- EN PRUEBA (Stripe hasta que el seguimiento diga QUEDA Impul Pay; todos juntos desde 2026-12-10, decision con 10+ ventas o dia 4): Rumania, Ucrania, Francia, Israel, Serbia, Bulgaria. Seguimiento: _staging/pasarelas-auditoria-2026-12-10/seguimiento.md (tarea Cerebro-Pasarelas-Seguimiento 03:20, actualiza esta lista). DESCARTADO 2026-12-10: Corea del Sur QUEDA STRIPE (Impul Pay solo tarjeta; Stripe da KakaoPay, NaverPay, PAYCO, Samsung Pay y tarjetas coreanas; checkout real leido por CDP).

## Como aplicarlo
00. METODOS LOCALES SIEMPRE PRENDIDOS (Franco, 2026-11-25, regla dura, toda tienda): si la tienda lleva Stripe, correr impultienda_metodos_locales_stripe (vista previa + confirmar con token) en el mismo paso de conectarla, sin preguntar; si lleva Impul Pay, dejar Markets con la moneda local para que Whop muestre los medios del pais (AlipayHK y WeChat en HK, etc.) y verificarlo en checkout ?country=XX. Nunca dejar una tienda solo con tarjeta por no haberlo mirado. Caso: S/O TW+HK 2026-11-25 corrio la herramienta y Stripe ya traia Apple Pay, Google Pay y Link; Alipay y WeChat Pay NO disponibles para la cuenta; Taiwan sin medio local en ninguna pasarela. Resuelto 2026-11-26: TW+HK pasaron a Impul Pay (ver 0000).
0000. JAPON PAYPAY = PRIORIDAD URGENTE (Franco, 2026-11-25): Japon es un pais excelente y hay que ofrecer SI O SI el medio que mas usan (PayPay). Impultienda no avisa cuando lo habilita, asi que lo vigila sola la tarea Cerebro-PayPay-Japon-Diario (03:15 AR, ~/herramientas/paypay-japon-diario.ps1 y .prompt.md): pregunta a Whop si PayPay esta activo en los planes JPY; si dice que si, prende Impul Pay, mira el checkout con ubicacion Japon y, si sale PayPay con tarjeta, DESCONECTA Stripe y deja Impul Pay (sin pedirle nada a Franco). Informe en _staging/paypay-japon/ y TAMBIEN por Telegram al bot de reportes diarios (enviar-telegram-archivo.py, orden de Franco 2026-11-25: cada manana mostrarselo en el chat y mandarselo ahi). Cualquier chat que vea la linea "JAPON PAYPAY" en HOT.md se la dice a Franco de entrada. Hasta entonces Japon sigue con Stripe.
000. Verificacion de la LLC: no se menciona nunca a Franco (regla dura en CLAUDE.md, "IMPUL PAY Y LA LLC"); solo importa estado_pasarela puede_cobrar/operativa.
0000. TAIWAN + HONG KONG (Franco, 2026-11-26): probado en checkout movil desde HK y TW. HK con Impul Pay suma AlipayHK (icono en el widget de Whop, doc oficial Whop: AlipayHK HK 3,9%+0,30 USD) y mantiene tarjeta y Apple Pay; TW queda igual (tarjeta y Apple Pay; LINE Pay y JKOPay no existen ni en Stripe ni en Whop). Aplicado 2026-11-26: S/O TAIWAN-HK con Impul Pay solamente (Stripe desconectado, reconectable con "Copiar de otra tienda"); verificado en checkout movil HK/TW: un solo procesador, tarjeta, Google Pay/Apple Pay y AlipayHK en HK. Si una prueba nueva muestra que Stripe cobra mejor, vuelve Stripe.
00d. GANA LA QUE TIENE TODOS LOS MEDIOS LOCALES (Franco, 2026-12-10, regla dura, todo pais y toda tienda): siempre se queda la pasarela que muestra TODOS los medios de pago locales que el cliente puede usar desde el celular (billeteras locales incluidas, ej. Corea: KakaoPay, NaverPay, PAYCO, Samsung Pay solo en Stripe). Se verifica en el checkout real con ubicacion del pais. Recien si las dos empatan en medios, se prefiere Impul Pay (00c).
00c. IMPUL PAY VUELVE A SER LA PREFERIDA (Franco, 2026-12-10; SUPERA a 00b): Impul Pay ya paga en el dia. Por PAIS: Impul Pay SIEMPRE que tenga todos los medios locales que usa ese mercado (comparar contra Stripe: medios, rechazos, upsells rechazados); si le falta uno, Stripe. Solo Stripe o Impul Pay (Mercado Pago descartado). Lo que se decida para un pais vale para toda oferta/tienda nueva en ese pais. Auditoria: _staging/pasarelas-auditoria-2026-12-10/.
00b. (SUPERADA por 00c el 2026-12-10) LIQUIDEZ Y FRICCION: IMPUL PAY YA NO ADELANTA LA PLATA (Franco, 2026-12-05, chat cerebro-00; source: yo, sesion 2026-12-05). Dato: desde ~2026-12-03 Whop NO deja pasar el saldo PENDIENTE a la Whop Card (lo dijo el soporte de Whop: cambio para cuentas con menos historial de cobros, sin monto ni plazo fijo para volver, sin excepciones; el cartel de Tarjetas que dice "se puede gastar de inmediato" esta desactualizado). Lo pendiente se libera solo, a dias (fechas en Inicio > saldo pendiente). Stripe paga a ~3 dias. Criterio de Franco: antes se priorizaba Impul Pay PORQUE adelantaba la plata; como ya no, conviene pasar a Stripe las tiendas Impul Pay, SIEMPRE que no se pierda un medio de pago local que Stripe no tenga. Se decide por tienda/pais con FRICCION TOTAL del comprador, no solo rechazos del pago principal: upsells de 1 clic rechazados (Stripe 0, Impul Pay si), % de upsells tomados, ticket promedio, conversion del checkout, medios locales y dias de cobro. Analisis 05/12: _staging/pasarelas-impulpay-a-stripe-2026-12-05.md (Europa casi todo a Stripe; TW-HK, Idioma Espanol y Filipinas quedan en Impul Pay; India, Brasil y Arabe los decide Franco). Que tiendas se pasan y cuando: lo elige Franco (opciones del 05/12 sin respuesta guardada).
0b. CORROBORAR AL 100% ANTES DE PASAR A IMPUL PAY (Franco, 2026-11-24): el cliente tiene que poder pagar IGUAL o mejor que con Stripe (mismos medios en el checkout ?country=XX, tarjetas del pais, upsells). Tienda que ya vende con Stripe no se cambia sin esa prueba. Precios siempre redondos en moneda local.
0. UNA SOLA PASARELA POR TIENDA (Franco, 2026-11-24, regla dura): Impul Pay O Stripe, nunca las dos conectadas. Al cambiar, prender la nueva y desconectar la otra en el mismo paso (panel Pagos > Desconectar > Si, desconectar), y verificar con impultienda_estado_pasarela + checkout ?country=XX. Los metodos de Impul Pay se leen en el iframe de Whop por CDP en Chrome de trabajo; firecrawl no lo renderiza ([[2026-11-30-metodos-pago-impulpay-se-leen-en-el-iframe-de-whop]]).
1. Impul Pay muestra el medio local solo si la tienda esta en Multidivisa o con Markets y el precio va en la moneda del pais. Una tienda en USD sin Markets cobra solo tarjeta. Armar el market antes de prender Impul Pay.
2. Prender Impul Pay por tienda: Configuraciones, Pagos, tarjeta Impul Pay (el conector no puede). La tienda del pais Stripe sigue el instructivo de [[procedimiento-conectar-stripe-y-pixel-impultienda]].
3. Una tienda que vende a varios paises usa la pasarela del pais principal del anuncio; si el principal es de la lista Stripe, Stripe.
4. Ofertas que replican una ganadora en otro pais: mirar la tabla de ese pais antes de crear la tienda.

## Lo que queda en espera (Franco, 2026-11-14)
- Cuotas (Klarna, Afterpay, Zip, Sezzle, Scalapay, SeQura...): piden KYB y solicitud de financing con 30.000 USD procesados en 90 dias. Franco aun no los tiene: NO pedirle KYB ni datos de su empresa hasta que el avise.
- Blik: Whop abrira una solicitud "pronto" (sin fecha). Cuando abra, pedirla; si la aprueban, Polonia pasa a Impul Pay y se rehace esta tabla. Tyler (2026-11-14): NO hay lista de espera; la solicitud sera un flujo para todas las cuentas que aparecera en la pagina de Pagos del panel de Whop. Revisar esa pagina de vez en cuando.
- Webpay, Swish, Vipps, PagoEfectivo, US bank transfer: Tyler (2026-11-14) confirmo que CADA UNO pide aprobacion individual, con la misma solicitud que Blik, "pronto". No se puede anotar a nadie antes; al abrirse, solicitarla y Tyler la acelera. Caso esc_qoAq9xiabbLDVPPY.

## Dudas abiertas
Medio principal de Alemania, Chile y Peru: sin verificar. Ningun checkout se probo en vivo con IP de cada pais. Antes de anunciar un pais nuevo, probar con ?country=XX segun [[medios-de-pago-locales-por-pais]].
- Vipps (NO): Stripe lo tiene en private preview (doc oficial docs.stripe.com/payments/vipps, 2026-11-25): pide solicitar acceso con mail y header vipps_preview=v1 en la API; Impultienda tendria que soportarlo. Whop/Impul Pay: pendiente de aprobacion (Tyler). Noruega hoy = tarjeta.

00d. AUDITORIA 2026-12-10 (pedido "todos juntos"): Rumania, Ucrania, Francia, Israel, Serbia, Bulgaria, Grecia Tablas y Chequia Pesebre QUEDAN EN STRIPE. Checkout real (celular, ?country): Stripe = tarjeta + Google Pay + Link; Impul Pay (Whop) = solo tarjeta. Por 00c (todos los medios locales) no se cambia. Corea igual. Detalle: _staging/pasarelas-auditoria-2026-12-10/seguimiento.md.

- Salud de la cuenta Stripe (rechazo >10% en Impul Pay = volver a Stripe): [[regla-salud-cuenta-stripe]]
