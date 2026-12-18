---
name: auditoria
description: Auditoria profunda de TODO el cerebro (CLAUDE.md, memoria, skills, agentes, comandos, herramientas, tareas programadas, conectores, propuestas del aprendiz) para encontrar contradicciones, reglas viejas que siguen escritas, cosas que se dicen hechas y no se hacen, y lo que necesita decision de Franco. Usar cuando Franco diga /auditoria, "auditoria", "audita el cerebro", "revisa todo el cerebro", "por que se repiten los errores".
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py cerebro-guardado forma-trabajo --pieza skill-auditoria` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


# /auditoria — auditoria profunda del cerebro

Creada el 2026-12-02 a pedido de Franco ("quiero que esta auditoria la hagamos seguido"). Primer informe: `_staging/auditoria/2026-12-02.md`.

Objetivo: que un error guardado NO vuelva. La causa medida el 2026-12-02: la regla nueva se escribe en CLAUDE.md, pero la vieja sigue viva en un molde (skill, agente, prompt de tarea, ficha, memoria) y ese molde es el que se ejecuta. Y los arreglos que propone el aprendiz quedan en `_staging/aprendiz-propuestas/` sin que nadie los aplique.

## Reglas de la auditoria
- Arreglar en el momento todo lo tecnico y reversible (scripts, prompts de tareas, textos de agentes/notas que contradicen una regla ya decidida por Franco). Respaldo `.respaldo-AAAAMMDD` antes de tocar algo fuera del vault.
- NO decidir por Franco: plata, permisos de gasto ("sin OK"), marca, reestructurar CLAUDE.md, borrar o mover notas (reglas 2, 4, 5, 10). Eso va a la lista "Necesito tu decision".
- Cada regla vieja encontrada se suma como patron a `~/herramientas/reglas-descartadas.py` (REGISTRO), asi el detector la frena para siempre. Mas texto no arregla nada; un chequeo si.
- Verificar por artefacto (regla 9): un log "exit 0" no prueba nada; leer lo que el log dice que hizo.

## Pasos (en este orden)
1. **Detectores mecanicos**: `py -3 ~/herramientas/reglas-descartadas.py` (meta: 0 vivas, salvo HOT.md que se corrige al cerrar), `py -3 ~/herramientas/validar-agentes.py`, `py -3 ~/herramientas/sintesis-cerebro.py`.
2. **Tareas programadas** (PowerShell): `Get-ScheduledTask | ? TaskName -like 'Cerebro*'` con `Get-ScheduledTaskInfo`: hora real de la ultima corrida contra la regla 72 (si corrieron a la manana, la PC no desperto), LastTaskResult distinto de 0, tareas apagadas que siguen citadas como activas.
3. **Logs de las tareas** (`~/herramientas/logs/*.log`, ultimos 3 dias): buscar `cortad|pedazo|no trae el pedido|Necesito esto de vos|Que queres que haga|Recomendacion|arreglar ese programa|nunca se aplico`. Una tarea desatendida que pregunta o recomienda = falla (regla 75). Corregir la causa.
4. **Conectores**: `ads_get_ad_accounts` -> TESTEOS GLOBAL, ESCALA Winners y ESCALA GLOBAL S/O `is_ads_mcp_enabled` (Franco 2026-12-18). Si las 3 dan true, simplificar las GUARDIAS CUENTAS META de los agentes de Meta y de ampliacion-idioma/bidcap-ejecutor.prompt.md. Impultienda: `impultienda_listar_tiendas` responde.
5. **Moldes fuente de verdad contra CLAUDE.md Vigentes**: `02-notas/ficha-lanzamiento-vigente.md`, `payload-dorado-anuncio-meta.md`, procedimientos que citan los agentes, `~/herramientas/*.prompt.md`, skills lanzar/clonar/modelar. Comparar: cuenta Meta, presupuesto, 5+4+4, zona horaria, identidad (Create True Life <ID> / S/O <ID> (Franco 2026-12-18; Good Living Today y Good Life Today nunca mas)), pasarela, checkout, quiz, M1. Lo que difiera: corregir en el mismo lugar y sumar patron al detector.
6. **Propuestas del aprendiz**: listar `_staging/aprendiz-propuestas/` con `status: activa|propuesta` y `Parche exacto`. Las de herramienta/prompt: aplicarlas, probarlas y marcar `status: aplicada-AAAA-MM-DD`. Las que repiten un tema 3+ veces = prioridad 1. Las de regla nueva: pasarlas por auditor-aprendizajes.
7. **Memoria** (`~/.claude/projects/c--Users-franc-cerebro/memory/`): descripciones que contradicen CLAUDE.md -> marcar `REEMPLAZADA` arriba y corregir la linea de MEMORY.md.
8. **Salud del vault**: tamano de CLAUDE.md (bytes), HOT.md con datos vencidos, lecciones por area contra el techo de 8, lecciones sin linea en INDEX, carpetas `_staging/oferta-*` sin destilar de mas de 7 dias.
8b. **Candados mecanicos vivos** (2026-12-02): `py -3 ~/herramientas/reponer-blindaje.py` dice YA; `py -3 ~/herramientas/payload-meta.py vivo --cuenta --dias 7` (anuncios nuevos en ROJO = un camino que no paso por meta_ads.py: encontrarlo y cerrarlo); `logs/propagaciones.jsonl` tiene entradas recientes (si hubo lecciones nuevas en 04-lecciones sin propagacion, el hook de cierre fallo: revisar hook-garantias-agentes.py stop).
9. **Informe** en `_staging/auditoria/<fecha>.md` (plantilla: Arreglado hoy / Necesito tu decision / Sigue roto y por que / Patrones nuevos en el detector) y a Franco en el molde de la regla 66: que paso en frases cortas, cada decision con opciones numeradas y una recomendacion.
10. Cerrar con `APRENDIZAJE:` (regla 53) y sugerir /orden.

## Terminado cuando
Detector en 0 (fuera de HOT), cada tarea programada con su ultima corrida leida, cada falla encontrada esta ARREGLADA o en la lista de decisiones de Franco con el paso exacto, e informe escrito.
