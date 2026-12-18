---
type: leccion
created: 2026-11-07
tags: [ofertas]
status: activa
recurrencias: 1
validada: 2026-11-07
moc: moc-productos-digitales
source: "yo, sesion 2026-11-07 (voz de cliente, verbatim.py contra foros)"
---

# verbatim.py no ve foros que cargan con JavaScript

## Punto clave
verbatim.py no ve foros que cargan el texto con JavaScript (0 de 31 citas verificadas). Las citas se sacan de paginas con el texto en el HTML inicial.

## Reflexion
- **Que paso:** de 31 citas de foros, ninguna se verifico; el texto no estaba en el HTML que lee la herramienta.
- **Por que paso:** la pagina carga el contenido por JavaScript y la herramienta solo lee el HTML inicial.
- **Como evitar:** antes de extraer citas, comprobar que la frase aparece en el HTML inicial; si no, buscar otra fuente o renderizarla con navegador.
- **Senal de deteccion:** estas por sacar citas de un foro moderno y verbatim.py devuelve 0 coincidencias → detente, no insistas, cambia de fuente.
