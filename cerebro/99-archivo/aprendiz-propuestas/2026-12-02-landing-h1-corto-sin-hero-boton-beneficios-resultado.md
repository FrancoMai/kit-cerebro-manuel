# Propuesta aprendiz 2026-12-02: landing H1 corto, bloque 1 sin boton, beneficios = resultados, portada premium

Accion: ADD (leccion) + UPDATE (regla 56 de CLAUDE.md, landing-constructor, landing-auditor, portada-auditor, checklist-landing-terminado). Recurrencia: SI, 3+ strikes en el hero con boton (varias ofertas y chats) = checklist dentro de los agentes, no agente nuevo.

## Senal de deteccion
Landing de oferta nueva/modelada aprobada por landing-auditor y portada-auditor, y Franco la rechaza por H1 largo, hero con contador+boton, falta imagen de oferta, beneficios-caracteristica y portada barata.

## Causa raiz (una frase)
La regla 56 deja una excepcion abierta ("hero con boton si el avatar compra por impulso") y los auditores chequean presencia de bloques, no el criterio de Franco (jerarquia del H1, resultado vs caracteristica, portada premium del tema).

## Leccion (04-lecciones/2026-12-02-landing-h1-corto-bloque-1-sin-boton-beneficios-resultado.md)
---
type: leccion
created: 2026-12-02
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-12-02"
---
# Landing: H1 corto, bloque 1 sin boton, beneficios = resultados
## Punto clave
Bloque 1 = SOLO promesa + libro: H1 corto (resultado + tiempo + ocasion) y subtitulo mas chico con el resto. Sin contador ni boton bajo la promesa, nunca. Entre dolores y beneficios va la imagen de oferta tipo anuncio (libro + bonos + -75%). Beneficios: titulo de resultado ("Que vas a lograr") y cada item un resultado, nunca una caracteristica; imagen que muestra ese resultado.
## Accion
Constructor arma asi; landing-auditor da CORREGIR si falta algo; portada-auditor rechaza portada que no transmite la ocasion del tema con color y acabado premium.
Caso: modelada de recetas navidenas RO (2026-12-02); gusto el carrusel y los bonos.

## Linea de INDEX
- [productos-digitales] Armas o auditas landing -> H1 corto+subtitulo; sin boton bajo la promesa; beneficios = resultados [[2026-12-02-landing-h1-corto-bloque-1-sin-boton-beneficios-resultado]]

## Lineas de checklist (<=220, sin oferta)
- 2026-12-02 landing-constructor: Bloque 1 = H1 corto (resultado+tiempo+ocasion) + subtitulo chico + libro; nunca contador ni boton bajo la promesa; beneficios solo resultados.
- 2026-12-02 landing-auditor: CORREGIR si el H1 trae la promesa entera de un tamano, si hay boton/contador en el bloque 1, si falta imagen de oferta o un beneficio es caracteristica.
- 2026-12-02 portada-auditor: RECHAZAR portada que no grita la ocasion o tema (colores, simbolos) o se ve barata; exigir acabado premium y colorido de tapa de libro de regalo.

## Moldes a cambiar
(`propagar-regla.py buscar "hero con portada"` encontro 1 molde: CLAUDE.md:361.)
1. CLAUDE.md, regla 56 (linea 361). Viejo: `Hero con portada + contador + boton bajo la promesa SOLO si el avatar compra por impulso con solo promesa y boton; si no, bloque 1 normal.`
   Nuevo: `Bloque 1 = SOLO promesa + libro: H1 corto (resultado + tiempo + ocasion) y subtitulo mas chico con el resto; NUNCA contador ni boton bajo la promesa (Franco 2026-12-02, rechazado varias veces). Beneficios = solo resultados, jamas caracteristicas.`
   Patron viejo para `propagar-regla.py viejo`: "compra por impulso con solo promesa y boton"
2. .claude/agents/landing-constructor.md linea 101. Viejo: "H1 = nombre fiel de `nombre_franco`; hero = `promesa_franco`." Nuevo: "H1 = version CORTA de la promesa (resultado + tiempo + ocasion, nombre de Franco dentro si es corto); el resto de `promesa_franco` va en subtitulo mas chico. Bloque 1 sin contador ni boton." (sin cambiar palabras de Franco: solo se parte en H1 + subtitulo).
3. .claude/agents/landing-constructor.md linea 48 (imagenes): agregar al final "La del puente = imagen de oferta tipo anuncio (libro + bonos + sello -75%); la de cada beneficio muestra el RESULTADO, nunca un objeto suelto que confunda."
4. .claude/agents/landing-auditor.md tras linea 95: agregar la linea de checklist del landing-auditor de arriba.
5. .claude/agents/portada-auditor.md, seccion de chequeos: agregar la linea de checklist del portada-auditor.
6. 02-notas/checklist-landing-terminado.md lineas 19 y 30: "Imagen de oferta general" -> "Imagen de oferta tipo anuncio (libro + bonos + -75%)"; agregar punto "Bloque 1 sin boton ni contador; H1 corto + subtitulo".
7. 02-notas/claude-md-texto-movido-2026-11-19.md: 1 linea registrando el cambio de la regla 56.
