# Propuesta: orden de configurar completo = ejecutar entero, sin compra de prueba

Accion: ADD (leccion nueva) + UPDATE minimo de la linea de checklist/memoria existente "no ofrecer compra de prueba" (no hay leccion en 04-lecciones, solo memoria; INDEX sin match).
Recurrencia: 2da vez (memoria feedback-no-ofrecer-compra-prueba-ni-precios 2026-11-09 + hoy). 3ra = checklist dentro del agente.

## Senal de deteccion
Estas por escribir "recomiendo una compra de prueba", "queres que lo active?" o "falta tu OK" despues de publicar la primera pieza de una orden que cubria varias.

## Causa raiz
Se trato la primera pieza terminada como cierre de la orden y se pidio validacion previa, en vez de ejecutar la orden completa y dejar que Franco revise despues (reglas 12, 28, 41).

## Leccion (archivo propuesto: 04-lecciones/2026-11-11-orden-completa-se-ejecuta-entera-sin-compra-de-prueba.md)
```
---
type: leccion
created: 2026-11-11
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "Franco, 2026-11-11"
---
# Orden de configurar completo: se ejecuta entera, sin compra de prueba
## Punto clave
Si Franco ordena configurar todo (upsells, downsells, postcompra, etc.), se hace TODO y se deja activo; Franco revisa despues y pide ajustes. Nunca frenar a mitad para recomendar compra de prueba ni pedir permiso de activar.
## Que paso
Al publicar el primer HTML de postcompra, Claude se detuvo y sugirio compra de prueba y pedir OK para activar. Franco: "No quiero compra de prueba. Configura todos los upsells como ya te dije; yo reviso y te digo ajustes."
## Accion
1. Lista de piezas de la orden al inicio; terminar todas antes de reportar.
2. Verificar por artefacto: leer el HTML guardado (impultienda_leer_html_postcompra), ramas, precios, botones, embudo activo. Jamas por compra real.
3. Activar lo configurado; el reporte final dice que quedo y que ajustar, sin pedir permiso.
```

## Linea de INDEX (area productos-digitales)
- **Estas por frenar una orden de configurar varias piezas para sugerir compra de prueba o pedir OK de activar** -> ejecuta todo, activa y verifica leyendo el artefacto guardado; Franco revisa despues. [[2026-11-11-orden-completa-se-ejecuta-entera-sin-compra-de-prueba]]

## Linea de checklist (<=220 car.)
2026-11-11 | todos los agentes | Orden de configurar completo: ejecutarla entera y activar; verificar leyendo lo guardado, jamas con compra de prueba ni pidiendo OK a mitad. [[2026-11-11-orden-completa-se-ejecuta-entera-sin-compra-de-prueba]]

## Parche a agentes/skills
postcompra-constructor, seccion de cierre/entrega: agregar "Al terminar la primera pieza, seguir con las restantes de la orden; no recomendar compra de prueba ni pedir permiso de activar; verificar con impultienda_leer_html_postcompra". Sin parche a otros agentes.
