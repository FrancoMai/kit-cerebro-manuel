---
type: nota
created: 2026-10-31
tags: [productos-digitales, meta-ads, cerebro-ia]
source: "yo, sesion 2026-10-31 (pedido de Franco: checklist unico de pre-vuelo antes de cada etapa de lanzar-oferta)"
status: activa
moc: "[[moc-productos-digitales]]"
---

# Checklist de pre-vuelo (antes de cada etapa de lanzar-oferta)

## Punto clave
Cada etapa de `lanzar-oferta` arranca con su pre-vuelo: se mira un artefacto real (URL, panel, API), no un recuerdo. Si un punto falla, la etapa NO arranca: se anota el paso exacto en `01-diario` y se pasa a Franco solo lo que es suyo. Sin verde, no se avanza.

## Regla general
- Verde = verificado en vivo hoy (fecha y fuente). Rojo = no verificado o falla.
- Lo que no se puede verificar desde la sesion se marca rojo con el paso exacto, no se supone.

## Etapa 0. Pedido
- [ ] Franco dio oferta, nicho, pais/idioma y presupuesto por campana (regla 14). Si falta algo: una linea pidiendo eso y nada mas.

## Etapa 1. Tienda y cuentas (pre-vuelo de `lanzar-oferta` seccion 2)
- [ ] Impultienda: `impultienda_listar_tiendas` devuelve la tienda de la oferta (una tienda por oferta y pais, [[decisiones-landings-franco-2026-10-31]]).
- [ ] Cuenta de Meta: `ads_get_ad_accounts` la trae ACTIVE, `is_queryable` y con metodo de pago. Solo cuentas del mapa de HOT.md.
- [ ] Pixel de la oferta: `ads_get_dataset_stats` con `SERVER_ONLY` (token CAPI, regla 23).
- [ ] Pagina de Facebook del nicho existe y es la que va en la identidad (D18). Si no existe: paso para Franco o procedimiento verificado (ver pendiente abajo).
- [ ] Mercado nuevo: `cobro-por-mercado` corrido (regla 16) antes de hablar de anuncios.
- [ ] DEFAULT (Franco, 2026-11-01): Stripe y pixel de cada tienda nueva, sin pedirle nada, siguiendo [[procedimiento-conectar-stripe-y-pixel-impultienda]]. Tienda sin pasarela operativa o sin pixel con token CAPI = etapa 1 en rojo.

## Etapa 2. Oferta (`investigar-mercado` -> `voz-cliente` -> `oferta-completa` -> `pricing`)
- [ ] Banco de voz del cliente con 30 o mas citas, cada una con su fuente (`voz-cliente`).
- [ ] Promesa unica escrita. Es la misma en H1, portada y anuncio (D7).
- [ ] Nombre del producto y mecanismo escritos.
- [ ] Precio en moneda local (regla 25; se anota en `01-diario`). EXACTAMENTE 5 order bump pre-compra + 4 upsells + 4 downsells post-compra (regla 58, D52, DURA).
- [ ] Ninguna cifra, resena o contador inventado (regla 44; [[2026-10-23-no-se-escriben-resenas-ni-urgencia-inventadas]]).

## Etapa 3. Landing (`maqueta-landing` -> `circuito-landing-impultienda`)
- [ ] Leer [[decisiones-landings-franco-2026-10-31]] y la leccion [[2026-10-30-landing-leer-el-cerebro-antes-de-escribir-html]] antes de escribir HTML.
- [ ] Tienda clasica con guardar_html (no checkout). Telefono apagado: solo email, nombre y apellido ([[2026-10-31-checkout-sin-telefono]]).
- [ ] Moneda local en precio y checkout; base en USD con cambio del dia.
- [ ] `evaluar-landing` devuelve ENTREGABLE. Si dice NO ENTREGABLE, no se publica.
- [ ] URL abierta en vivo: titulo, precio y boton correctos.
- [ ] Checkout con EXACTAMENTE 5 order bump pre-compra + 4 upsells + 4 downsells (regla 58, D52, DURA): contados con el conector. Otro numero = etapa 3 en rojo.

