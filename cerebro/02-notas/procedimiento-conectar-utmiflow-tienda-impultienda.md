---
type: nota
created: 2026-11-24
tags: [productos-digitales, meta-ads]
source: "yo, sesion 2026-11-24 (orden de Franco: conectar UTMIFLOW en todas las tiendas y dejarlo como paso obligatorio de toda tienda nueva). Hecho y verificado en vivo en las 27 tiendas activas"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Conectar UTMIFLOW en cada tienda", "UTMIFLOW paso obligatorio"]
---

# Conectar UTMIFLOW en cada tienda de Impultienda (paso obligatorio)

## Punto clave
Toda tienda de Impultienda (nueva, modelada, clon o vieja) lleva UTMIFLOW conectado a la cuenta de su campana (las 3 cuentas (TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O; Franco 2026-12-18); CP CEREBRO, CP CEREBRO 2 y francia deshabilitadas) y la comision cargada, para ver gasto, ROAS y ganancia real dentro de Impultienda. Sin la comision la ganancia sale inflada. Es otro paso que no toca el pixel ni el token CAPI.

## Que es (doc de Impultienda, base de conocimiento, leida en vivo)
- UTMIFLOW = tablero de Meta Ads dentro de Impultienda (Estadisticas, Campanas UTM). NO es Utmify (herramienta externa, otra cuenta). Decision de Franco 2026-11-24: solo UTMIFLOW.
- Pide plan Max o superior (la cuenta esta en prueba gratis de Max; Unlimited desde 2026-12-14 lo incluye).
- Tres tokens distintos que no se reemplazan: CAPI del pixel, Marketing API (UTMIFLOW) y Utmify. UTMIFLOW no usa webhook ni toca el pixel.

## El token (una sola vez, ya hecho)
- Usuario del sistema propio ("Impultienda UTMIFLOW", rol Empleado) + app propia "UTMIFLOW" (solo API de Marketing), con SOLO la cuenta francia asignada. Permisos ads_read + ads_management, expiracion "Nunca". Verificado con debug_token: llega solo a francia.
- Por que no el token ancho del bot (META_TOKEN): trae WhatsApp, Instagram, paginas y business_management. Una app dedicada separa los riesgos: revocarlo no corta al bot.
- Guardado fuera del vault, en la variable de entorno del usuario UTMIFLOW_TOKEN (como META_TOKEN). Jamas en markdown. Para rotarlo: generar uno nuevo del mismo usuario y pegarlo en la misma tarjeta (reemplaza al viejo, sin desconectar).

## Por tienda (el conector NO tiene herramienta para esto: se hace en el panel con el Chrome de trabajo, regla 69)
1. `py -3 ~/herramientas/chrome-trabajo/turnos.py entrar`, `candado --chat ID impultienda-panel`, `pestana --chat ID https://impultienda.ar/dashboard/<subdominio>/configuracion?tab=tracking`.
2. Herramienta lista: `UTMIFLOW_TOKEN=... NODE_PATH=<chrome-trabajo>/node_modules node ~/herramientas/chrome-trabajo/utmiflow-conectar.js <subdominio> ...`. Hace: tarjeta UTMIFLOW, Conectar, "Entiendo, conectar", pega el token, "Conectar cuentas" (espera ~11 s), y despues Estadisticas, Campanas UTM, Comisiones e impuestos: una linea 5,2% (regla 29: pasarela + plan), Guardar. Es idempotente.
3. La comision es POR TIENDA (cada tienda arranca en 0%).
4. Verificar por artefacto: `impultienda_campanas_utm` (periodo ayer) devuelve `meta_ads.disponible: true`, `cuentas: 1`, cuenta "francia". Y `impultienda_configurar_tracking` sin datos sigue mostrando 1 pixel "con token".

## Que se aprendio (trampas)
- "Conectando..." puede durar mas de 7 s: no es error. Verificar por el conector, no por la pantalla.
- Varias tiendas comparten la cuenta francia: Impultienda reparte el gasto de cada campana segun donde cayeron las visitas de los ultimos 30 dias. Con una sola tienda conectada, esa tienda veia todo el gasto. Las ganancias por tienda solo son confiables con todas conectadas (por eso se conectan todas juntas).
- Los anuncios ya llevan utm_id (regla 20), que es lo que permite atar el gasto a cada anuncio; sin eso las ventas quedan "sin atribuir a un anuncio".
- Nunca clics por coordenadas: un clic cayo en el boton de tema oscuro. Usar locators por texto. Nunca capturas completas al chat (regla 51): JPEG chico o leer el texto.
- Tienda nueva por duplicar_tienda: no se asume que copie UTMIFLOW ni la comision; se verifica siempre y se corre la herramienta.

## Donde esta como paso obligatorio
CLAUDE.md (Vigentes), skill lanzar-oferta, skill clonar-oferta y agente landing-constructor: despues de crear o duplicar una tienda y cargar pixel y CAPI, conectar UTMIFLOW y la comision, y verificar. Sin eso la tienda no se da por lista.
