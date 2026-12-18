# Propuesta aprendiz: promesa larga = nombre corto en portada (UPDATE)

Senal: nombre o promesa de >~60 caracteres que va entero a la tapa, al producto o al anuncio.
Causa raiz: la regla "nombre = promesa literal" no tenia tope de largo y portada-auditor premia el titulo literal aunque sature la tapa.
Accion: UPDATE (leccion 2026-11-19-nombre-del-producto-es-el-que-dio-franco + linea 57 del INDEX). Recurrencia: 1ra vez de esta causa.

## Leccion (agregar al final de 04-lecciones/2026-11-19-nombre-del-producto-es-el-que-dio-franco.md)
---
(frontmatter existente; sumar tag: portadas)
---
## Punto clave (agregado Franco 2026-11-29)
Promesa de mas de ~60 caracteres: el NOMBRE del producto es un resumen de 3-7 palabras de esa promesa (sin inventar nada que no diga).
Va en titulo de portada, nombre en Impultienda y anuncios. La promesa completa va como subtitulo de portada y H1 de la landing.
Accion: al cerrar la ficha, medir len(promesa); si >60, llenar `nombre_corto` y que todo agente lo use en tapa/producto.
Ejemplo: oferta modelada con nombre=promesa de ~140 caracteres puesta entera en la portada; Franco: "queda muy mal tanto texto".
Si Franco dio un nombre corto propio, manda el suyo.

## Linea de INDEX (reemplaza el final de la linea 57)
...Titulo en otro idioma: retraducir el H1 publicado al espanol y comparar (2026-11-29). Promesa >60 caracteres: nombre corto 3-7 palabras en tapa/producto; promesa completa en subtitulo y H1 (2026-11-29).

## Linea de checklist (<=220)
- 2026-11-29 | investigador, portada-auditor | Promesa >60 caracteres: nombre corto de 3-7 palabras en tapa y producto; promesa entera en subtitulo y H1. [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]]

## Parches exactos (no aplicados)
1. .claude/agents/oferta-investigador.md, linea 38 (ficha-maestra), agregar al final:
   "Si len(promesa) > 60: llenar `nombre_corto` (resumen fiel de 3-7 palabras, sin datos nuevos); portada, nombre de producto y anuncios usan nombre_corto; subtitulo de portada y H1 = promesa completa."
2. portada-auditor.md, linea 52: reemplazar "es el nombre fiel de `nombre_franco`" por "es `nombre_corto` si la ficha lo trae (promesa >60 caracteres), si no `nombre_franco`". Agregar tras punto 2 (linea 16):
   "2b. Titulo de tapa de mas de ~7 palabras = REHACER (usar nombre_corto + promesa en subtitulo)."
   (Hoy la linea 52 rechaza un titulo "acortado": sin este parche el auditor bloquea la regla nueva.)
3. ~/.claude/skills/lanzar-oferta/SKILL.md, linea 129 (NOMBRE Y PROMESA), agregar:
   "Excepcion (Franco 2026-11-29): promesa >60 car. = `nombre_corto` 3-7 palabras en tapa/producto/anuncios; promesa en subtitulo y H1. verificar-ficha.py debe exigir nombre_corto cuando len(promesa)>60."
4. Plantilla _plantillas/ficha-maestra.md: sumar campo `nombre_corto:` (vacio si promesa <=60).
