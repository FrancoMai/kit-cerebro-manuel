---
type: leccion
created: 2026-11-30
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-30 (S/O BR)"
---
# Metodos de pago de Impul Pay se leen en el iframe de Whop, no con firecrawl

## Punto clave
firecrawl_scrape (aun con location del pais) NO renderiza el iframe de pago de Whop: no muestra Pix, Boleto ni otros metodos locales. Para afirmar que ve un comprador: Chrome de trabajo (regla 69), checkout?country=XX, leer por CDP el iframe cdn.whop.com/.../payments/payment/<idioma> (es un target aparte en /json/list). firecrawl sobre metodos de pago = SIN VERIFICAR.

## Caso (ejemplo)
Tienda BR con Impul Pay: se le dijo a Franco "sin Pix" por firecrawl; el iframe mostraba Cartao, Boleto y Pix.
