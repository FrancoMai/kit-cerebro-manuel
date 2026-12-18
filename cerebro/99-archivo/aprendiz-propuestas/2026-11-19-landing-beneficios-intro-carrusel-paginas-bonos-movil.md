# Propuesta aprendiz 2026-11-19: landing beneficios, carrusel y bonos en movil

Accion: ADD leccion nueva + UPDATE linea 127 del checklist (reglas-de-franco-para-agentes.md). Recurrencia: 2da vez el mismo dia en landing (carrusel/390px ya en linea 127); a la 3ra = checklist fijo de 390px dentro de landing-auditor.

Senal: armas o auditas bloque beneficios, carrusel o bonos de una landing.
Causa raiz: landing-auditor revisa en escritorio y por presencia de bloques, no lee contenido ni maqueta a 390px.

## Leccion (04-lecciones/2026-11-19-landing-beneficios-intro-carrusel-paginas-bonos-movil.md)
---
type: leccion
created: 2026-11-19
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-19"
---
# Landing: intro de beneficios, carrusel de paginas reales y bonos apilados en movil
## Punto clave
Beneficios abre con "Con esta guia vas a lograr:" (idioma del mercado). Carrusel = paginas reales del libro legibles en celular, nunca imagenes sueltas. Bonos en movil = tarjeta apilada. El auditor verifica a 390px.
## Accion
- constructor: frase intro arriba de la lista; carrusel solo con capturas de paginas interiores (titulo y texto legibles a 390px); bonos con media query: etiqueta "Bonus N" arriba, imagen ~85% ancho, texto debajo a lo ancho.
- auditor: render a 390px; CORREGIR si falta la frase, si una imagen del carrusel no es pagina del libro o no se lee, o si un bono va en fila (imagen chica + texto al lado).
Ejemplo: pressione alta IT (aprobada sin esto).

## Linea INDEX
- [productos-digitales] Armas o auditas beneficios, carrusel o bonos de landing -> beneficios con "Con esta guia vas a lograr:"; carrusel = paginas reales legibles; bonos apilados en movil (imagen ~85%); auditor a 390px. [[2026-11-19-landing-beneficios-intro-carrusel-paginas-bonos-movil]]

## Linea checklist (ADD, debajo de la 127)
2026-11-19 | landing-constructor, landing-auditor | Beneficios con frase "Con esta guia vas a lograr:"; carrusel solo paginas reales legibles; bonos apilados en movil; verificar a 390px. [[2026-11-19-landing-beneficios-intro-carrusel-paginas-bonos-movil]]

## Parche agentes
- landing-auditor, checklist de verificacion: agregar "Render a 390px: frase intro de beneficios, carrusel = paginas legibles, bonos apilados; si falla = CORREGIR".
- landing-constructor, bloque beneficios/bonos: agregar la frase intro y la media query de bono apilado.
