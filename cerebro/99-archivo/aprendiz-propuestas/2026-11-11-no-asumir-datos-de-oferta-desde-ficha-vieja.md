---
type: propuesta-aprendiz
created: 2026-11-11
status: propuesta
---
# Propuesta: no asumir datos de la oferta desde una ficha vieja

**Senal:** el orquestador/agente escribe "sin garantia", "ninguna" u otro atributo de la oferta que nadie le confirmo, copiado de una ficha anterior o de un hueco en la ficha.
**Causa raiz:** se lleno un campo de la oferta por inercia (ficha/plantilla vieja) en vez de leer la regla vigente de Franco o preguntar.
**Accion:** ADD (primera vez; no hay linea previa en INDEX). Recurrencia: 1ra vez de esta causa (no hay 3 strikes). El parche especifico de garantia ya esta aplicado.

## Leccion propuesta: `2026-11-11-no-asumir-datos-de-oferta-desde-ficha-vieja.md`
```
---
type: leccion
created: 2026-11-11
tags: [ofertas]
status: activa
moc: moc-productos-digitales
validada: 2026-11-11
---
# No asumir datos de la oferta desde una ficha vieja
## Punto clave
Un campo de la oferta (garantia, bonos, precio, contador) NO se completa por inercia ni con "ninguna". Se lee de reglas-de-franco-para-agentes.md o de la memoria de Franco; si no esta, se pregunta. Caso: se escribio "oferta sin garantia" en una ficha; Franco aclaro que toda oferta nueva lleva garantia de 7 dias.
## Accion
1. Antes de llenar la ficha de una oferta: leer reglas-de-franco-para-agentes.md y consultar-cerebro por cada atributo.
2. Un campo sin dato = "pendiente: preguntar", nunca "ninguna".
3. La ficha vieja es historial, no fuente: si contradice una regla vigente, manda la regla.
```

## Linea de INDEX
- **Ficha de oferta con un atributo asumido ("sin garantia", "ninguna") sin fuente** → [[2026-11-11-no-asumir-datos-de-oferta-desde-ficha-vieja]]: no inferir de fichas viejas; leer la regla de Franco o preguntar; campo vacio = pendiente.

## Linea de checklist (<=220 car.)
- 2026-11-11 | todo agente que arma o describe una oferta | No asumas ningun dato de la oferta (garantia, bonos, contador) desde una ficha vieja: leelo en las reglas de Franco o preguntalo; vacio = pendiente. [[2026-11-11-no-asumir-datos-de-oferta-desde-ficha-vieja]]

## Parche a agentes
Ninguno nuevo: garantia 7 dias ya aplicada en landing-constructor, landing-auditor, creador-creativos, meta-armador y _plantillas/ficha-maestra.md. Opcional: en la ficha-maestra, que los campos sin dato digan "pendiente: preguntar" en lugar de "ninguna".
