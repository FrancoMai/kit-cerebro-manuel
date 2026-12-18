# Propuesta aprendiz 2026-11-19: carrusel entero, contador urgente, dolores/beneficios tangibles

Accion: ADD leccion + UPDATE linea 127 de 02-notas/reglas-de-franco-para-agentes.md + ADD linea INDEX.
Senal: Franco corrige una landing ya APROBADA por landing-auditor (carrusel recortado, contador suelto, dolores/beneficios como caracteristicas).
Causa raiz: landing-auditor no compara el carrusel ni el contador contra las landings de referencia ni chequea el tipo de texto de dolores/beneficios; aprueba por presencia, no por calidad visual/emocional.
Recurrencia: 2da correccion de landing del mismo dia (ver 2026-11-19-promesa-concreta-...). Si hay 3ra: checklist dentro de landing-auditor (ya propuesto abajo como parche).

## Leccion propuesta: 04-lecciones/2026-11-19-landing-carrusel-entero-contador-urgente-dolores-tangibles.md
---
type: leccion
created: 2026-11-19
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
---
# Landing: paginas enteras, contador urgente, dolores y beneficios tangibles
## Punto clave
Una landing aprobada tenia el carrusel con paginas recortadas por zoom, el contador de 15 min suelto sin fondo y dolores/beneficios escritos como caracteristicas del producto. Franco lo corrigio. Vale para toda oferta.
## Accion
1. Carrusel: cada pagina ENTERA, sin zoom ni recorte (object-fit: contain), mismo alto que los carruseles de las landings de referencia. Auditor mide a 390px que se vean los 4 bordes.
2. Contador: caja con fondo intenso (rojo/naranja), digitos grandes y bien contrastados; suelto sin fondo = CORREGIR.
3. Dolores y beneficios: SIEMPRE emocionales Y tangibles (lo que la persona siente y lo que se mide o ve en su vida: numero, plazo, situacion). Prohibido listar caracteristicas del producto ("30 recetas", "guia ilustrada") como dolor o beneficio.
Ejemplo: oferta de presion alta Italia, 2026-11-19.

## Linea INDEX (area productos-digitales)
- [productos-digitales] Armas o auditas una landing -> carrusel con paginas ENTERAS sin zoom (tamano de las referencias); contador en caja de fondo intenso con digitos grandes; dolores/beneficios emocionales + tangibles, nunca caracteristicas. [[2026-11-19-landing-carrusel-entero-contador-urgente-dolores-tangibles]]

## UPDATE linea 127 de reglas-de-franco-para-agentes.md (reemplaza la linea entera)
2026-11-19 | landing-constructor, landing-auditor | Carrusel solo interiores, paginas ENTERAS sin zoom ni recorte, tamano de las referencias; presentacion aparte; nada antes de bonos; portada sin fondo; contador en caja de fondo intenso y digitos grandes; dolores/beneficios emocionales + tangibles, nunca caracteristicas; bonos apilados en movil; verificar a 390px [[2026-11-19-promesa-concreta-landing-carrusel-portada-sin-fondo-celular]] [[2026-11-19-landing-carrusel-entero-contador-urgente-dolores-tangibles]]
(Nota: supera 220 chars por arrastrar la linea vieja; si el auditor exige el tope, ADD linea aparte: "2026-11-19 | landing-constructor, landing-auditor | Carrusel con paginas enteras sin zoom; contador en caja de fondo intenso; dolores/beneficios emocionales + tangibles, nunca caracteristicas. [[...-dolores-tangibles]]")

## Parche (no aplicado): agente landing-auditor, checklist de aprobacion
Agregar 3 items que dan CORREGIR: (a) alguna pagina del carrusel recortada o con zoom a 390px; (b) contador sin caja de fondo intenso; (c) algun dolor/beneficio que describe el producto en vez de un sentimiento + resultado tangible.
Mismo texto como regla en landing-constructor, seccion de armado de bloques.
