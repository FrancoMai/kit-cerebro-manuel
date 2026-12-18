---
type: leccion
created: 2026-11-09
tags: [ofertas]
status: activa
recurrencias: 1
validada: 2026-11-09
moc: moc-productos-digitales
source: "yo, sesion 2026-11-09 (correccion de Franco sobre la landing pan-pl, mercado Polonia)"
---

# Imagen puente con texto en espanol en mercado PL, y descuento sin regla fija

## Punto clave
Todo texto dentro de una imagen va en el idioma del mercado (PL = polaco), nunca en espanol. Toda oferta es -75% salvo orden de Franco: tachado = precio / 0,25, con reloj de 15 min junto. El auditor revisa prompt de APIMart y la imagen generada (idioma, coherencia, sentido) antes de aceptarla.

## Reflexion
- **Que paso:** la imagen puente de la landing pan-pl salio con "+ 3 bonos gratis" en espanol. El descuento y el tachado no tenian una regla unica escrita.
- **Causa raiz:** el prompt de APIMart no fijaba el idioma del texto y ningun auditor miraba el idioma ni el sentido de la imagen, solo su presencia.
- **Regla:** idioma del mercado en cada texto de imagen (puente, portadas de seccion, sellos). Descuento -75% fijo; tachado = precio / 0,25 (59 zl -> 236 zl); reloj y descuento van juntos.
- **Senal de deteccion:** vas a escribir un prompt de APIMart con texto dentro de la imagen, o a poner un tachado/etiqueta de descuento -> detente: idioma del mercado en el prompt, tachado = precio / 0,25, y auditor ANTES (prompt) y DESPUES (imagen).
- **Accion:** landing-auditor 8b/8c, portada-auditor 7b, ebook-auditor(-previo), congruencia-auditor y creador-creativos ya aplicados; regla en reglas-de-franco-para-agentes.

Relacionado: [[2026-11-07-copy-otro-idioma-auditar-contra-la-fuente]], [[2026-11-09-landing-sin-imagenes-en-beneficios-bonos-ni-portada-en-precio]].

## Caso 2 (2026-12-02)
Libros collage de Impultienda (bonos/upsells Psicologia oscura RO) con rotulos fijos en ingles ("KEY TAKEAWAY"): nadie pidio el idioma ni leyo las paginas. Arreglo: regla CERO INGLES en CLAUDE.md y en ebook-constructor + 5 auditores. 3ra vez = checklist fijo en ebook-constructor.
