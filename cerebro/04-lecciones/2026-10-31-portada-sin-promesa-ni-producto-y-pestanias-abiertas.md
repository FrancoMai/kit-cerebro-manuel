---
type: leccion
created: 2026-10-31
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
recurrencias: 3
validada: 2026-10-31
moc: moc-cerebro-ia
source: "yo, sesion 2026-10-31 (correccion de Franco sobre la landing de nuggets)"
---

# Landing: la portada del producto sin promesa ni nombre, bonos incompletos y pestañas abiertas

## Punto clave
- Antes de generar cualquier imagen de producto: escribir la promesa exacta (la misma del H1 y del anuncio), el nombre del producto y el texto que va en la portada. Ver [[decisiones-oferta-franco-2026-10-29]] (D7) y [[metodo-mentor-luca-resumen]]. - La portada del producto lleva SIEMPRE: título arriba = promesa, y el nombre del producto debajo. Va también en la sección de presentación del producto.


## Qué pasó
Puse la portada del libro en la landing sin título. Franco lo marcó como error grave. Además: la imagen de bonos mostraba un solo elemento, la de beneficios aparecía solo en dos de cuatro tarjetas, la portada no iba en la presentación, y dejé pestañas abiertas en el navegador de trabajo (11 pestañas al cierre).

## Por qué pasó
Generé la imagen antes de definir el texto que la acompaña. La regla D7 (misma promesa en anuncio, portada y landing) estaba en las decisiones, pero no la consulté antes de generar. Para las pestañas, cerré el proceso del navegador en vez de cerrar cada pestaña al terminar cada captura.

## Cómo evitar
- Antes de generar cualquier imagen de producto: escribir la promesa exacta (la misma del H1 y del anuncio), el nombre del producto y el texto que va en la portada. Ver [[decisiones-oferta-franco-2026-10-29]] (D7) y [[metodo-mentor-luca-resumen]].
- La portada del producto lleva SIEMPRE: título arriba = promesa, y el nombre del producto debajo. Va también en la sección de presentación del producto.
- Una tanda de bonos muestra cada bono por separado (uno por elemento), no uno solo.
- En beneficios, las imágenes van en franja (pares) arriba de las tarjetas, no sueltas entre tarjetas de texto.
- Beneficios con imagen: franja de pares arriba de las tarjetas de texto; nunca una imagen suelta entre tarjetas, porque el hueco se ve como olvido.
- Al terminar cada captura del navegador de trabajo: cerrar cada pestaña que se abrió (`ojos.py foto ... --cerrar`) y, al final, cerrar el Chrome de trabajo. Verificar con `ojos.py pestanias`: debe quedar solo lo que no se abrió por la tarea.

## Señal de detección
- **Estás por generar una imagen de portada o de producto sin tener la promesa y el nombre del producto escritos → detente: escribí los dos y revisá D7.**
- **Estás por cerrar una tarea con el navegador de trabajo abierto o con pestañas de captura sin cerrar → detente: cerrá cada pestaña y verificá con `ojos.py pestanias`.**
