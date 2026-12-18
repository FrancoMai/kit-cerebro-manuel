---
type: leccion
created: 2026-11-17
tags: [meta-ads, cerebro-ia]
status: propuesta
moc: moc-meta-ads
---
# Armado Meta: contexto angosto, anuncios solo por conector, dominio cargado en etapa B
Senal: meta-armador cae por "autocompact thrashing"; error 1885183 al crear anuncio por API; hook-armado-meta frena por dominio ausente en paginas-por-dominio.json.
Causa raiz: el armado mete salidas grandes al contexto y deja pasos de configuracion (dominio) para el final.
## Punto clave
(1) meta-armador: salidas del conector/archivos >5k chars a archivo + grep; si cae, el orquestador arma con script (armar-r3.py), nunca reintento igual. (2) Anuncios SOLO por ads_create_ad del conector con tracking_specs fb_pixel; la API directa da 1885183 (app en modo desarrollo). (3) landing-constructor agrega el dominio a herramientas/paginas-por-dominio.json al crear la tienda (etapa B).
INDEX: armado Meta cae/1885183/hook frena por dominio -> salidas a archivo, anuncios solo por conector, dominio en etapa B -> [[2026-11-17-meta-armador-contexto-y-dominio]]
Checklist: 2026-11-17 | meta-armador, landing-constructor | Salidas >5k a archivo; anuncios solo por conector con fb_pixel; cargar dominio en paginas-por-dominio.json al crear la tienda. [[2026-11-17-meta-armador-contexto-y-dominio]]
Parche: landing-constructor, cierre de etapa B: agregar paso "dominio -> paginas-por-dominio.json". Accion: ADD (sin match previo). Recurrencia: thrashing = 2da causa de salidas grandes (regla 54).
