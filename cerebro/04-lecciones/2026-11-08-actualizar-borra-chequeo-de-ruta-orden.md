---
type: leccion
created: 2026-11-08
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-08
moc: "moc-cerebro-ia"
---

# /actualizar borra el CHEQUEO DE RUTA de /orden

## Qué pasó

Al correr /actualizar, el instalador reemplazo `~/.claude/commands/orden.md` y el bloque CHEQUEO DE RUTA (regla 36) desaparecio. Lo detecto la revision de /actualizar, no el instalador.

## Por qué pasó

El kit trae su propia version de `orden.md`, sin el chequeo que Franco agrego en el cerebro. Cada actualizacion la pisa.

## Qué hacer

Despues de cada /actualizar: `grep -c "CHEQUEO DE RUTA" ~/.claude/commands/orden.md`. Si da 0, volver a agregar el bloque antes de la linea "Ejecuta el comando /orden descrito en CLAUDE.md:". Esto ya esta en CLAUDE.md (regla 36 y /actualizar).

## Punto clave

El kit pisa las mejoras locales de `orden.md`. Verificar el CHEQUEO DE RUTA por archivo despues de cada actualizacion.
