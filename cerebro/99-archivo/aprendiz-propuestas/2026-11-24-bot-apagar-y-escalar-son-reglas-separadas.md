# Propuesta aprendiz 2026-11-24: apagar y escalar son reglas separadas

Accion: UPDATE de [[2026-11-21-apagar-por-no-ganar-no-es-apagar-por-no-vender]] (INDEX linea 105, misma area: reglas automaticas del bot). No ADD.
Recurrencia: 2da vez de la causa "mezclar condiciones de reglas del bot" (1ra: 2026-11-21 plazos de apagado). Al 3er strike: checklist dentro de luca_bot.py (encabezado) y skill lanzar-oferta.

Senal: estas por explicar o cambiar reglas del bot de escala/apagado.
Causa raiz: se leyo el bot como una sola cadena de umbrales y la espera de 60 USD del apagado se aplico tambien a la escala.

## Texto a agregar en la leccion (seccion nueva)
---
(frontmatter existente; agregar a updated: 2026-11-24)
---
## Punto clave (agregado 2026-11-24)
APAGAR y ESCALAR son dos reglas independientes. Nunca condicionar la escala a los umbrales del apagado.
- APAGAR: minimo 48 h y 40 USD invertidos; sin ventas se apaga; con 1+ venta sigue hasta minimo 48 h y 60 USD.
- ESCALAR: ultimos 3 dias cerrados (o menos) con 5+ ventas; ROAS>=4 x2; ROAS>=2 +20%. No espera 60 USD ni 4 dias.
Accion: al explicar o tocar el bot, escribir las dos reglas por separado y verificar en el codigo que el bloque de escala se evalua ANTES (o aparte) de la espera de 60 USD. Caso: Claude dijo que no escalaba "por esperar 60 USD y 4 dias" (Franco corrigio; ya arreglado en luca_bot.py).

## Linea de INDEX (reemplaza la 105)
- [meta-ads] Explicas o cambias reglas del bot apagado/escala -> son separadas: escalar (3 dias, 5+ ventas) no espera 48h/40/60 USD; simulacro antes de vivo [[2026-11-21-apagar-por-no-ganar-no-es-apagar-por-no-vender]]

## Linea de checklist
- 2026-11-24 | luca_bot | Trata APAGAR y ESCALAR como reglas separadas; la escala nunca espera umbrales de apagado (48 h, 40/60 USD). [[2026-11-21-apagar-por-no-ganar-no-es-apagar-por-no-vender]]

## Parche (no aplicado)
CLAUDE.md regla 45 todavia dice "ESCALA +20% cada 3 dias (ROAS>=2, 3+ compras), x2 con ROAS>=7": desactualizado vs regla real (5+ ventas, ROAS>=4 x2). Propuesta: reemplazar por "ESCALA (independiente del apagado): ultimos 3 dias con 5+ ventas; ROAS>=4 x2; ROAS>=2 +20%".
