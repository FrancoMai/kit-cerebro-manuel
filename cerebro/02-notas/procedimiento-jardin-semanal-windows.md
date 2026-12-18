---
type: nota
created: 2026-11-07
tags: [cerebro-ia]
status: activa
moc: "moc-cerebro-ia"
source: "yo, sesion 2026-11-07 (jardin semanal en Windows)"
---

# Procedimiento: jardin semanal en Windows

Tarea programada `Cerebro-Jardin-Semanal`, domingos 01:30 (desde 2026-11-19, regla 72). Corre `herramientas\jardin-semanal.ps1`, que ejecuta `_plantillas/jardin.md` con `claude -p`. Log en `herramientas\logs\jardin-semanal.log`.

## Punto clave
El jardin corre solo y se revierte solo: si toca algo fuera de lo permitido, vuelve al snapshot. Lo unico que aplica es el frontmatter (`moc:`), enlaces dentro de `` y lineas agregadas a MOC/INDEX. El cuerpo de las notas no se reescribe.

## Pasos del script
1. **Snapshot:** commitea solo cambios tracked del vault en rutas permitidas. Si hay cambios tracked fuera de esas rutas o un posible secreto, no corre.
2. **Curacion:** el prompt va por entrada estandar (`$prompt | claude -p`). Como argumento, PowerShell corta el texto en el primer salto de linea.
3. **Verificacion por artefacto** (`git diff` contra el snapshot):
   - Borrar notas: rollback.
   - Cuerpo de nota cambiado fuera de el wikilink de enlaces (doble corchete): rollback.
   - Lineas borradas en un MOC o en `04-lecciones/INDEX.md`: rollback.
   - Modificar `01-diario`, `_plantillas`, `99-archivo` o `CLAUDE.md`: rollback.
   - Si hubo rollback, el diff rechazado queda en `herramientas\logs\jardin-rechazado-FECHA.diff` para leerlo.

## Verificacion
- Corrida del 2026-11-07 19:41: 7 commits, solo `moc: pendiente` cambiado por `[[moc-meta-ads]]` y el diagnostico en `JARDIN.md`. Revisado con `git diff`.
- Corridas anteriores con rollback: prompt cortado (sin efecto), cambios de cuerpo fuera de enlaces (revertidos).

## Pendiente
- 5 enlaces rotos reales: decision de Franco (propuestas en `JARDIN.md`).
- Falsos positivos del escaner de enlaces (texto de plantilla, regex): excluirlos.
- Dos tags sin MOC propio (`ofertas`, `cerebro-ia`): propuesta del jardin, requiere confirmacion.

Lecciones: [[2026-11-07-powershell-prompt-por-argumento-se-corta]].
