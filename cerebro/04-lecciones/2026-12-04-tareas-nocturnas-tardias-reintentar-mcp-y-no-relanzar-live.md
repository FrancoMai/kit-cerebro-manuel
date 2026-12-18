# Propuesta 2026-12-04: tarea que corre tarde por despertar de la PC falla en MCP; reintentar, y no relanzar a ciegas lo que es live

Accion: UPDATE (robot AOV D50 + regla 75). Recurrencia: 1ra vez (sin strike 3).

## Senal de deteccion
Tarea nocturna con `claude -p` que corre horas tarde (PC dormida, 07:09 en vez de 03:00) y log "MEDICION AOV FALLO" / rc!=0: los conectores MCP aun no estaban conectados. Tarea de migracion sin `--simulacro` = live (crea campanas).

## Causa raiz
`aov_diario.py` llama a `claude -p` una sola vez, sin esperar ni reintentar cuando los MCP todavia no conectaron tras despertar.

## Leccion (propuesta, <=1.500 car.)
---
type: leccion
created: 2026-12-04
tags: [cerebro-ia, aprendizaje]
status: validada
moc: pendiente
---
# Tarea que usa MCP y corre tarde: reintentar tras esperar
## Punto clave
Al despertar la PC, los conectores MCP tardan en conectar; un `claude -p` lanzado en ese momento falla sin dano. Toda tarea automatica con MCP reintenta 3 veces con espera de 2-3 min antes de declarar fallo (regla 75). Una tarea que crea o mueve plata (sin --simulacro) nunca se relanza a mano sin orden: primero leer el log y verificar el artefacto.
## Accion
Parche en `aov_diario.py` (bucle de 3 intentos, sleep 150 s) y mismo patron en cualquier script con `claude -p`.

## Linea de INDEX
- claude -p con MCP falla al correr tarde tras despertar la PC -> reintentar 3x con 2-3 min de espera; tarea live no se relanza sin orden -> [[2026-12-04-tareas-nocturnas-tardias-reintentar-mcp-y-no-relanzar-live]]

## Linea de checklist (<=220)
- 2026-12-04 · aov_diario/scripts con claude -p: reintentar 3 veces con 150 s de espera si falla el MCP; tarea sin --simulacro no se relanza sin orden. [[2026-12-04-tareas-nocturnas-tardias-reintentar-mcp-y-no-relanzar-live]]

## Moldes a cambiar (buscar: aov_diario)
1. ~\herramientas\aov_diario.py, linea ~46-54 (llamada `claude -p` y `print("MEDICION AOV FALLO...")`): envolver en `for intento in range(3):` con `time.sleep(150)` entre intentos; fallo solo tras el 3ro (rc y salida del ultimo).
2. ~\herramientas\upsells-ab-diario.ps1, linea 16-17: tras `aov_diario.py`, si el log contiene "MEDICION AOV FALLO", re-correrlo una vez tras 3 min antes de seguir (tope; luego Telegram).
3. ~\cerebro\02-notas\decisiones-aov-franco-2026-11-23.md, D50 (linea 25): sumar "Si el MCP no conecto (corrida tarde), reintenta 3x con 150 s de espera."
4. Cerebro-Migrar-CP2 (herramientas/migrar-cp2.py, citado en .claude/agents/meta-armador.md linea 28): agregar "Sin --simulacro es LIVE (crea campanas): jamas relanzar sin orden; mirar el log y las campanas creadas primero."
Patron viejo para `propagar-regla.py viejo`: no existe (era omision, no regla contraria).
