---
type: leccion
created: 2026-11-29
tags: [meta-ads]
status: activa
moc: moc-meta-ads
validada: 2026-11-29
---
# Segmentacion por idioma: grupos de paises e idioma se verifican en vivo

## Punto clave
Meta BORRA EN SILENCIO los country_groups con nombre invalido ("latam", "northamerica"): el conjunto S/O Idioma Espanol quedo solo con Europa. Y el locale 6 es INGLES (EE.UU.), no espanol. Despues de crear o editar un conjunto se relee targeting en vivo y se compara contra lo pedido, antes de decir listo.

## Que paso
- Pedido de Franco: continentes donde mas se habla espanol, menos Argentina, idioma espanol.
- Se envio country_groups ["latam","northamerica","europe"] y locales [6,23]. Meta guardo solo "europe" sin error; 6 = English (US).
- Ademas, la tienda no tenia mercado Argentina: con mercados propios, el pais sin mercado ve USD (Default). Franco lo vio en dolares desde Argentina.
- Quedo prendido "Optimizar destino del sitio web" (no se maneja por el conector).

## Regla
1. Grupos validos: south_america, central_america, north_america, caribbean, europe (con guion bajo). Nunca "latam".
2. Espanol = locales 7 (Espana) y 23 (todo el espanol). Ingles = 6 y 24: jamas en un conjunto de idioma espanol.
3. Releer el conjunto en vivo (ads_get_ad_entities targeting) y comparar grupo por grupo y locale por locale con el pedido.
4. Tienda con Markets y mercados propios: crear mercado para cada pais desde el que Franco o los clientes miren (Argentina en ARS, precio redondo, tachado = precio/0,25), verificado con ver_markets.
5. "Optimizar destino del sitio web" va APAGADO en todo anuncio: se apaga en el Administrador (Chrome de trabajo) y se verifica antes de cerrar el lanzamiento. Solo quedan ON comentarios relevantes y mejorar CTA.
