---
propuesta: inventario-literal-subidas-repo-kit
fecha: 2026-11-25
accion: ADD
agente_afectado: chat principal / skill actualizar
recurrencia: 1ra vez (sin strike)
---

## Senal de deteccion
Franco pide "todo lo que subio X" (repo del kit, GitHub) y Claude responde con un resumen agrupado por utilidad ("podrian servirte / dudosos"), o afirma cuantas subidas hubo sin mirar el historial real.

## Causa raiz (una frase)
Claude filtro por criterio propio un inventario que el dueno pidio completo (regla 10) y conto subidas por una ventana de fechas sin verificar commits, ramas ni tags.

## Leccion propuesta (<=1500 caracteres)

```
---
type: leccion
created: 2026-11-25
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
validada: 2026-11-25
---
# Pedido "todo lo que subio X" = inventario literal, completo y con fechas reales

## Punto clave
Si Franco pide ver todo lo que subio alguien (repo del kit), la decision de que sirve es suya (regla 10). Se lista cada archivo/skill/herramienta con su proposito en UNA linea, sin agrupar por utilidad ni opinar. Antes de decir cuantas subidas hubo, se muestran las fechas reales.

## Accion
1. Fechas: git log --all --date=short --format="%h %ad %s" (todas las ramas), git branch -a y git tag. Decir: N dias de subida, N commits, N ramas, tags.
2. Separar lo NUEVO (diff entre lo instalado y el repo) de lo ya instalado; nunca mezclar por ventana de dias.
3. Inventario: git diff --name-status <instalado>..<repo>; una linea por archivo: ruta + para que sirve. Todo, sin recortar.
4. Salida larga (>5k caracteres) a archivo y pasarle la ruta; el chat lleva el conteo y el link.
5. Repo privado: la API publica de GitHub da 404. Clonar con git clone --no-checkout en el scratchpad usando las credenciales de git de la PC.
6. Recomendar al final, aparte, en una linea. Franco decide.

Caso: repo del kit de Lautaro, 3 dias de subida en 30 (28/10, 20/11 con 2 commits, 25/11), 8 commits, 1 rama, sin tags.
```

## Linea de INDEX
- 2026-11-25 | cerebro-ia | Franco pide "todo lo que subio X" o cuantas subidas hubo -> inventario literal archivo por archivo + git log --all/ramas/tags; repo privado: clone --no-checkout, no API | [[2026-11-25-inventario-literal-de-lo-que-subio-un-tercero]]

## Linea de checklist (<=220)
- 2026-11-25 | chat/actualizar | Si piden todo lo que subio un tercero, lista cada archivo en 1 linea sin filtrar; fechas con git log --all, ramas y tags | [[2026-11-25-inventario-literal-de-lo-que-subio-un-tercero]]

## Parche a skill/comando (opcional)
Comando /actualizar (~/.claude/commands/actualizar.md), al final del paso donde se hace git pull: agregar "Si Franco pide ver lo nuevo del kit: inventario literal por archivo (git diff --name-status) + fechas de git log --all; sin resumir ni filtrar." (Mantener tras reinstalar, como CHEQUEO DE RUTA.)

## Accion
ADD (grep de "inventario", "lo que subio", "repo privado" en INDEX/CLAUDE.md: sin match relevante).
