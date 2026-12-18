# Propuesta 2026-11-26: parametro definido por Franco no se reabre

Accion: ADD (1 leccion, 1 linea INDEX, 1 linea checklist). Recurrencia: primera vez para esta causa (no 3 strikes). Los 4 errores tecnicos ya estan en [[procedimiento-armar-bidcap-copia-campana]]: NOOP para ellos.

## Senal de deteccion
Por escribir "pendiente / inconsistente / sin resolver" sobre un valor del bot o de una campana que Franco o Luca fijaron (puja, umbral, presupuesto), o por decir "arreglado" sin verificar.

## Causa raiz
Claude trato como error un parametro que es decision del dueno, comparandolo con un dato medido, en vez de ejecutar lo pedido.

## Leccion (archivo: 04-lecciones/2026-11-26-parametro-definido-por-franco-no-se-reabre.md)
```
---
type: leccion
created: 2026-11-26
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Un parametro que Franco definio no se cuestiona ni se lista como pendiente

## Punto clave
Puja, umbrales y presupuestos del bot o de una campana los decide Franco (o el metodo de Luca). Compararlos con un dato medido (ej. costo por venta real mayor que la puja) no los vuelve error. Franco dijo: "esta perfecto asi, dejalo asi".

## Accion
- Hacer lo pedido con el valor dado; no marcarlo "pendiente" ni "inconsistente".
- Si hay duda real: UNA linea de advertencia junto al entregable, no aplicada ni en la lista de pendientes (regla 10).
- No decir "arreglado" antes de verificar el artefacto en vivo (regla 9).
- Al armar una copia en Meta: leer los valores del borrador antes de editar; no dar presupuesto a campana de presupuesto por conjunto (se vuelve CBO); editar primero y previsualizar el discard despues (el token caduca). Detalle: [[procedimiento-armar-bidcap-copia-campana]].
```

## Linea de INDEX
- [meta-ads] Vas a marcar "pendiente" un valor que Franco fijo (puja, umbral) -> no se reabre: usalo tal cual; duda = 1 linea de aviso. [[2026-11-26-parametro-definido-por-franco-no-se-reabre]]

## Linea de checklist (<=220)
- 2026-11-26 | todos | Parametro fijado por Franco: no se cuestiona ni se lista pendiente; duda = 1 linea de aviso. [[2026-11-26-parametro-definido-por-franco-no-se-reabre]]

## Parche de agente
Ninguno (no cambia el procedimiento de un agente o skill).
