---
type: propuesta
created: 2026-11-19
tags: [meta-ads, ofertas]
status: propuesta
moc: pendiente
---

# Propuesta: revisar un clon "con VPN del pais" (UPDATE, sin leccion nueva)

- Senal: se va a revisar landing/checkout/anuncio de un mercado como lo ve un visitante local, o se esta por decir "puedo usar VPN".
- Causa raiz: se afirmo una capacidad sin verificar que existiera (regla 35); no hay herramienta VPN en ~/herramientas, notas ni PATH.
- Accion: UPDATE. No leccion nueva ni regla nueva: ya lo cubre la regla 35 y la linea de INDEX "decir ya quedo ... verificalo en vivo / SIN VERIFICAR". Solo se agrega la via verificada.

## Linea de INDEX (UPDATE a la linea 36, "armar, clonar, mostrar o publicar una landing", agregar al final)
Ver como visitante de un pais: NO hay VPN; la via verificada es `firecrawl_scrape` con `location {country, languages}`; sin eso, decir SIN VERIFICAR.

## Linea de checklist (<=220 caracteres)
- 2026-11-19 | clon-auditor, meta-auditor, clon-tienda | Para ver una landing o checkout como visitante de otro pais usa firecrawl_scrape con location del pais; nunca afirmes VPN; si no se pudo, SIN VERIFICAR.

## Parche a agentes
- clon-auditor, seccion de revision de landing/checkout traducido: agregar "vista local = firecrawl_scrape con location {country, languages} del mercado; no existe VPN; sin esa vista, marcar SIN VERIFICAR". (Linea exacta: la define el orquestador al abrir el archivo; no lo edite.)

## Recurrencia
1ra vez de esta causa (capacidad afirmada sin verificar). No llega a 3 strikes.
