# Propuesta aprendiz: imagen de bloque de landing siempre centrada (ADD)

Senal: imagen de landing con width<100% (portada en oferta/presentacion, hero, bonos) se ve corrida a la izquierda en PC o celular.
Causa raiz: el constructor centra con text-align:center del contenedor, pero Impultienda pone img como block y eso no la centra.

## Leccion propuesta: 04-lecciones/2026-11-21-landing-imagen-centrada-margin-auto.md
---
type: leccion
created: 2026-11-21
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
---
# Landing: toda imagen de bloque con margin auto

## Punto clave
En Impultienda las img son display:block; text-align:center no las centra. Toda img de bloque con width<100%
lleva display:block;margin-left:auto;margin-right:auto. Ejemplo: portada del bloque .offer corrida a la izquierda (2026-11-21).

## Accion
- Constructor: escribir la regla en cada img de hero, oferta/presentacion y bonos.
- Auditor: grep del CSS; img con width<100% sin margin auto = CORREGIR; mirar centrado en celular y PC.
- Arreglo en vivo: guardar_html con reemplazos y verificar con curl.

## Linea de INDEX (productos-digitales)
- Imagen de landing corrida a la izquierda -> img de bloque con display:block;margin-left:auto;margin-right:auto [[2026-11-21-landing-imagen-centrada-margin-auto]]

## Checklist (landing-constructor)
- 2026-11-21 landing-constructor: toda img de bloque (hero, oferta, bonos) con width<100% lleva display:block;margin-left:auto;margin-right:auto. [[2026-11-21-landing-imagen-centrada-margin-auto]]

## Checklist (landing-auditor)
- 2026-11-21 landing-auditor: grep del CSS: img con width<100% sin margin auto = CORREGIR; revisar centrado en vista celular y PC. [[2026-11-21-landing-imagen-centrada-margin-auto]]

Accion: ADD (grep "centr|margin auto" sin match en INDEX, agentes ni checklist-landing-terminado). Recurrencia: 1ra vez.
