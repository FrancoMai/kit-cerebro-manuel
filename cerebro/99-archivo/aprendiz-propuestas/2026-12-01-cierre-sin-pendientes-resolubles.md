# Propuesta aprendiz 2026-12-01: cierre sin pendientes resolubles

Accion: UPDATE (generaliza la leccion 2026-11-30-clon-worker-cierra-avisos-resolubles, INDEX linea 162) + ADD checklist. Recurrencia: 3ra vez de la causa (veredicto 11-28, worker clon 11-30, migracion cuenta 12-01) -> checklist en el agente/skill, no agente nuevo.

Senal: por entregar un reporte final con "pendientes", "a revisar", "a rotar" o "casi completo".
Causa raiz: se cierra copiando la lista de pendientes de memoria sin re-medir cada uno contra el artefacto ni intentar resolverlo.

## Leccion propuesta (04-lecciones/2026-12-01-cierre-final-re-verifica-y-resuelve-pendientes.md)
---
type: leccion
created: 2026-12-01
tags: [cerebro-ia, meta-ads]
status: activa
moc: moc-cerebro-ia
---
# Cierre final: re-verificar y resolver cada pendiente antes de reportar
## Punto clave
Ningun reporte final lleva un pendiente que Claude pueda resolver. Antes de cerrar, cada item se re-mide en el artefacto (auditoria final de la cuenta, estado efectivo de anuncios, candados/DUENO.txt vigentes, borradores = []) y se resuelve o se descarta.
Ejemplo (migracion de cuenta Meta): quedaron como pendientes una campana a medias por borrar, un candado ya liberado sin mirar y tokens "a rotar".
## Accion
1. Listar pendientes. 2. Por cada uno: medir hoy en el artefacto. 3. Resoluble = resolverlo ya. 4. Solo queda lo que es de la cuenta o decision de Franco, con el paso exacto.
Trampas tecnicas: pixel nuevo sin eventos no muestra "Generar token" (capi-token.js falla): mandar 1 evento de prueba/visita a la landing y reintentar. Token de sistema no se lee por consola (lo bloquea el clasificador): usar la variable de entorno dentro del script, nunca imprimirlo.

## Linea de INDEX (reemplaza la 162)
- [cerebro-ia] Por cerrar con "pendientes" -> re-medir cada uno en el artefacto y resolver lo resoluble; a Franco solo lo suyo [[2026-12-01-cierre-final-re-verifica-y-resuelve-pendientes]]

## Linea de checklist
2026-12-01 | todo agente/skill que cierra | Antes del reporte final re-medi cada pendiente en el artefacto y resolvelo; solo queda lo de Franco [[2026-12-01-cierre-final-re-verifica-y-resuelve-pendientes]]

## Parche
skill lanzar-oferta, clonar-oferta y modelar-oferta, paso VEREDICTO-FINAL: agregar al inicio la linea del checklist (paso 1-4 de Accion). Herramienta capi-token.js: si no aparece "Generar token", avisar "pixel sin eventos: disparar PageView y reintentar".
