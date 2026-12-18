---
description: Arma la biblioteca de anuncios (que anuncio vende, por oferta y por pais) y la publica como artifact
---

# /biblioteca — biblioteca de anuncios

Objetivo: una pagina (artifact) que muestre, por oferta, cada anuncio con su miniatura y sus numeros,
para ver de un vistazo que anuncio vende y en que pais. Solo LEE: nunca pausa, crea ni cambia nada.

## Pasos
1. Fecha: `python3 ~/herramientas/hoy.py`. Ventana = los ultimos 7 dias CERRADOS (sin hoy).
2. Cuentas: con el conector Meta ADS MCP, `ads_get_ad_accounts`; usar las ACTIVAS. Si el conector no
   esta, avisar: "se activa en Configuracion > Conectores de claude.ai" y frenar (no inventar numeros).
3. Anuncios: por cuenta, `ads_get_ad_entities` a nivel anuncio con gasto, clics, CPC, visitas a la
   pagina (landing_page_view), pagos iniciados (checkout) y compras, desglosado por pais. Guiarse por
   `~/herramientas/biblioteca/prompt-meta.md` (formato del JSON).
4. Miniaturas y gancho: `ads_get_creatives` de cada anuncio con gasto (imagen o thumbnail del video,
   primera linea del texto = gancho).
5. Ventas de TIENDA (mandan sobre Meta): con el conector de tu tienda (ej. `impultienda_campanas_utm`)
   las ventas por utm_content (= nombre del anuncio). Guia: `~/herramientas/biblioteca/prompt-ventas.md`.
   Si una oferta no tiene ventas de tienda, mostrar las de Meta marcadas "segun Meta".
6. Agrupar: oferta = campana (nombre "TIPO | MERCADO | PRODUCTO | ..."); una tarjeta por anuncio
   (junta copias A/B/C y el mismo nombre en varias cuentas). En la tarjeta: miniatura, gancho, gasto,
   CPC, visitas, costo por checkout, checkouts, ventas; abajo tabla por pais. Ventas en verde,
   rechazados en rojo. Orden: ventas, despues checkouts.
7. Armar el HTML con el estilo de `~/herramientas/biblioteca/estilo.css` y publicarlo con la
   herramienta Artifact. Si queres correrlo como bot: `python3 -I ~/herramientas/biblioteca/biblioteca_anuncios.py leer|armar|subir`
   (ver su cabecera; necesita token propio de solo lectura en ~/herramientas/.env, nunca en markdown).
8. Al dueno: el link + 3 lineas (mejor anuncio, el que mas gasta sin vender, pais sorpresa).
