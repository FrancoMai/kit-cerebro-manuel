---
type: leccion
created: 2026-12-09
tags: [ofertas]
source: "yo, sesion 2026-12-09 (guardian de guardado; correccion de Franco en chat cerebro-65, 2026-12-02)"
status: activa
recurrencias: 1
moc: moc-productos-digitales
---

# El prompt de "modela" lleva los links de la Biblioteca de Anuncios de cada competidor

## Punto clave
Todo prompt de "modela X" que Claude arma para otro chat (caza, investiga-oferta) lleva, por cada competidor, el link de la Biblioteca de Anuncios (view_all_page_id) ademas de la landing, y los datos medidos (anuncios activos, dias). Solo la landing es un prompt "escaso".

## Que paso
El 02/12 (chat cerebro-65), tras una caza de productos, Claude entrego prompts de modelar con la landing y varios datos pero sin los links de la Biblioteca. Franco: "no te parece un poco escaso el prompt? no pusiste el link a la biblioteca de anuncio de los competidores". Se rehizo con los links y los datos medidos; Franco: "me gusto este formato" y lo pidio igual para las demas ofertas.

## Por que paso
Se tomo la landing como "el link del competidor". Pero modelo-espia necesita los ANUNCIOS (angulos, ganchos, escala) y eso solo esta en la Biblioteca.

## Como evitar
1. Por cada competidor: link de la Biblioteca (pais + view_all_page_id) + link de la landing + anuncios activos y dias del mas viejo.
2. Molde: plantilla del Paso 5 de la skill investiga-oferta.

## Senal de deteccion
Estas por entregar un prompt "modela ..." -> cada competidor tiene su link de la Biblioteca de Anuncios? Si falta, no esta completo.
