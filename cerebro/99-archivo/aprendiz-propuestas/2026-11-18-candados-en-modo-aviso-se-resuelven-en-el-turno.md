## Senal de deteccion
Un hook (hook-garantias-agentes.py, hook-armado-meta.py) frena una publicacion o Claude cierra el turno "esperando a Franco" por un candado.

## Causa raiz
Los candados bloqueaban con datos leidos mal (orden-lanzar.json con el ultimo prompt "lanz" sin oferta; id de cuenta tomado como id de entidad) y el bloqueo se trataba como fin del turno.

## Recurrencia
3ra falla del mismo hook por leer mal su contexto (2026-11-09, 2026-11-14, 2026-11-18) = 3 strikes: checklist en el hook, no agente nuevo.

## Leccion propuesta: 04-lecciones/2026-11-18-candados-en-modo-aviso-se-resuelven-en-el-turno.md
---
type: leccion
created: 2026-11-18
tags: [cerebro-ia, meta-ads]
status: activa
moc: moc-cerebro-ia
source: "Franco, sesion 2026-11-18"
---
# Los candados avisan, no frenan: el aviso se resuelve en el mismo turno

## Punto clave
Los hooks de garantia (modo pre-meta) quedan en AVISO. Un aviso no es un freno ni motivo para esperar a Franco: se resuelve en el mismo turno corriendo los auditores que falten. Ejemplo: una publicacion se freno porque el hook leyo una orden "lanz" sin oferta y tomo el id de cuenta como id de anuncio.

## Accion
1. Ante un aviso de candado: leer que auditor falta, correrlo y seguir.
2. Si el aviso apunta a otra oferta o entidad: es lectura mala del hook; arreglar el hook (ignorar claves "account", exigir nombre de oferta en la orden) y seguir.
3. Probar todo hook nuevo con un caso real antes de dejarlo activo.
4. Nunca cerrar el turno esperando a Franco por un candado (regla 67).

## Linea de INDEX (UPDATE de la linea 77, reemplaza)
- **Un hook marca correccion con un handback, bloquea pese al auditor, apunta a otra oferta/entidad o deja el turno esperando** → [[2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco]] [[2026-11-14-hook-lee-veredicto-del-handback-del-agente]] [[2026-11-18-candados-en-modo-aviso-se-resuelven-en-el-turno]]: candados en AVISO; resolver en el turno corriendo los auditores que faltan; probar el hook con un caso real.

## Linea de checklist (ADD, 213 car.)
2026-11-18 | orquestador y hooks | Trata todo candado como AVISO: corre en el mismo turno los auditores que falten y segui; si apunta a otra entidad, arregla el hook; nunca cierres esperando. [[2026-11-18-candados-en-modo-aviso-se-resuelven-en-el-turno]]

## Parche (no aplicado)
- ~/.claude/hooks/hook-garantias-agentes.py, modo pre-meta: devolver aviso (exit 0 + mensaje) en vez de bloquear; tomar la oferta de orden-lanzar.json solo si el prompt trae nombre de oferta.
- hook-armado-meta.py: ignorar claves con "account" (ya aplicado).

## Accion
UPDATE (INDEX linea 77) + ADD (checklist + leccion).
