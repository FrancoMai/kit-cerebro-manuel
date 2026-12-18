# Propuesta aprendiz 2026-11-30: lo prometido tiene que existir (landing y respuesta al cliente)
Accion: ADD (2 reglas; grep "no existe/prometid/bono/regalo" en INDEX, triage, auditores: sin match). Sin recurrencia (1ra vez cada una).

## A) atencion-triage (redactor)
Senal: el borrador dice "te lo enviamos" de una pieza (bono, tomo, regalo) que no esta cargada en la tienda.
Causa raiz: el redactor no verifica que el entregable exista antes de prometer el envio.
Leccion (04-lecciones/2026-11-30-atencion-no-prometer-envio-de-lo-que-no-existe.md):
---
type: leccion
created: 2026-11-30
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Atencion: no prometer envio de lo que no existe
## Punto clave
Antes de escribir "te lo enviamos", confirmar en la tienda que el entregable existe en el idioma del cliente. Si no existe, se responde como pedido anotado ("lo anotamos y te avisamos cuando este disponible"), nunca como envio prometido.
Accion: atencion-triage chequea entregables reales; atencion-auditor marca CORREGIR toda promesa de envio sin entregable cargado.
Ejemplo: tomos III-IV en rumano y regalos del clon Serbia (2026-11-30), corregido por el auditor.
Linea INDEX: - [Estas por prometer a un cliente que le envias una pieza] verifica que el entregable exista en la tienda; si no, "pedido anotado", nunca "te lo enviamos". [[2026-11-30-atencion-no-prometer-envio-de-lo-que-no-existe]]
Checklist (2026-11-30, atencion-triage + atencion-auditor): Antes de "te lo enviamos", verifica que el entregable exista en la tienda e idioma; si no existe, responde como pedido anotado.
Parche: atencion-triage.md, seccion de redaccion del borrador: agregar la linea de checklist. atencion-auditor.md, lista de chequeos: "promesa de envio sin entregable real = CORREGIR".

## B) clonar-oferta / clon-auditor
Senal: la landing del clon promete regalos/bonos y la tienda tiene 0 bonos cargados (o no existen en el idioma).
Causa raiz: el clon copia el texto de la landing original pero no se verifica que cada regalo prometido tenga entregable real en la tienda nueva.
Leccion (04-lecciones/2026-11-30-clon-cada-regalo-de-la-landing-con-entregable-real.md):
---
type: leccion
created: 2026-11-30
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Clon: cada regalo de la landing con entregable real
## Punto clave
Todo regalo o bono que la landing nombra tiene que estar cargado como entregable en esa tienda y en el idioma del mercado. Prometido sin entregable = el cliente reclama.
Accion: clon-auditor lista los regalos que nombra la landing y los cruza 1 a 1 con los bonos/entregables de la tienda; si falta uno, CORREGIR a clon-tienda (cargar el entregable traducido, o quitar el bloque si el original no lo tiene vivo).
Ejemplo: clon Serbia prometia 2 regalos heredados del original y la tienda tenia 0 bonos; reclamo de un cliente (2026-11-30).
Linea INDEX: - [Estas auditando un clon o una landing con regalos/bonos] cruza cada regalo nombrado con un entregable cargado en la tienda e idioma; faltante = CORREGIR. [[2026-11-30-clon-cada-regalo-de-la-landing-con-entregable-real]]
Checklist (2026-11-30, clon-auditor + landing-auditor): Cruza cada regalo o bono nombrado en la landing con un entregable cargado en la tienda, en su idioma; si falta uno, CORREGIR.
Parche: clon-auditor.md, despues del bloque "IMAGEN CLONADA = IDENTICA": agregar la linea de checklist. Opcional igual en landing-auditor.md (ofertas nuevas).

APRENDIZAJE: lo que se promete (landing o mail) tiene que existir como entregable antes de prometerlo.
