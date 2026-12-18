---
type: leccion
created: 2026-11-28
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-28 (alma gemela RO)"
validada: 2026-11-28
---
# Ebook y portada: sin APROBAR del auditor previo no se genera

## Punto clave
Ninguna imagen de ebook ni portada se genera sin el APROBAR del ebook-auditor-previo / portada-auditor previo. El orquestador lo lanza en el MISMO turno que el constructor; prohibido el "si no respondo, genera igual".

## Que paso
Alma gemela RO: le dije al ebook-constructor "deja piezas.json y avisa; si no respondo, genera igual". No lance el previo a tiempo y genero 41 imagenes sin auditoria previa (salio bien, pero sin el bucle de mejora del previo). La portada tambien se genero antes de su auditor previo.

## Regla
Orquestador: constructor y auditor previo en la misma tanda; el constructor espera el APROBAR antes de gastar. Aplicado en lanzar-oferta y reglas-de-franco-para-agentes. [[ingenieria-inversa-lanzamiento-alma-gemela-ro-2026-11-28]]
