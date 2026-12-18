---
type: nota
created: 2026-11-29
tags: [cerebro-ia, finanzas]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-29 (Franco pidio instalar El Globo, paquete regalado)"
---
# El Globo: tablero en vivo de todas las tiendas + Meta

## Punto clave
Tablero local de solo lectura: gente en landing y checkout ahora, ventas, upsells, facturacion, gasto Meta, ganancia y ROAS por pais y tienda. Cero tokens (Python + navegador). Se abre con el acceso directo "El Globo" del escritorio. Tiendas nuevas entran solas (cada 1 h) y campanas nuevas tambien (lee el gasto por cuenta, cada 4 min).

## Como esta instalado
- App: `~/herramientas/globo` (abrir-globo.cmd, probar-globo.cmd); skill `/globo` en `~/.claude/skills/globo`.
- Lector de Impultienda = EDGE con perfil propio `~/.globo/edge`, puerto 9444. No es el Chrome de trabajo 9333: la regla 69 queda intacta (la regla existe porque los chats se pisaban en el mismo Chrome, no porque dos navegadores no anden).
- Usar el Chrome de trabajo NO conviene: el globo recarga la pestana de Impultienda al renovar la sesion y `barrer` le cerraria la pestana sin dueno.
- Token de Meta: reusa `META_TOKEN` via los .cmd (GLOBO_META_TOKEN). Nunca a archivo.
- config.json: zona Europe/Paris (dia de la cuenta francia), pais_casa AR, pasarela "otra" = Impul Pay 2,5 %.
- Sin arranque automatico: la regla 72 pide decision de Franco.

## Arreglos aplicados al paquete original
- Impultienda ahora rechaza leer directo de Supabase (PT401 gateway_required): la base es `https://<tienda>.impultienda.ar/rest/v1/`.
- Reloj de arriba: muestra la sigla del huso (Paris = CET/CEST), no el pais AR (Franco 2026-11-29). Nombre de uso: "el globo".
- Edge con perfil nuevo se traba en el dialogo de sincronizar: flags `--disable-sync` y `--disable-features=msImplicitSignin,...`.

## Verificado
2026-11-29: 44 ventas + 5 upsells del dia en el globo = impultienda_resumen_cuenta. Meta ve 8 cuentas, token sin vencimiento.
