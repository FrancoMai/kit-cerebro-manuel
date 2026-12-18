# Propuesta aprendiz 2026-11-27: consultas a Meta en tanda disparan freno code 17

Accion: ADD (grep "code 17", "delivery_estimate", "rate limit" en INDEX y agentes: 0 matches)
Recurrencia: 1ra vez. Sin parche de agente.
Nota: la correccion de Franco sobre exclusion/disparo/pais extra ya vive en 02-notas/regla-ampliacion-de-idioma.md y CLAUDE.md = NOOP para esa parte.

## Senal de deteccion
Estas por medir tamanos de publico (delivery_estimate) o hacer muchas consultas seguidas a Meta.

## Causa raiz
Se lanzaron 75 consultas de publico seguidas sin cache ni pausa, y Meta freno la cuenta 30 min (code 17).

## Leccion propuesta (04-lecciones/2026-11-27-meta-consultas-en-tanda-una-sola-tanda-corta-con-cache.md)
---
type: leccion
created: 2026-11-27
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Consultas a Meta en tanda: una sola tanda corta y con cache

## Punto clave
Medir muchos publicos seguidos (75 delivery_estimate) disparo el freno de Meta code 17 por 30 min.
Antes de consultar, guardar en cache por idioma/pais y pedir solo lo que falta, en una tanda corta.

## Accion
1. Antes de medir: leer el cache (archivo en _staging de la tarea) y no repetir lo ya medido.
2. Tanda unica de maximo ~15-20 consultas, con pausa entre llamadas; agrupar paises por idioma.
3. Si sale code 17: parar, no reintentar, esperar 30 min y seguir con otra tarea.
Ejemplo: campana de ampliacion de idioma, 2026-11-27.

## Linea de INDEX (area meta-ads)
- Vas a medir publicos o consultar Meta en tanda -> una sola tanda corta (<=20), cache por idioma, code 17 = parar 30 min [[2026-11-27-meta-consultas-en-tanda-una-sola-tanda-corta-con-cache]]

## Linea de checklist
- 2026-11-27 | meta-armador | Consultas a Meta en tanda: cache por idioma y una sola tanda de <=20; si da code 17, parar 30 min sin reintentar. [[2026-11-27-meta-consultas-en-tanda-una-sola-tanda-corta-con-cache]]
