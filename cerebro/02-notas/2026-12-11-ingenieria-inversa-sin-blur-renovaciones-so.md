---
type: nota
created: 2026-12-11
tags: [meta-ads, cerebro-ia]
status: activa
moc: pendiente
source: "yo, sesion 2026-12-11"
---
# Ingenieria inversa: quitar el blur de las renovaciones S/O (2026-12-11)

## Punto clave
El error de fondo no fue el blur: fue dejar vivo lo malo hasta las 00:00 con reemplazos de nombre identico, sin control posterior. Arreglo durable: nombre " - NUEVO dd/mm", control por API tras todo cambio (control-cambio-anuncios.py) y rechazos siempre al vigia. Antes de reportar un faltante de un plan, cruzarlo contra lo ya lanzado en ambas cuentas.

## Recorrido
1. Franco pregunto si el blur era por rechazo de Meta -> se busco el porque en los scripts (blur_hojeo.py): era por CERO INGLES. Bien: responder con la fuente antes de tocar.
2. Rehacer: 69 videos unicos -> 110 reemplazos en PAUSA (106 aprobados, 4 rechazados). Bien: deduplicar videos antes de renderizar.
3. ERROR GRAVE: se aplico la regla 65 (cambio a las 00:00) a algo que Franco pidio corregir YA; los viejos con blur siguieron activos y los nuevos tenian el mismo nombre (Franco no los distinguia). Corregido con cambio inmediato 42/42 + control por API.
4. ERROR: el control murio callado por cuota de Meta (Enfriando 90%) -> envoltura que espera la cuota. Toda verificacion post-cambio debe sobrevivir a la cuota.
5. ERROR: dije que apelaria a mano 4 rechazados cuando el vigia ya los toma -> moldes corregidos.
6. ERROR: marque Japon Tablas como faltante del plan sin mirar que ya corrio en CP CEREBRO 2 (excepcion de Franco) -> propuesta del aprendiz.
7. Cuota de Meta: varias consultas grandes en el mismo chat la agotaron dos veces. Mejor: una consulta por lote (campos anidados) y dejar la verificacion masiva a un script con espera.

## Mejoras para la proxima (calidad, velocidad, tokens)
- "Corregilo" de Franco sobre algo en vivo = cambio inmediato, no a las 00:00 (la 65 es para lanzamientos nuevos, no para corregir un error visible).
- Un solo trabajador de fondo para todo el lote (render + subida + cambio + control); el chat solo reporta.
- Verificar con 1 llamada con campos anidados (campaign{ads{effective_status}}) en vez de una por campana.
- Reportes a Franco: lo que esta vivo AHORA primero.

## Estado final verificado (API 11/12 noche)
- 42 pares cambiados OK; 9 campanas 12/12 y 6 campanas 13/12 ACTIVE con inicio 00:00 AR; Hungria con 5/5 anuncios ACTIVE.
- Tareas Cerebro-Cambio-SinBlur-SO y Cerebro-Control-Cambio-SinBlur en Ready (la primera es idempotente).
- Japon Tablas no se relanza (Franco). Rechazados de RO/IdRO/IT: otro chat.

Relacionado: [[regla-renovacion-creativos-ofertas-escaladas]] [[campanas-gasto-cero-relanzamiento-2026-12-10]]
