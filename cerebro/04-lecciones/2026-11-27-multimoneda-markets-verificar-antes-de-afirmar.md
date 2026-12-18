---
type: leccion
created: 2026-11-27
tags: [productos-digitales]
status: activa
recurrencias: 1
validada: 2026-11-27
moc: "moc-productos-digitales"
---

# Moneda local en Impultienda: se verifica en la ayuda y como visitante antes de afirmar

## Qué pasó
En una sola sesion le di a Franco 3 afirmaciones falsas sobre Impultienda:
1. "La tienda muestra euros en Italia". No: con Markets activo, todo pais sin mercado propio paga en USD.
2. "Los bonos no se pueden convertir". Se resolvio con data-bmult + el script bv().
3. "Impultienda guarda el pais de los intentos de pago". No lo guarda; el pais sale de Meta, con breakdown country.

Ademas, la landing tenia los precios escritos a mano en lei: un italiano veia lei y pagaba en otra moneda.

Tambien se lanzo un agente para "todas las monedas" sin estimar el costo (~5.000 llamadas): tuvo que frenar.

## Por qué pasó
Respondi de memoria y por suposicion, sin mirar la ayuda oficial (impultienda_faq) ni entrar como visitante del pais (firecrawl con location).

## Cómo evitar
- Antes de afirmar como funciona la moneda, el checkout o los datos de Impultienda: impultienda_faq + prueba como visitante de 2 paises (landing y /checkout?country=XX).
- Toda landing de HTML propio con {{price}}, {{original_price}}, {{currency}} y {{upsell_N_price}}; los bonos con data-bmult y bv() (modelo: intelepciunea-ascunsa-ro).
- Antes de lanzar un agente masivo: tiendas x operaciones x 2 (vista previa + confirmar). Si pasa de ~200, se propone a Franco una via mas barata.
- Las vistas previas de Markets van de a una: cada cambio invalida los tokens de las otras.

## Señal de detección
Estás por decir en que moneda ve o paga un comprador, que dato guarda Impultienda, o por armar una tienda o campana para varios paises.
