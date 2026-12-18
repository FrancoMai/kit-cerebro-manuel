---
type: nota
created: 2026-12-10
tags: [meta-ads]
status: activo
moc: moc-meta-ads
source: "medido por Graph API 2026-12-09/10 (477 anuncios) + prueba en vivo; yo, sesion 2026-12-10"
---

# Conclusion: por que las campanas nuevas no gastaban (02-10/12/2026)

## Punto clave
Lo nuevo no gastaba porque las publicaciones (posts) de los anuncios las creaba la app "Claude Cerebro 2.0", que estaba en MODO DESARROLLO: esos posts solo los veian los roles de la app, asi que Meta los mostraba "activos y aprobados" pero sin publico. Al publicar la app (10/12 ~10:00 AR) los mismos anuncios entregaron en minutos. No era la cuenta, la pagina, el pago ni el tope de anuncios.

## Prueba
- 0 de 387 anuncios con post creado por la app en desarrollo tuvieron una impresion; 61 de 75 con post creado por el conector oficial de Meta (ads MCP server) entregaron.
- Mismo conjunto (Ucrania Tablas): anuncio del conector 555 impresiones, los 2 de la app 0.
- Lo viejo entregaba porque reusaba posts que habia creado el conector antes del 01/12 (en la cuenta francia el conector estaba habilitado; en CP CEREBRO no, is_ads_mcp_enabled=false). Desde 02/12 la app empezo a crear los posts y todo lo nuevo quedo invisible.
- CP CEREBRO 2: el 05/12 se rehicieron anuncios con el conector y "gasto todo de golpe"; misma causa.
- Errores que lo decian y no se leyeron a tiempo: 1885183 (post de app en desarrollo, debe ser publica) y 3843057 (app sandbox).
- Al publicar la app: Portugal, Japon, Brasil 30 Noches, Biblia Etiope BR y Eslovaquia gastaron en minutos (presupuesto del dia acumulado).

## Hipotesis descartadas (con prueba)
Falta de pago (cuentas al dia), pagina (Good Life Today tampoco gasto antes del cambio), tope de 250 anuncios por pagina (se bajo a 93 y no cambio), superposicion de subastas (no explicaba ofertas nuevas).

## Que queda como regla
- App Claude Cerebro 2.0 PUBLICADA (politica de privacidad en <tienda>.impultienda.ar/politica-de-privacidad). Si vuelve a "en desarrollo", nada nuevo entrega.
- Anuncios siempre DE CERO (object_story_spec); post-id deja mejoras IA prendidas en el Administrador.
- Campana nueva con 0 impresiones a las 6 h: mirar primero quien creo el post y el modo de la app.
- Toda causa debe explicar tambien lo que SI entrega.

## Costo del diagnostico
228 anuncios pausados el 09/12 que nunca tuvieron chance ([[anuncios-gasto-cero-pausados-2026-12-09]]); 18 conjuntos de renovacion de mas; un anuncio que entregaba borrado al reemplazarlo. Detalle: _staging/diagnostico-no-entrega-2026-12-10/.
