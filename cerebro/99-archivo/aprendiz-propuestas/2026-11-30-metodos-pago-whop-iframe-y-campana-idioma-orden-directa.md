# Propuesta aprendiz 2026-11-30: metodos de pago Impul Pay (iframe Whop) + campana Idioma con orden directa

Accion: ADD (leccion 1) + UPDATE (checklist de regla-ampliacion-de-idioma; la regla ORDEN DIRECTA MANDA ya existe, fallo su lectura). Recurrencia: no (1ra vez cada causa).

## Senal de deteccion
- Vas a afirmar que metodos de pago (Pix, Boleto, BLIK, GCash...) ve un comprador en una tienda con Impul Pay.
- Vas a proponer excluir/incluir un pais o tratar como problema una campana apagada en una oferta con campana "Idioma <X>".

## Causa raiz
1) Se verifico por proxy: firecrawl no renderiza el iframe de pago de Whop, y se tomo "no aparece" como "no existe".
2) Se diagnostico la segmentacion sin leer las ordenes directas de Franco en diario/estado de esa oferta.

## Leccion propuesta (04-lecciones/2026-11-30-metodos-pago-impulpay-se-leen-en-el-iframe-de-whop.md)
---
type: leccion
created: 2026-11-30
tags: [productos-digitales, meta-ads]
status: activa
moc: moc-productos-digitales
---
# Metodos de pago de Impul Pay se leen en el iframe de Whop, no con firecrawl
## Punto clave
firecrawl_scrape (aun con location del pais) NO renderiza el iframe de pago de Whop: no muestra Pix, Boleto ni otros locales. Para afirmar que ve un comprador: Chrome de trabajo (regla 69), checkout?country=XX, leer por CDP el iframe cdn.whop.com/.../payments/payment/<idioma>. Antes de proponer cambios de paises en una campana Idioma, leer diario/estado: si Franco ordeno incluir el pais (ORDEN DIRECTA MANDA) o apago a proposito la campana del pais, eso no es problema.
## Accion
- Metodos de pago Impul Pay: solo iframe Whop en Chrome de trabajo; firecrawl = SIN VERIFICAR.
- Campana Idioma: grep del diario/estado de la oferta por ordenes de Franco antes de proponer exclusiones.
## Caso (ejemplo)
Tienda BR con Impul Pay: se dijo "sin Pix" por firecrawl; el iframe mostraba Cartao, Boleto y Pix. Se propuso excluir BR de "Idioma Portugues"; Franco la queria CON BR y apago la de Brasil a proposito (Portugal excluido por tener tienda propia).

## Linea de INDEX
- **Metodos de pago Impul Pay o paises de campana Idioma** -> iframe Whop (Chrome trabajo ?country=XX), no firecrawl; diario: ordenes de Franco. [[2026-11-30-metodos-pago-impulpay-se-leen-en-el-iframe-de-whop]]

## Lineas de checklist (<=220)
- 2026-11-30 | atencion/diagnostico/clon-auditor | Metodos de pago Impul Pay: leer iframe Whop en Chrome de trabajo con ?country=XX; firecrawl no lo ve. [[2026-11-30-metodos-pago-impulpay-se-leen-en-el-iframe-de-whop]]
- 2026-11-30 | meta-armador | Antes de proponer paises en campana Idioma: leer diario por orden de Franco; campana pais apagada por el no es falla. [[2026-11-30-metodos-pago-impulpay-se-leen-en-el-iframe-de-whop]]

## Parche sugerido (no aplicado)
- 02-notas/regla-impulpay-o-stripe-por-pais.md, seccion de verificacion con checkout ?country=XX: agregar "leer el iframe de Whop por CDP en Chrome de trabajo; firecrawl no lo renderiza".
- CLAUDE.md regla 70 dice "revision visual del clon con firecrawl location": agregar excepcion "metodos de pago Impul Pay = iframe Whop en Chrome de trabajo".

APRENDIZAJE: lo que un scrape no renderiza (iframes de pago) no se da por ausente; se verifica en el navegador real.
