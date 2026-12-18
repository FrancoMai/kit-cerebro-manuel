---
type: captura
created: 2026-10-21
tags: [productos-digitales]
source: "guia 'Cobrar en cada pais' de La Biblia de los Productos Digitales (contenido de Impultienda, cifras propias no auditadas), artifact https://claude.ai/artifact/BkPRejwk142zyWVBaaTxTY, leida por Lautaro el 2026-10-14, mas hallazgos verificados en sus tiendas y en la doc oficial de Stripe (2026-10-14 a 2026-10-21); destilado para Nahue 2026-10-21. No es criterio de Lautaro"
status: activa
moc: moc-productos-digitales
aliases: ["Medios de pago locales por pais", "Cobrar en cada pais"]
---

# Medios de pago locales por pais (Stripe + Impultienda)

## Punto clave
En Impultienda un medio local (BLIK, iDEAL, Bancontact...) solo le aparece al comprador si se
cumplen TRES cosas a la vez: prendido en Stripe (estado "Activo"), interruptor "Metodos de pago
locales" prendido en ESA tienda, y precio en la moneda del pais. Si falla una, ve solo tarjeta.
Un medio que falta no da error: solo vende menos (regla dura 16 de CLAUDE.md, skill
/cobro-por-mercado).

## Detalle
- Pasos: Stripe -> Configuracion -> Metodos de pago (cada uno en "Activo"; Bizum pide numero
  fiscal). Impultienda -> Configuraciones -> Pagos -> "Metodos de pago locales": viene apagado y
  es POR TIENDA (tambien las clonadas); guardar, recargar y releer. Markets: mercado por pais
  con precio en cada producto, bono y post-compra.
- Por pais: base siempre tarjeta + Apple Pay + Google Pay + Link. Imprescindibles: BLIK
  (Polonia, PLN), iDEAL (Paises Bajos), Bancontact (Belgica). Prender: Satispay (Italia),
  EPS (Austria), Bizum (Espana), MB WAY (Portugal), Klarna (DE/AT/CH/FR/BE/FI), Pix (Brasil),
  UPI (India). Opcional: OXXO (Mexico), Amazon Pay y Cash App Pay (EE. UU.).
- Multibanco (Portugal) es voucher: queda pendiente hasta que pagan en el cajero; sin mails
  solo se paga ~1 de 3. Prender + secuencia de recuperacion por mail.
- Con LLC de EE. UU., Stripe no da MobilePay, Swish ni TWINT: ahi tarjeta y Apple Pay.
- Cifras de la guia: ~91 % de aprobacion en Stripe en sus tiendas. Sin LLC: Whop / Impul Pay,
  arrancando por paises con aprobacion >= 70 % (Espana, Reino Unido, Irlanda).
- PayPal: la guia lo desaconseja (180 dias de disputa, sin proteccion para intangibles). En
  Impultienda Lautaro cobra sin PayPal; en sus tiendas Shopify PayPal sigue prendido y esta
  bien asi (decision suya: no proponer cambios).

## Detalle: verificado en tiendas reales (2026-10-14 a 2026-10-21)
- Modo Multidivisa de Impultienda: el precio se convierte solo a la moneda del comprador.
  Activar Markets reemplaza esa conversion y los paises sin market pasan a cobrar en USD.
- Hay medios que dependen de que Stripe los habilite en la cuenta (iDEAL, Przelewy24, UPI,
  Affirm, Alipay, Scalapay pueden figurar "no disponibles"). Sin iDEAL una tienda holandesa
  pierde el medio que usa ~9 de 10 compradores.
- Doc oficial de Stripe: BLIK con cuenta de EE. UU. cobra solo en PLN; Przelewy24 prohibe el
  rubro adulto (MCC 5967).
- La Multidivisa de una tienda nueva no se guarda hasta conectar Stripe por OAuth en esa tienda.
- Con OXXO prendido, el checkout de Mexico (?country=MX) lo muestra debajo de Tarjeta. Chile no
  tiene medio local en Stripe: la via es dLocal Go (Impultienda lo integra). Impul Pay cobra
  solo tarjeta/Apple/Google Pay; su Mercado Pago es solo para Argentina.

## Aplicacion
Antes de que se anuncie un mercado nuevo, probar el checkout con ?country=XX (o IP real del
pais) y mirar que medios aparecen. Que tiendas, que paises y que precio en cada moneda lo decide
Lautaro (reglas duras 10 y 14). Idioma y transcreacion: [[transcreacion-landings-y-anuncios-por-idioma]].
