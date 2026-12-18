---
type: ficha-regla
created: 2026-12-11
version: 2026-12-11
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "CLAUDE.md vigente, literal (generar-fichas.py v2); texto largo en [[claude-md-texto-completo-2026-12-11]]"
aliases: [Ficha Landing, tienda Impultienda y checkout]
---
# Ficha de reglas: Landing, tienda Impultienda y checkout

## Punto clave
Reglas operativas de landing, tienda impultienda y checkout, LITERAL de CLAUDE.md; cada regla vive en UNA sola ficha. Manda lo vigente.
Cambiar una regla = CLAUDE.md + su ficha (propagar-regla.py). Historia y texto largo: [[claude-md-texto-completo-2026-12-11]].

## Reglas

### Vigentes (2026-10-31): leer esto primero
- ZONA HORARIA (Franco, 2026-12-01): toda tienda Impultienda en America/Argentina/Buenos_Aires; campanas nuevas inicio 00:00 AR del dia siguiente.
- CLARITY (Franco, 2026-11-26): proyecto propio por tienda (clarity_id, token, `alta_clarity.py`); sin eso no esta lista. Diario 03:40; la landing se cambia solo por datos de Clarity. [[procedimiento-clarity-por-tienda-y-mejora-diaria]]
- UTMIFLOW (Franco, 2026-11-24): tras pixel y CAPI, `utmiflow-conectar.js <subdominio>` + comision 5,2%; token en variable; verificar impultienda_campanas_utm. Sin eso no esta lista. [[procedimiento-conectar-utmiflow-tienda-impultienda]]
- Landings: una tienda por oferta y pais, moneda local, estructura fija, sin multi-idioma ([[decisiones-landings-franco-2026-10-31]]); clonadas = literal.

### Reglas duras
20. Todo anuncio lleva los UTM de Impultienda (criterio de Lautaro, 2026-10-18), en url_tags del creativo (inline en ads_create_ad; meta_ads.py lo pone; hook-armado-meta.py lo exige), tal cual:
   utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}
   [[reglas-armado-campanas-meta]]
23. Ninguna oferta se lanza sin token CAPI (criterio de Lautaro, 2026-10-20): Claude carga el token (META_TOKEN, impultienda_configurar_tracking, o `node ~/herramientas/capi-impul-env.js <pixel> <subdominio>`) y verifica con test_event_code. [[2026-10-13-meta-ads-pixel-de-la-landing-igual-al-de-la-campana]]
26. Impultienda: todo anuncio a una tienda Impultienda lleva pixel y los UTM de la 20 (2026-10-22).
46. Impultienda por MCP (Franco, 2026-10-29): https://<tienda>.impultienda.ar/mcp, token nunca en markdown; Claude elige los upsells. Sin cuota MCP (2026-12-11): panel por el Chrome de trabajo con manos.py/ojos.py, nunca Claude in Chrome; solo si es optimo, si no esperar. [[decisiones-franco-videos-impultienda-y-ofertas-2026-12-11]] D12
48. Sin pasos manuales si hay via automatica (Franco, 2026-11-04): probar CLI, conector o script antes de pedirle algo a Franco. [[2026-10-31-impultienda-subida-firmada-antes-de-proponer-workarounds]]
56. Landings: solo la estructura ganadora (Franco, 2026-11-12): 8 bloques fijos (promesa+libro, dolores, imagen de oferta, beneficios, carrusel, presentacion con boton unico, garantia 7 dias, bonos), FAQ opcional [[checklist-landing-terminado]]. 3 bonos exactos en oferta nueva/modelada (2026-12-10). [[2026-12-10-landing-con-1-bono-en-vez-de-3]] [[procedimiento-identidad-visual-landing]] [[referencias-landings-ganadoras]]
68. Un solo pixel por tienda de Impultienda (Franco, 2026-11-19): el de la campana publicada, con CAPI. [[2026-11-19-impultienda-un-solo-pixel-por-tienda]]
74. Toda web se ve perfecta en celular (Franco, 2026-11-24): nada cortado en 360-414 px; captura mobile antes de "listo"; precio con {{price}}/{{original_price}}.

## Tambien aplican (viven en otra ficha)
- ver ficha-regla-postcompra: TICKET MINIMO 1,5x
- ver ficha-regla-pasarelas-cobro: CHECKOUT SOLO EMAIL + NOMBRE + APELLIDO; 41. "No pares hasta que este al 100%" se cierra entero
- ver ficha-regla-atencion-clientes: MAILS DE CLIENTES
- ver ficha-regla-investigacion: QUIZ
- ver ficha-regla-ebooks-portadas: CERO INGLES; 73. Sin adornos ni marcas en las esquinas
- ver ficha-regla-oferta-precios: Ofertas nuevas desde 2026-10-29
- ver ficha-regla-bot-escala: Ventas; 29. Corte en break even
- ver ficha-regla-clonar: 70. Clonar/duplicar != lanzar

## Notas de detalle
- [[procedimiento-clarity-por-tienda-y-mejora-diaria]] [[procedimiento-conectar-utmiflow-tienda-impultienda]] [[decisiones-landings-franco-2026-10-31]] [[reglas-armado-campanas-meta]] [[2026-10-13-meta-ads-pixel-de-la-landing-igual-al-de-la-campana]] [[decisiones-franco-videos-impultienda-y-ofertas-2026-12-11]] [[2026-10-31-impultienda-subida-firmada-antes-de-proponer-workarounds]] [[checklist-landing-terminado]] [[2026-12-10-landing-con-1-bono-en-vez-de-3]] [[procedimiento-identidad-visual-landing]] [[referencias-landings-ganadoras]] [[2026-11-19-impultienda-un-solo-pixel-por-tienda]]

- AGREGAR TODAS Y MONEDA UNICA (Franco, 2026-12-12): toda tienda de Impultienda (existentes y toda nueva, clon o modelada) lleva la fila 'Agregar todas' de order bumps PRENDIDA (si el conector no la trae: panel con manos.py en el Chrome de trabajo, regla 46). Congruencia total de moneda: principal, 5 bumps, upsells y downsells con precio FIJO en la moneda local de cada mercado (impultienda_precio_por_pais), para que el cliente pague todo en una sola moneda y nunca le cambie en la postcompra; se verifica con checkout real con IP del pais y captura mobile 360-414 px sin nada cortado antes de dar la tienda por lista. [[ficha-regla-postcompra]]
