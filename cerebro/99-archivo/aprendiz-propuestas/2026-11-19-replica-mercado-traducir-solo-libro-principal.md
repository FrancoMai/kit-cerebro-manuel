---
type: leccion
created: 2026-11-19
tags: [productos-digitales, meta-ads]
status: propuesta
moc: moc-productos-digitales
source: "Franco, 2026-11-19"
---

# Replica en otro mercado: se traduce solo el libro principal

Senal: estas por traducir libros de bonos, upsells o bumps en una replica a otro mercado (clon).
Causa raiz: el orquestador asumio que replica = traducir todo, sin buscar si Franco ya habia asignado esos libros.

## Punto clave
En una replica a otro mercado Claude traduce SOLO el libro principal. Los libros de bonos/upsells/bumps los traduce Franco despues de lanzar, salvo que el pida otra cosa. Caso: S/O Paises Bajos (neerlandes), se lanzo un agente a traducir los libros III y IV antes de lanzar y Franco lo habia reservado para el.

## Accion
Antes de traducir cualquier libro extra: buscar en el chat y en el cerebro (consultar-cerebro) si Franco ya lo asigno. No lanzar agentes de traduccion de libros extra. Lanzar con el producto principal y dejar los extras listados como "pendientes de Franco".

Parche: skill lanzar-oferta, seccion "replica en otro mercado": agregar "traducir solo libro principal; extras los traduce Franco post-lanzamiento".

## Linea de INDEX
- **Estas por traducir libros de bonos/upsells en una replica a otro mercado** -> traduci solo el principal; los extras los traduce Franco despues de lanzar; antes busca si ya lo asigno. [[2026-11-19-replica-mercado-traducir-solo-libro-principal]]

## Linea de checklist (<=220)
- 2026-11-19 | lanzar-oferta, replica a otro mercado | Traduci SOLO el libro principal; los libros de bonos y upsells los traduce Franco tras lanzar. Antes de traducir un libro extra, busca si Franco ya lo asigno. [[2026-11-19-replica-mercado-traducir-solo-libro-principal]]

## Accion: ADD (grep traduc en INDEX y reglas: nada equivalente). Recurrencia: 1ra vez.
