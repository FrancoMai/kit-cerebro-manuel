# Propuesta: etapa A de oferta (compliance antes de hooks, cita por necesidad, voz con URL)

Fecha: 2026-11-11
Accion: ADD (leccion nueva) + linea de INDEX nueva. Grep INDEX: lineas 38-39 cubren citas verbatim e invencion, pero ninguna cubre compliance de salud previo a hooks, ni cita-vs-necesidad, ni URL+texto juntos.
Recurrencia: 1 (congruencia-auditor CORREGIR en etapa A). Si se repite 3 veces: checklist dentro de oferta-investigador, no agente nuevo.

## Senal de deteccion
Estas por redactar hooks/angulos de una oferta cuyo nombre-promesa ya nombra organo o condicion de salud y una edad, o por mapear citas del banco de voz a necesidades, o por guardar citas de voz del cliente.

## Causa raiz
La etapa A se redacto en orden lineal (hooks, mapeo, citas) sin resolver antes el plan de compliance ni verificar cada cita contra su necesidad, y las citas se guardaron sin su URL.

## Leccion (ADD)
Archivo: 04-lecciones/2026-11-11-oferta-compliance-antes-de-hooks-y-cita-por-necesidad.md

---
type: leccion
created: 2026-11-11
tags: [ofertas, meta-ads]
status: activa
moc: moc-productos-digitales
validada: 2026-11-11
---
# Compliance antes de hooks; cita que habla de SU necesidad; voz con URL

## Punto clave
- Si el nombre-promesa ya contiene organo/condicion y edad, el plan de compliance (que se puede decir, que no, como se reformula) se escribe y pasa auditor ANTES de redactar hooks que lo repitan. Hooks sobre un plan inexistente se rehacen.
- Al mapear una cita del banco de voz a una necesidad, releer la cita: tiene que hablar de ESA necesidad, no de otra cercana. Cita que no la nombra, se reubica o se descarta.
- En bancos de voz, URL y texto crudo se guardan juntos desde la primera captura; una cita sin URL no se puede validar con verbatim.py y no entra.

## Accion
Orden de etapa A: 1) plan de compliance, 2) hooks, 3) mapeo necesidad-cita con chequeo de cada cita, 4) congruencia-auditor. Caso de origen: oferta de salud de Polonia (2026-11-11).

## Linea de INDEX (ADD)
- **Estas por redactar hooks de una oferta de salud, mapear citas del banco de voz a necesidades, o guardar citas de clientes** → primero plan de compliance si el nombre ya nombra organo/condicion y edad; cada cita debe hablar de SU necesidad; guarda URL y texto crudo juntos. [[2026-11-11-oferta-compliance-antes-de-hooks-y-cita-por-necesidad]]

## Linea de checklist (211 caracteres)
2026-11-11 | oferta-investigador | Compliance antes de hooks si el nombre nombra organo/condicion y edad; cada cita habla de SU necesidad; guarda URL y texto crudo juntos. [[2026-11-11-oferta-compliance-antes-de-hooks-y-cita-por-necesidad]]

## Parche sugerido (no aplicado)
Agente oferta-investigador, seccion del procedimiento de etapa A: agregar al orden "plan de compliance antes de hooks" y, en el paso de voz del cliente, "URL + texto crudo en la misma fila". Conviene fusionar con la regla de verbatim existente (leccion 2026-11-11-cita-solo-de-pagina-validada-no-del-resumen) si Franco prefiere no sumar leccion.

## Fila para registro-pruebas-meta-ads
No aplica (no es prueba de Meta).
