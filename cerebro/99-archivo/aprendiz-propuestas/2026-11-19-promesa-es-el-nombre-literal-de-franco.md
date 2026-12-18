# Propuesta aprendiz 2026-11-19: promesa = nombre literal que dio Franco

Accion: UPDATE (la regla ya esta en checklist linea 18 y memoria feedback-reglas-oferta-nombre-upsells-pdf; faltaba compuerta que la haga cumplir). Recurrencia: regla ya dada y no aplicada = checklist dentro de cada agente, no agente nuevo.

## Senal de deteccion
H1 de la landing o titulo de portada distinto del nombre dado en "lanza X" (nombre de marca, frase abstracta, "Tutta la Notte in 14 Notti" en vez de la guia pedida).

## Causa raiz
oferta-investigador invento un nombre de marca en vez de partir del nombre de Franco, y los auditores comparaban H1 con portada entre si, nunca con el nombre de la orden.

## Leccion (para 04-lecciones/2026-11-19-nombre-del-producto-es-el-que-dio-franco.md)
---
type: leccion
created: 2026-11-19
tags: [ofertas]
status: activa
moc: moc-productos-digitales
---
# El nombre del producto es el que dio Franco, literal
## Punto clave
Nombre del producto = nombre dado en "lanza X" = H1 de la landing = titulo de la portada = nombre del libro. Objetivo y directo al dolor. Solo se optimiza si queda mas persuasivo sin perder lo concreto (publico, edad, resultado). Prohibido nombre de marca abstracto.
## Accion
1. oferta-investigador: copia el nombre de la orden a ficha.md campo "nombre_franco"; propone variante optimizada solo con motivo, y la ficha usa una sola.
2. Todo auditor compara el H1 y el titulo de portada contra "nombre_franco", no entre si.
Ejemplo: orden "Guia paso a paso para que tu bebe de 0 a 2 anos duerma de corrido sin dejarlo llorar solo"; se publico "Tutta la Notte in 14 Notti" = CORREGIR.

## Linea INDEX (04-lecciones/INDEX.md, area ofertas)
- **Estas por definir nombre, promesa, H1 o titulo de portada** -> [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]] H1 = titulo de portada = nombre de la orden "lanza X" (literal, directo al dolor); nombre de marca abstracto = CORREGIR; optimizar solo si suma persuasion y conserva lo concreto.

## Linea checklist (02-notas/reglas-de-franco-para-agentes.md; reemplaza la linea 18 "Promesa = nombre...")
- 2026-11-19 todos: nombre del producto = nombre dado en "lanza X" = H1 = titulo de portada; prohibido marca abstracta. [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]]

## Compuertas (parche exacto, seccion Checklist/Compuertas de cada agente, linea nueva al final)
- oferta-investigador: "Paso 1: nombre_franco = nombre literal de la orden 'lanza X'. Prohibido inventar marca. Variante optimizada solo si es mas persuasiva y conserva publico, edad y resultado; ficha lleva UNA."
- congruencia-auditor: "Compuerta: ficha.nombre, H1, titulo de portada, titulo del ebook y copy de anuncios coinciden con nombre_franco (o su variante declarada en ficha). Marca abstracta o nombre distinto = CORREGIR."
- landing-auditor: "Compuerta bloque 1: el H1 es el nombre_franco literal, objetivo y directo al dolor; si es abstracto o de marca = CORREGIR."
- portada-auditor: "Compuerta antes y despues: el titulo escrito en la tapa (prompt y miniatura) es el nombre_franco; subtitulo concreto; titulo de marca abstracto = rechazo."

## Fila registro-pruebas: no aplica (no es prueba de Meta).
