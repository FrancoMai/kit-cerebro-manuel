# Propuesta aprendiz 2026-11-26: Clarity obligatorio en el alta de tienda

Accion: ADD (grep clarity en INDEX, checklist, CLAUDE.md: sin leccion previa; solo la nota de procedimiento y el parche ya aplicado). Recurrencia: 1ra vez como leccion; la causa (paso solo en nota) ya se vio con pixel/UTM/zona horaria, se acerca al 3er strike: checklist dentro de los agentes, no agente nuevo.

## Senal de deteccion
Franco: "porque no pusiste clarity en suecia? debe ir en todas las tiendas". El analisis diario dijo "FALTA CLARITY" en una tienda que si tenia proyecto cargado.

## Causa raiz
El paso Clarity vivia solo en una nota; los agentes que crean o duplican tiendas no lo tenian, y duplicar copia el ID de tracking del original.

## Leccion (archivo: 04-lecciones/2026-11-26-paso-obligatorio-por-tienda-vive-en-el-agente-que-la-crea.md)
```
---
type: leccion
created: 2026-11-26
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
---
# Todo paso obligatorio por tienda vive en el agente que la crea
## Punto clave
Un paso obligatorio escrito solo en una nota no se ejecuta: el agente que crea o duplica la tienda no la lee. Y duplicar copia los IDs de tracking del original, que mezclan datos.
## Accion
1. Todo paso obligatorio por tienda (tracking, analitica, pasarela, zona horaria) va como linea numerada en clon-tienda, landing-constructor y clonar-oferta, no solo en una nota.
2. Al duplicar una tienda, reemplazar todo ID copiado (clarity, pixel, token) por uno propio de la tienda nueva.
3. Cierre de alta: contar tiendas vivas contra tiendas dadas de alta en el recolector; deben coincidir (32/32).
4. "FALTA X" en un analisis: verificar en la tienda real antes de creer, puede ser alta incompleta y no ausencia.
Caso: una tienda tenia Clarity en la landing pero sin token ni alta en tiendas.json; otra heredo el ID del original.
```

## Linea de INDEX
- **Estas por crear o duplicar una tienda (Impultienda)** -> [Un paso obligatorio solo en una nota no se corre] ponelo como linea en el agente que crea la tienda y reemplaza todo ID de tracking copiado. [[2026-11-26-paso-obligatorio-por-tienda-vive-en-el-agente-que-la-crea]]

## Linea de checklist (len 213)
- 2026-11-26 | clon-tienda, landing-constructor | Paso obligatorio por tienda va en el agente; al duplicar, cambia IDs de tracking copiados. [[2026-11-26-paso-obligatorio-por-tienda-vive-en-el-agente-que-la-crea]]

## Parches de agentes
Ya aplicados (clon-tienda paso 5b, landing-constructor, CLAUDE.md linea CLARITY, clarity-analista). Falta: .claude/skills/clonar-oferta/SKILL.md, paso de tienda: agregar "Clarity propio por tienda: alta_clarity.py <nombre> <store_id> <sub>; no heredar clarityId" (grep no lo encontro ahi). Pedido de tarea automatica (clarity-analista: nuevas y ROAS<=1,80, cambios de landing solo por datos Clarity): va en franja 01:00-04:00 AR, hora libre sugerida 04:00 (regla 72; 03:30 es Analista), Franco decide.
