# Propuesta aprendiz 2026-11-30: el bot de Markets arranca leyendo el CORREGIR pendiente

Accion: UPDATE (no ADD) de [[2026-11-27-bot-markets-aplica-corregir-del-auditor]] (propuesta previa) + parche al bot. Recurrencia: 3ra vez de la misma causa (11-27 CORREGIR repetido, 11-30 bono no redondo, 11-30 vuelta 2) = checklist dentro del bot, no agente nuevo.

Senal de deteccion: corrida programada de Markets-Auto dice "sin cambios" mientras logs/markets-auditor-ultimo.md del mismo dia sigue en CORREGIR.

Causa raiz: la vuelta 1 de cada corrida usa solo el prompt base (markets-auto.ps1 linea 44 `$p = $promptBot`); la LISTA PARA EL BOT de la corrida anterior nunca entra, y el conteo da OK porque el mercado ya tiene precios (14) aunque los bonos no tengan valor_mostrado redondo.

## Parche exacto (no aplicado)
1. `~\herramientas\markets-auto.ps1`, antes del `for` (linea ~39): si existe $repAud, es de hoy ($hoy en el texto) y no dice `VEREDICTO: APROBAR`, cargar `$fallas` desde 'LISTA PARA EL BOT' y en la vuelta 1 usar `$promptBot + "CORRECCIONES PENDIENTES DE LA CORRIDA ANTERIOR:" + $fallas`.
2. `markets-auto.prompt.md` linea 24: el conteo de bonos vale solo si cada bono tiene valor_mostrado redondo cargado; mercado con bono convertido = pendiente aunque tenga precios fijos.
3. Linea 37: prohibido escribir "sin cambios" si el auditor de hoy quedo en CORREGIR; poner "pendiente CORREGIR: <items>".

## Leccion (UPDATE de la del 11-27, seccion Accion, sumar)
3. Cada corrida nueva arranca leyendo el CORREGIR que dejo la anterior; "sin cambios" con CORREGIR abierto = falla del bot.
4. Bono = valor_mostrado fijo redondo al crear mercado; el total de precios fijos no prueba que los bonos esten bien.
Caso (ejemplo): bonos en mercados XPF y NOK siguieron convertidos tras la corrida de las 14:00.

## Linea INDEX (UPDATE de la linea de la leccion 11-27)
- **El bot de Markets dice "sin cambios" o el auditor repite CORREGIR** -> la corrida arranca con la LISTA del auditor de hoy; bonos con valor_mostrado redondo. [[2026-11-27-bot-markets-aplica-corregir-del-auditor]]

## Linea checklist (2026-11-30, markets-auto)
- 2026-11-30 markets-auto: Arranca cada corrida cargando la LISTA CORREGIR del auditor de hoy y carga valor_mostrado redondo a cada bono; nunca "sin cambios" con CORREGIR abierto. [[2026-11-27-bot-markets-aplica-corregir-del-auditor]]
