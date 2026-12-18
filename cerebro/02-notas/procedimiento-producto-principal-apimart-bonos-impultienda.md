---
type: nota
created: 2026-11-07
tags: [productos-digitales, ofertas]
status: activa
source: "yo, sesion 2026-11-07 (Franco corrigio el plan del libro de la oferta de pan PL y fijo este paso a paso como regla permanente)"
moc: "[[moc-productos-digitales]]"
aliases: ["Producto principal con APIMart, bonos y upsells con Impultienda"]
---

# Producto principal con APIMart, bonos y upsells con Impultienda (regla de Franco, 2026-11-07)

## Punto clave
Solo el producto PRINCIPAL se crea con APIMart y su gasto total no supera 1 USD. Los bonos, upsells y ORDER BUMPS se crean con el generador GRATIS de Impultienda (`impultienda_generar_ebook`): el LIBRO siempre lo hace la IA de Impultienda, jamas APIMart. Las PORTADAS de todo lo que no es el producto principal (order bumps, bonos y upsells) se hacen con APIMart, igual que todas las portadas (Franco, 2026-11-14). Siempre en este orden, en toda oferta.

## Regla nueva (Franco, 2026-11-14)
- Portada de cada order bump, bono y upsell: APIMart (imagen de tapa de libro, regla 55).
- Libro de bump, bono y upsell: `impultienda_generar_ebook` siempre. Nunca APIMart.
- Aplica a todos los productos EXCEPTO el producto principal.
- Lo que pisa la portada: `impultienda_generar_ebook` reemplaza la imagen del producto por una tapa IA. Despues de generar, volver a subir la portada APIMart aprobada (editar_producto: subir, PUT, confirmar) y verla en el checkout. Ver [[2026-11-14-generar-ebook-pisa-portada-del-producto]].
- Costo: la portada APIMart de bumps, bonos y upsells sale aparte del tope de 1 USD (que es del producto principal). Se anota el gasto real en el diario.

## Estilo de ebook = COLLAGE, siempre (Franco, 2026-11-24, regla dura, toda oferta literal)
Se elige SIEMPRE el formato "collage", nunca otro ni variar entre libros u ofertas. impultienda_generar_ebook no trae parametro de estilo: via unica = panel (Chrome de trabajo, turnos.py, regla 69) eligiendo Collage. Se genera 1, se verifica en miniatura que sea collage y recien ahi el lote. [[2026-11-26-ebook-impultienda-collage-por-panel-y-verificar-el-primero]]

## Paso a paso (siempre)
1. Producto principal (ebook del front): auditar los prompts de imagen ANTES de generar (reglas del cerebro, checklists, subagente revisor; ver leccion de no generar sin entender la referencia). Generar con APIMart. Tope duro: 1 USD de gasto total. Si la cotizacion lo supera, se recortan imagenes (portada primero); nunca se supera. Se anota el gasto real.
2. Bonos y upsells: primero se crea la PORTADA de cada uno (distinta de la principal y de las demas; hechas locales y gratis, HTML/CSS a imagen, sin APIMart).
3. Se carga la portada en el producto de Impultienda y se escribe una buena descripcion del contenido (es el brief del generador).
4. Recien entonces se genera el archivo con `impultienda_generar_ebook` (gratis) y se verifica por artefacto que quedo cargado.
5. Un upsell o bono no se activa en el embudo hasta que su archivo generado exista.

## Recetas, listas y datos de contenido
No se inventan. Se buscan las mejores fuentes gratis de internet (varias que coincidan), se reescriben con palabras propias (sin copiar texto ni fotos) y las fuentes quedan en una nota interna, no en el producto.

Relacionado: [[decisiones-oferta-franco-2026-10-29]] (D8 producto corto + 2 a 4 bonos), [[decisiones-landings-franco-2026-10-31]].
