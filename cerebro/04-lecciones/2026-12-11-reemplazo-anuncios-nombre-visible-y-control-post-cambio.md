---
type: leccion
created: 2026-12-11
tags: [meta-ads]
status: validada
moc: pendiente
source: "Franco, correccion 2026-12-11 (renovaciones S/O, 110 anuncios sin blur)"
---
# Reemplazo de anuncios: nombre visible, informe con lo prendido AHORA y control post-cambio

## Punto clave
En un reemplazo diferido (regla 65) el nuevo lleva " - NUEVO dd/mm"; nunca dos anuncios con el mismo nombre. La 1ra linea del informe dice que esta prendido AHORA y a que hora es el cambio. Despues del cambio, control-cambio-anuncios.py (sin IA, espera la cuota de Meta) verifica por API cada par (nuevo ACTIVE, viejo DELETED); si falla reintenta y manda telegram --urgente. Control 00:15 = excepcion a la franja 01-04 por orden de Franco 2026-12-11.

## Caso
Renovaciones S/O: 110 anuncios sin blur en PAUSA con el mismo nombre que los viejos con blur; el informe no aclaro que seguian prendidos los viejos y Franco lo vio antes que Claude. Cambio aplicado de inmediato por orden de Franco y verificado 42/42 por API.

## Accion
Todo script de cambio diferido deja su pares.json y llama al control al terminar. Moldes: meta-armador, meta-vigia, meta-auditor, regla-renovacion-creativos-ofertas-escaladas.
- Corregir un error YA visible en vivo (pedido de Franco) = cambio inmediato + control, no esperar las 00:00; la 00:00 es para lanzamientos/renovaciones planificadas. [[2026-12-11-ingenieria-inversa-sin-blur-renovaciones-so]]
