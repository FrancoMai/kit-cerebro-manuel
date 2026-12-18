---
type: nota
created: 2026-11-14
tags: [meta-ads, ofertas, finanzas]
status: activa
source: "terceros: Lebesgue 'Facebook CPM by country' (panel ecommerce 2026, publicado 2026-07-27) y Stackmatix 'Facebook Ads CPM by Country 2026'; cruzado con precios D5. NO medido en las cuentas propias (Polonia sin gasto en 30 dias en la cuenta consultada; Francia solo trafico frances). Decision: Franco 2026-11-14."
moc: "[[moc-meta-ads]]"
aliases: ["CPM por pais", "Donde lanzar ofertas nuevas"]
---

# CPM de Meta por país y dónde lanzar (2026-11-14)

## Punto clave
ACTUALIZADO 2026-11-26 (Franco): el n.1 es RUMANIA. Medido en la cuenta: CPM real Italia 31 USD (no 6), costo/venta IT ~35 vs RO ~8; ver [[por-que-sabiduria-oculta-vende-barato-vs-ofertas-nuevas-2026-11-26]]. Texto viejo: Italia era el candidato n.1: CPM ~6,06 USD pero ticket de oeste de Europa (D5: 19,90 EUR), así que cuesta menos CPM por dólar de ticket que Polonia (5,55 con ticket ~15-17 USD). Los CPM son benchmark de terceros, no de nuestras cuentas: hay que medir el CPM real en el primer test de cada país y corregir esta tabla. Decisión D30 en [[decisiones-oferta-franco-2026-11-14]].

## CPM por país (USD, Lebesgue 2026; terceros) y CPM por dólar de ticket
Ticket de referencia = D5 (oeste 19,90 EUR ~ 22 USD aprox.; este ~17 USD; Polonia hoy base 15 USD). La columna "CPM / ticket" = CPM dividido el ticket: más bajo = mejor.

| País | CPM | Ticket ref. (USD) | CPM / ticket | Nota |
|---|---|---|---|---|
| Italia | 6,06 | ~22 | 0,28 | n.1: Luca lo prueba y dice que entra bien |
| España | 6,65 | ~22 | 0,30 | no está en la lista de Luca (Gemini lo oyó; dudoso) |
| Rumania | 5,38 | ~17 | 0,32 | en la lista de escala de Luca |
| Francia | 6,95 | ~22 | 0,32 | Luca: entra bien; ya tenemos cuentas en francés |
| Chequia | 5,70 | ~17 | 0,34 | Luca: entra bien |
| Polonia | 5,55 | ~15-17 | 0,33-0,37 | ya validado: PAN ROAS 2,16 con CPA ~11 |
| Alemania | 9,05 | ~22 | 0,41 | Luca: entra bien, CPM alto |
| Hungría, Eslovaquia, Eslovenia, Croacia | 5,1-5,4 | ~17 | ~0,31 | candidatos nuevos de CPM bajo; sin pruebas de Luca |
| Grecia, Bulgaria | 4,89 / 4,21 | ~17 | 0,25-0,29 | CPM más barato de Europa; poder de compra y pago local sin verificar |
| EE.UU. | 16,08 | 27 | 0,60 | Luca: "más complicado" |
| Brasil, México, Colombia, Chile | 2,0-3,9 | sin ticket validado | — | CPM muy bajo pero ticket y cobro distintos; no es la estrategia hoy |

Los CPM de Stackmatix dan rangos más altos (Italia 5,4-9,2, Francia 6,8-11,2, Alemania 7,6-12,4): el orden entre países es el mismo.

## Orden de lanzamiento propuesto
1. ITALIA (nueva; Franco; Luca la sigue probando). Antes: `cobro-por-mercado` y pago local (regla 16), tienda propia en euros (una tienda por oferta y país).
2. POLONIA (mercado ya activo y validado con PAN y NUGGETS).
3. CHEQUIA, RUMANIA (CPM bajo; lista de Luca) como siguientes ante ROAS ≥ 3 en 4 días (D34).
4. FRANCIA y ALEMANIA al final de la primera tanda de 7 mercados: el CPM es más alto pero el ticket oeste lo compensa.
Pendiente de revisión: HUNGRÍA, GRECIA, BULGARIA (candidatos baratos); se prueban solo si pega el escalón anterior.

## Sabiduria Oculta: pais nuevo elegido (2026-11-18)
- Franco (2026-11-18): LatAm y paises ya vendidos estan quemados para S/O; Italia vende muy bien. Nuevos para el: Portugal, Rumania, Hungria, Eslovaquia.
- Elegido: PORTUGAL (clon literal de S/O Italia, traducido a portugues de Portugal; Impul Pay + EUR). Interes del nicho en Google Trends (terminos en espanol, sesgado): Numerologia PT 94, Tarot PT 75, Esoterismo PT 25. Portugal no esta en la tabla de CPM de arriba: se mide en el test.
- CPM real Italia S/O: 26,93 USD (muy sobre el benchmark de 6,06): no confiar en el benchmark; anotar el CPM real de Portugal por pais en [[registro-pruebas-meta-ads]].

## Sabiduria Oculta: Paises Bajos (2026-11-19)
- Franco (2026-11-19): solo paises con Impul Pay; Rumania descartado (necesita Stripe). Ya vendio en los demas de la lista menos PAISES BAJOS: elegido (clon literal de Italia en neerlandes, Impul Pay con iDEAL, 19,90 EUR). No esta en la tabla: CPM real se mide en el test.

## Cómo se corrige
- En cada test de país, anotar CPM real (Meta `cpm` por país: `ads_get_ad_entities` con breakdown country) en [[registro-pruebas-meta-ads]]; si difiere más de 30% de esta tabla, se actualiza esta nota.
- Nunca decidir por el CPM solo: manda ventas y costo por venta (D32).
