---
type: nota
created: 2026-12-12
tags: [ofertas, meta-ads, ventas]
status: vigente
moc: pendiente
source: "yo, sesion 2026-12-12 (consulta de Franco sobre tiendas con Stripe e Impul Pay)"
---

# Pasarelas y gasto de Meta hoy (2026-12-12)

## Punto clave
- "Activa" para Franco = tienda con campaña gastando en Meta ahora, NO tienda activa en Impultienda. Hay 95 tiendas en Impultienda, pero el universo de gasto es otro.
- Pasarelas de las 95 tiendas en Impultienda: 40 Impul Pay (Whop), 52 Stripe, 1 Mercado Pago (sabiduriaoculta-ar), 2 de prueba sin pasarela sin identificar.
- Gastando hoy en Meta (snapshot 2026-12-12): unas 69 campañas en unas 50 tiendas. 19 con Impul Pay, 29 con Stripe, 2 campañas de idioma sin tienda clara.

## Detalle
- Impul Pay (19 con gasto hoy): saggezzanascosta, yincang-zhihui, rejtettbolcsesseg, skryta-mudrost, karacsonyi-vacsora-olcson, kryfisofia, blagdanske-plate-hr, skrivena-mudrost-hr, tabuas-petiscos-br, tabuas-petiscos-pt, sabedoria-oculta-br, sabedoria-oculta-pt, skryta-moudrost, biblia-etiope-88-livros, biblia-etiope-88-livros-pt, alma-gemea-pt, alma-gemea-br, 30-noites-de-paz, hidden-wisdom-in.
- Stripe (29 con gasto hoy): doldvisdom, intelepciunea-ascunsa-ro, piateles-mezedes-giortes, vanocni-cukrovi-cukrarna, grecia-munecos-de-navidad-a-crochet-12-1, prykhovana-mudrist, glyka-christougenna-poulisi, dulciuri-craciun-fara-zahar, sporidnena-dusha, alma-gr, biblia-efiopska-88, ethiopia-bible-88-kr, vivlos-aithiopias-88, yeonghon-ui-jjak, julbord-fest, skrita-mudrost, sumgyeojin-jihye, skrivena-mudrost, sagessecachee, hochma-nisteret, kakusaretachie, misy-sviatky, betlem-hackem, sutoa-no-kokoro, suflet-pereche, tablas-fiestas-jp, sviatkovi-zakusky-ua, biblia-etiopiana, platouri-sarbatori.
- Sin tienda clara: "Idioma Frances S/O - RENOVACIONES" e "Idioma Rumano S/O - RENOVACIONES" (CP CEREBRO).

## Como se mide (y limites)
- CP CEREBRO (act_<CUENTA_META>) NO está habilitada en el conector de Facebook Ads (error "not enabled for the Ads MCP"). Se consultó la Graph API con META_TOKEN del entorno (`act_<id>/campaigns`, insights date_preset=today). El token nunca se imprime.
- CP CEREBRO 2 (act_<CUENTA_META>) sí responde por el conector: 5 campañas con gasto hoy, todas Stripe.
- El cruce campaña->tienda fue por NOMBRE, no por la URL del anuncio que pide la regla de 'tienda<->campana por subdominio'. Confirmar con la URL antes de decidir sobre una tienda concreta.
- Foto de un momento: campañas ACTIVE con gasto 0 hoy (las de 13/12 que arrancan a las 00:00) no cuentan.

## Lecciones
- Error mío: primero conté tiendas "activas" según Impultienda (estado active). Franco corrigió: activa = campaña gastando en Meta. Ante la palabra "activas" en este cerebro, usar gasto de Meta.
- Si el conector de Meta no tiene la cuenta habilitada, la Graph API con META_TOKEN es la vía (regla 60). No detenerse.

Ver también: [[ficha-regla-pasarelas-cobro]], [[regla-impulpay-o-stripe-por-pais]], [[caso-meta-campanas-activas-sin-entrega-2026-12-03]].
