---
type: leccion
created: 2026-10-31
tags: [ofertas, productos-digitales, finanzas]
status: activa
recurrencias: 3
validada: 2026-11-08
moc: moc-productos-digitales
source: "yo, sesion 2026-10-31; 2026-11-04; Franco 2026-11-08 (pan PL: base cargada como 59 USD, principal sin portada, portada de upsell fea, landing corta)"
---

# Base en USD = zl / cotizacion; precio fijo en zl en el mercado; portada principal = portada de la landing

## Punto clave
Tienda en USD base (zl / cotizacion del dia); el mercado local lleva precio fijo redondo en zl; a Franco se le informa zl primero. La portada principal es la misma imagen que la de la landing. Antes de dar la tienda por lista: landing-auditor y /evaluar-landing.


## Que paso
- 2026-10-31 y 11-04: numeros en zl cargados como USD, o USD informados al dueno.
- 2026-11-08 (error por seguir esta leccion mal escrita): pan PL con base 59 "USD" (= 59 zl). Con el mercado Default, un comprador fuera de Polonia veria 59 dolares. Ademas: principal sin portada, portada de upsell de baja calidad, landing de 6 bloques sin FAQ.

## Regla correcta (Franco, 2026-11-08)
- La tienda va en USD base. Base = zl / cotizacion del dia (open.er-api.com; 2026-11-08: 1 USD = 3,93681 PLN). Ej: 59 zl -> 14,99; 49 -> 12,45; 39 -> 9,91; 29 -> 7,37; 19 -> 4,83.
- El mercado local lleva precio FIJO redondo en zl para CADA producto (`precio_por_pais`). El comprador de Polonia ve 59 / 49 / 39 / 29 / 19 zl.
- Al informar a Franco: zl primero, USD base entre parentesis.
- El producto principal SIEMPRE lleva portada subida, y es la MISMA imagen que la portada de la landing, llamativa. Cada upsell, portada propia del mismo estilo; nunca foto suelta.
- Verificar con IP del pais (VPN) landing, checkout y upsells. Si falta, la tienda no se da por lista.
- Antes de dar una tienda por lista: agente `landing-auditor` (.claude/agents) + /evaluar-landing.

## Senal de deteccion
- **Vas a cargar un precio, una portada o una landing en una tienda multidivisa -> base USD convertida, fijo local en cada producto, portada principal = landing, y pasa por landing-auditor antes de decir "listo".**

Ver [[circuito-landing-impultienda]] y [[procedimiento-postcompra-impultienda-juegos-y-ab]].
