---
type: leccion
created: 2026-11-07
tags: [productos-digitales, ofertas]
status: activa
recurrencias: 2
validada: 2026-11-07
moc: moc-productos-digitales
source: "yo, sesion 2026-11-07 (Franco rechazo el ebook de Pan sin gluten PL)"
---

# Un ebook sin ilustracion en cada pagina es rechazo seguro

## Punto clave
El ebook de Pan PL salio con 39 paginas y solo 10 con imagen (29 de solo texto). Franco lo rechazo: no seguia los libros de ejemplo. Todo ebook debe estar lleno de ilustracion y pasar por el agente `ebook-auditor` antes de entregarse.

## Reflexion
- **Que paso:** se armo el libro con texto y pocas fotos; nadie midio la densidad ilustrativa contra los ejemplos.
- **Por que paso:** la referencia se leyo como "composicion" pero no habia una compuerta medible; con tope de gasto de APIMart se recorto la ilustracion en silencio.
- **Como evitar:** contar por artefacto (PyMuPDF: imagenes por pagina) y correr `ebook-auditor`; si el gasto no alcanza, avisar a Franco con numeros en vez de bajar la calidad.
- **Senal de deteccion:** vas a decir "ebook listo" sin haber contado paginas con ilustracion, o hay paginas de solo texto → detente y audita.

Relacionado: feedback-estructura-libro-biblia-esqueje, [[procedimiento-libro-ebook-apimart]].
