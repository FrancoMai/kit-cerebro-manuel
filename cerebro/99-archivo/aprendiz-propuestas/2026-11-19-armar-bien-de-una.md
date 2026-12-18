---
type: propuesta-aprendiz
created: 2026-11-19
accion: UPDATE (INDEX linea 80) + ADD checklist
---
# Propuesta: el trabajador arma bien de una; el auditor es red

Senal: un auditor devuelve CORREGIR al trabajador por un campo que un molde o script podia fijar (ej. meta-armador escribe payload a mano: inicio 09:00, mejoras IA en dof).
Causa raiz: el trabajador arma a mano sin molde generado ni autochequeo propio, y se confia en el auditor/candado para atrapar el error.

## Leccion (2026-11-19-armar-bien-de-una-molde-y-autochequeo)
---
type: leccion
created: 2026-11-19
tags: [cerebro-ia, meta-ads]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-19"
---
## Punto clave
La prevencion vive en el trabajador, no en el auditor. Todo armado repetible sale de un molde generado por script (para Meta: ~/herramientas/payload-meta.py) y pasa un autochequeo propio antes de ir al auditor. El auditor es red de seguridad; si devuelve CORREGIR, el arreglo va al molde/script, no solo a la pieza.
Accion: nunca escribir a mano un payload/ficha con campos fijos; generar con el script, correr el autochequeo, recien despues auditor.

## INDEX (UPDATE linea 80, agregar al final)
"; todo armado repetible sale de molde por script (Meta: payload-meta.py) + autochequeo propio; CORREGIR del auditor = arreglar el molde. [[2026-11-19-armar-bien-de-una-molde-y-autochequeo]]"

## Checklist (ADD, todos los trabajadores)
2026-11-19 | todos los trabajadores (meta-armador primero) | Arma con el molde del script, nunca a mano; corre tu autochequeo antes del auditor; si el auditor corrige, arregla el molde. [[2026-11-19-armar-bien-de-una-molde-y-autochequeo]]

## Parche
meta-armador, seccion de armado: "PROHIBIDO escribir el payload a mano: generarlo con py -3 ~/herramientas/payload-meta.py y correr su autochequeo antes de pasar a meta-auditor."
