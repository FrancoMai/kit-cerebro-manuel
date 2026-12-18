# Propuesta aprendiz 2026-11-29: veredicto de oferta modelada cita la fuente
Accion: UPDATE (leccion 2026-11-28-veredicto-final-a-franco-al-cerrar-lanzamiento + INDEX linea 51 + modelar-oferta SKILL). Recurrencia: 1ra.

Senal: Franco pregunta tras lanzar "se modelo de verdad del competidor que di?".
Causa raiz: el VEREDICTO-FINAL de modelar-oferta no exige nombrar ni verificar la fuente modelada, asi Franco no puede confiar (mas tras un cruce de carpetas).

## Agregado a la leccion (Punto clave)
En ofertas modeladas, el VEREDICTO-FINAL y el mensaje a Franco dicen "modelada de <competidor> (page id X)", con X verificado por grep en modelo.md y brief-franco.md de la carpeta del candado. Si no coincide, NO LANZADA. Ejemplo: competidor de nicho bebe, page id citado en modelo.md, reporte lo omitio.

## Parche
modelar-oferta/SKILL.md linea 65: `VEREDICTO-FINAL: LANZADA | modelada de <competidor> (page id X, grep modelo.md OK)`; linea 66: el mensaje a Franco agrega esa misma fuente.

## Linea INDEX (UPDATE de la linea 51, agregar al final)
 Modelada: sumar "modelada de <competidor> (page id X)" verificado con grep en modelo.md.

## Linea checklist (<=220)
2026-11-29 | modelar-oferta | En oferta modelada, veredicto y mensaje a Franco dicen "modelada de <competidor> (page id X)", verificado con grep en modelo.md. [[2026-11-28-veredicto-final-a-franco-al-cerrar-lanzamiento]]
