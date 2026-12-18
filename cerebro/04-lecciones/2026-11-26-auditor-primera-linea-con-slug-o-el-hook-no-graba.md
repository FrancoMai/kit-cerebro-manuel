---
type: leccion
created: 2026-11-26
tags: [cerebro-ia, productos-digitales]
status: activa
recurrencias: 1
validada: 2026-11-26
moc: moc-cerebro-ia
---

# El APROBAR de un auditor solo vale si su primera linea nombra el slug de la oferta

## Punto clave
El hook de garantias graba el APROBAR solo si el texto del auditor nombra la carpeta de la oferta (o si hay una orden "lanza <slug>"). Con "modela y lanza en Rumania la oferta ..." no la encontro: 5 auditores aprobados no contaron y hubo que relanzarlos.

## Qué pasó
En Tarot RO (2026-11-26) chequeo-lanzamiento.py dio 7 fallas "SIN APROBAR" con todas las piezas ya aprobadas. Solo la portada estaba grabada en _staging/_gates/.

## Por qué pasó
hook-garantias-agentes.py busca la oferta con oferta_en(): primero en los 1500 caracteres del auditor y, si no, en la orden de Franco. Los auditores escribieron "APROBAR oferta-tarot-incepatori-ro" o no nombraron la oferta, y la orden de Franco no contenia el slug.

## Cómo evitar
Todo prompt de auditor termina con: "Tu PRIMERA linea: APROBAR <slug> o CORREGIR <slug>; cita rutas/ids como evidencia". Correr chequeo-lanzamiento.py despues de cada auditor, no al final. Ya esta en lanzar-oferta (LECCIONES TAROT RO, punto 1).

## Señal de detección
Estás por lanzar un auditor de una oferta nueva, modelada o clon → detente: el prompt tiene que exigir la primera linea con el slug exacto de la carpeta de _staging.
