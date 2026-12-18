---
type: leccion
created: 2026-12-11
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-12-11"
---
# Cambio masivo en Impultienda: un trabajador secuencial, no agentes en paralelo

## Punto clave
El conector de Impultienda tiene cupo por minuto compartido y cupo diario. Repartir 95 tiendas en 6 agentes paralelos causo choques (-32005), agoto el cupo diario y dejo el trabajo a medias. Cambio masivo = plan por script (solo lectura) + 1 trabajador secuencial + tarea que retoma al dia siguiente + relectura final.

## Senal
Pedido que toca muchas tiendas de Impultienda a la vez (precios, textos, mercados).

## Que hacer
1. Tabla de cambios calculada por script antes de escribir.
2. Brief con decisiones de borde (A/B: subir A y B igual; ids prohibidos) escritas de entrada.
3. Un trabajador de fondo; al "maximo diario" anota CUPO-DIARIO y la tarea guardian lo retoma (molde herramientas/precios-minimos-guardian.ps1, con CEREBRO_DUENO).
4. Listo solo con VERIFICACION por relectura. Caso: [[ingenieria-inversa-barrido-precios-minimos-2026-12-11]]
