---
type: leccion
created: 2026-10-31
tags: [ofertas, productos-digitales]
status: activa
recurrencias: 2
validada: 2026-11-09
moc: moc-productos-digitales
source: "yo, sesion 2026-10-31 (Franco reclamo cambio de portadas de bonos y upsells); yo, sesion 2026-11-09 (Franco: portadas intocables, solo cambia la landing)"
---

# Generar el ebook o corregir la landing puede cambiar una portada aprobada

## Punto clave
- Antes de generar un ebook que tiene portada aprobada, pedile el OK explícito a Franco y decirle qué imagen puede cambiar. - Si el conector no permite verificar la imagen de un producto, no lo des por verificado: decílo y pedí que lo revise en el panel. - Sin orden explícita, no lanzar generaciones sobre bonos o upsells que ya tienen portada.


## Qué pasó
Lancé `impultienda_generar_ebook` sobre los 3 bonos y los 2 upsells de Nuggetsy PL, sin preguntar si la portada de cada uno estaba aprobada. Franco reclamó que volví a cambiar las portadas de bonos y upsells, algo que nunca pidió.

Segunda vez (2026-11-09): landing-constructor rehizo portadas al corregir la landing. Franco: la portada del producto principal y de los bonos es intocable; se crea una vez y es la misma en anuncios, landing y producto. Solo cambia la landing alrededor.

## Por qué pasó
Tomé "generar todos los ebooks" como algo inocuo. No verifiqué qué regenera la generación (contenido, PDF y portada) ni qué imagen de producto ya estaba aprobada. Además, el conector no muestra la URL de la imagen de cada producto, así que no pude comprobar el estado antes ni después.

## Cómo evitar
- Antes de generar un ebook que tiene portada aprobada, pedile el OK explícito a Franco y decirle qué imagen puede cambiar.
- Si el conector no permite verificar la imagen de un producto, no lo des por verificado: decílo y pedí que lo revise en el panel.
- Sin orden explícita, no lanzar generaciones sobre bonos o upsells que ya tienen portada.
- Al corregir una landing, no regenerar, reemplazar ni retocar ninguna portada (principal, bonos, upsells): solo cambia lo demás. Si una portada parece floja, se avisa a Franco.

## Señal de detección
- **Estás por generar o regenerar un ebook de bono o upsell con portada aprobada, o por rehacer una portada al corregir una landing → detente: pedí OK a Franco y nombrá la imagen que puede cambiar.**