## Etapa 4. Imagenes (`apimart-generacion-de-imagenes`)
- [ ] Imagenes de la oferta revisadas una por una (marca, texto, sin contenido prohibido).
- [ ] Tope APIMart 8 USD por oferta, lo decide Claude sin pedir OK (se anota en el diario).
- [ ] Portada con titulo y nombre del producto; upsell con portada distinta (feedback-portada-upsell-distinta-y-coherente).
- [ ] Ebook de bono o upsell con portada aprobada: no regenerar las portadas ya aprobadas ([[2026-10-31-generar-ebook-regenera-portada-de-bonos]]); decide Claude.

## Etapa 5. Anuncios (`creativos` o `metodo-6c`/`ugc-dopamina` -> `meta-ads`)
- [ ] Creativos en 4x5 y 9x16, uno por anuncio (N anuncios segun [[ficha-lanzamiento-vigente]], hoy 3).
- [ ] Una campana, un conjunto. Advantage+ en campana y conjunto (decisiones D1-D29).
- [ ] Identidad = pagina de Facebook, creative inline con `object_story_id` + `url_tags` (regla 20; sin `instagram_user_id`; Instagram ON: conjunto sin publisher_platforms ni *_positions). De cero o por post id: "Lo mas destacado del sitio web" y "Coleccion" APAGADAS, vistas como las ve Franco (borrador MCP o Administrador), no solo payload-meta.py vivo (Franco 2026-12-10) [[2026-12-10-meta-post-id-tambien-lleva-receta-mejoras-ia]].
- [ ] UTM de Impultienda en cada anuncio (regla 20): `utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}`.
- [ ] Atribucion 7d_click.
- [ ] Catalogo sacado de la campana (regla 17): `promoted_object` sin catalogo.
- [ ] Anuncios en PAUSADO hasta el paso 7. Registrados en `registro-pruebas-meta-ads` con hipotesis y fecha de revision (regla 19).

## Etapa 6. Revision independiente
- [ ] `compliance-checker` sobre copy, landing y anuncios: ningun [ROJO].
- [ ] Hook de criterio pasado. CRITERIO_OK lo da Claude con el auditor (Franco 2026-11-17: nada pide su OK) ([[2026-10-15-ofertas-releer-criterio-antes-de-cada-tanda]]).

## Etapa 7. Lanzamiento (solo con orden explicita de Franco: "lanza X", regla 14)
- [ ] Presupuesto por campana es el que dio Franco.
- [ ] Cobro y medios de pago del mercado listos ([[medios-de-pago-locales-por-pais]]).
- [ ] Publicar. Destildar borradores ajenos en el Administrador ([[2026-10-12-meta-borrador-se-convierte-en-catalogo]]).

## Etapa 8. Verificacion por artefacto (reglas 9 y 41)
- [ ] `ads_get_creatives`: cada anuncio con `url_tags`, pixel y estado.
- [ ] Producto Impultienda activo; landing abierta en vivo con 5 order bump pre-compra y 4+4 post-compra (regla 58, D52).
- [ ] Una linea: `LANZADA <oferta> | landing <url> | campana <id> | presupuesto <USD/dia> | cuenta <nombre>`, o `PARCIAL <oferta> | falta <paso exacto>`.
- [ ] Anotado en `01-diario` y `03-mocs/panel-ceo.md`.

## Etapa 9. Escala y corte (cada dia, con Shopify)
- [ ] Conciliacion: pedidos Shopify con `utm_source=facebook` contra compras de Meta. Manda Shopify (regla 30).
- [ ] Apagado (D33 final): a las 48 h sin ganancia se apaga si o si; despues, 3 dias cerrados sin ganancia = apagar, con ganancia = dejar. SIN corte de 15 USD. ROAS>=7 con 3+ compras: x2 (D34b). Replica: ROAS>=2 estable en 4 dias (D38/D40).
- [ ] Test 25 USD (D32); dias cerrados, nunca el en curso. Escala D34: +20% cada 3-4 dias; ROAS>=7 x2 y 48 h. Senal de replica D38: misma oferta traducida a otro mercado.
- [ ] Mercado de lanzamiento segun D30 (CPM bajo, Rumania n.1 desde 2026-11-26) y video con portada desde 0,0 s (D31).

## Pendientes: ninguno bloquea (2026-11-17)
Lo que antes estaba aca (pagina nueva, MCP caidos) esta resuelto: paginas fijas Create True Life <ID> y S/O <ID> (desde 2026-12-18; Good Living Today y Good Life Today nunca mas), conectores operativos, contracargos solos. Un item nuevo se anota con fecha y vence a los 7 dias: si vence, se borra o se resuelve, nunca frena.
