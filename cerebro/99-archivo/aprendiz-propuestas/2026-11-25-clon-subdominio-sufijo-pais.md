Senal: duplicar_tienda da "subdominio ya en uso" en un clon a un idioma hermano.
Causa raiz: el prompt del orquestador dio un subdominio sin sufijo de pais y nadie miro antes si estaba libre.
Accion: UPDATE (agente clon-tienda, paso 2) + ADD leccion. Recurrencia: 1ra vez.

## Leccion propuesta: 04-lecciones/2026-11-25-clon-subdominio-con-sufijo-de-pais.md
---
type: leccion
created: 2026-11-25
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Clon: subdominio con sufijo de pais y chequeo previo

## Punto clave
En idiomas hermanos (NO/DA/SV, ES/PT) el nombre traducido coincide y el subdominio choca con otro clon.
El subdominio de todo clon lleva sufijo de pais desde el inicio (ej. -no, -dk) y se chequea libre antes de duplicar.

Accion: antes de impultienda_duplicar_tienda, correr impultienda_listar_tiendas y confirmar que el subdominio no exista.
Ejemplo: clon a Noruega pidio "skjultvisdom", ya tomado por el clon a Dinamarca (otro chat).

## Linea de INDEX
- duplicar_tienda "subdominio ya en uso" en clon -> subdominio con sufijo de pais + listar_tiendas antes [[2026-11-25-clon-subdominio-con-sufijo-de-pais]]

## Linea de checklist (2026-11-25, clon-tienda)
Subdominio de clon siempre con sufijo de pais (-no, -dk); antes de duplicar_tienda, listar_tiendas y confirmar libre. [[2026-11-25-clon-subdominio-con-sufijo-de-pais]]

## Parche exacto
Agente clon-tienda, paso 2 (linea 19): cambiar "dominio/subdominio del pais" por
"subdominio = nombre traducido + sufijo de pais (-no, -dk), chequeado libre con impultienda_listar_tiendas antes de duplicar".
Skill clonar-oferta: el orquestador pasa el subdominio ya con sufijo.
