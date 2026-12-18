---
type: propuesta-aprendiz
created: 2026-11-29
accion: UPDATE
recurrencia: 2 (AR y ES, misma causa)
---
# Propuesta: clon de funnel postcompra respeta el orden de ramas y fija el descuento

## Senal de deteccion
Clonas un funnel post-compra en Impultienda y una rama (ej. tracker-rechaza) apunta a otro hijo que el original (comida en vez de culpa).

## Causa raiz
clon-tienda conecta saltos antes de crear cada hijo en su rama, y la oferta creada en el panel toma el precio tachado como base.

## Leccion propuesta (04-lecciones/2026-11-29-clon-funnel-orden-de-ramas-y-descuento-sobre-tachado.md)
```
---
type: leccion
created: 2026-11-29
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Clon de funnel: ramas en el orden del original y descuento fijado

## Punto clave
Al clonar un funnel post-compra, primero se mapea el arbol del original (cada rama acepta/rechaza -> hijo) y se crea cada hijo en su rama correcta antes de conectar saltos. Toda oferta creada en el panel arranca sobre el precio tachado: fijar el descuento al instante.

## Caso (ejemplo)
Clon S/O ES (igual que AR): tracker-rechaza quedo -> comida en vez de -> culpa.

## Accion
1. Leer el arbol del original y escribirlo como tabla rama -> hijo.
2. Crear hijos en orden de rama ("Crear downsell" en la rama correcta), recien despues conectar_oferta_postcompra.
3. Si hay que arreglar: Eliminar oferta acepta un confirm() nativo (aceptar el dialog); la tarjeta real tiene "Intercambiar lugar" al lado, las de salto no.
4. Tras crear en panel: modificar_oferta_postcompra con el descuento del original (ej. 75%), porque la base es el tachado.
5. Verificar comparando rama por rama contra la tabla del original.
```

## Linea de INDEX (UPDATE de la linea 99, se agrega un tramo con ‖)
‖ [Clonas un funnel post-compra] crea cada hijo en su rama como el original antes de conectar saltos; oferta creada en panel = fijar descuento (base es el tachado). [[2026-11-29-clon-funnel-orden-de-ramas-y-descuento-sobre-tachado]]

## Linea de checklist (<=220)
2026-11-29 clon-tienda: al clonar un funnel post-compra, crea cada hijo en su rama como el original antes de conectar saltos y fija el descuento de cada oferta creada en panel. [[2026-11-29-clon-funnel-orden-de-ramas-y-descuento-sobre-tachado]]

## Parche exacto (no aplicado)
Agente clon-tienda (.claude/agents/clon-tienda.md), seccion de postcompra/funnel: agregar paso "Mapear arbol rama->hijo del original; crear hijos en su rama en ese orden; conectar saltos al final; modificar_oferta_postcompra descuento del original en cada oferta creada en panel; comparar rama por rama". clon-auditor: chequeo "cada rama acepta/rechaza del clon = la del original y descuento igual".

## Recurrencia
2da vez (AR, ES). A la 3ra: checklist obligatorio dentro de clon-tienda, no agente nuevo.
