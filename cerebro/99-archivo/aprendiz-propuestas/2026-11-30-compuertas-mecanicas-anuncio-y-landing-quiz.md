# Propuesta aprendiz 2026-11-30: compuertas mecanicas para anuncio y landing con quiz

Accion: UPDATE (fusion por recurrencia; 3+ strikes). No es un agente nuevo.
Senal: Franco corrige errores ya guardados (mejora IA extra prendida, titulo/descripcion con emoji u oferta, presentacion sin portada, bonos con emoji como portada) en una oferta modelada con quiz.
Causa raiz: las reglas viven como texto que el auditor lee, pero ningun script cuenta el artefacto publicado; ademas una plantilla propia (quiz-landing) y una cabecera vieja de copy-anuncios.md contradicen la regla y los agentes copian lo que tienen delante.

## Leccion propuesta: 04-lecciones/2026-11-30-regla-sin-script-se-repite-compuerta-mecanica.md
---
type: leccion
created: 2026-11-30
tags: [meta-ads, ofertas, cerebro-ia]
status: activa
moc: moc-meta-ads
---
# Regla escrita sin script que la cuente se repite
## Punto clave
Si un error ya tiene leccion y vuelve, la solucion no es mas texto: es un chequeo en script que lee el artefacto publicado y deja rojo. Plantillas y archivos de staging que contradicen la regla se corrigen en el origen.
## Accion
1. Mejoras IA: todo feature de advantage_plus_creative_enhancements distinto de enhance_cta/inline_comment debe estar OPT_OUT (payload-meta.py verificar).
2. Copy: texto principal <=6 lineas; titulo = nombre del producto; descripcion = promesa; ambos sin emoji, precio ni "%"/oferta (meta-auditor por regex).
3. Landing (con o sin quiz): bloque presentacion con 1 img de portada + 1 boton; bloque bonos con 1 img por bono; un emoji usado como portada = BLOQUEAR (chequeo-lanzamiento.py contando img en el HTML).
Ejemplo: oferta modelada con quiz RO 2026-11-30.
SUPERSEDE parcial: en [[2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia]] el "titulo emoji, copy largo" queda reemplazado.

## Linea de INDEX (reemplaza la linea 128 de meta-ads, no se suma)
- [meta-ads] Error ya guardado que se repite = falta script: mejoras IA solo enhance_cta+inline_comment y resto OPT_OUT; titulo=nombre, descripcion=promesa, sin emoji/oferta; landing cuenta img en presentacion y bonos -> [[2026-11-30-regla-sin-script-se-repite-compuerta-mecanica]]

## Linea de checklist (reglas-de-franco-para-agentes.md)
- 2026-11-30 | meta-armador, meta-auditor, landing-auditor | Corre el chequeo por script del artefacto publicado; regla sin script = repetida | [[2026-11-30-regla-sin-script-se-repite-compuerta-mecanica]]

## Parches exactos
1. herramientas/payload-meta.py, modo verificar (lineas ~120-124): leer advantage_plus_creative_enhancements de cada creative; ROJO si enhance_cta o inline_comment != OPT_IN o si CUALQUIER otra clave (p.ej. site_extensions / destination optimization, image_*, text_optimizations) != OPT_OUT. Linea 123 pasa a: "-> enhance_cta e inline_comment OPT_IN y TODO lo demas OPT_OUT".
2. herramientas/chequeo-lanzamiento.py: sumar 3 sellos con exit 1:
   a) copy: parsear copy-anuncios.md/ficha: titulo == nombre_franco (o nombre corto), descripcion == promesa; regex emoji [\U0001F300-\U0001FAFF☀-➿] o precio/%/"oferta|offer|reducere" en titulo o descripcion = ROJO; texto principal >6 lineas = ROJO.
   b) landing: en el HTML publicado (impultienda_leer / landing.html) el bloque presentacion tiene >=1 <img> con la portada principal y 1 boton; el bloque bonos tiene <img> count >= numero de bonos; emoji como unico contenido de la tarjeta de bono = ROJO. Vale con y sin quiz (selector por id/data-bloque).
   c) mejoras IA: exige sello "META-VERIF ... resto OPT_OUT" en estado.md.
3. .claude/skills/quiz-landing/SKILL.md, seccion plantilla/bloques: B6 presentacion = <img src=portada principal> + boton unico; B8 bonos = <img src="portada/extras/bN.jpg"> por bono (prohibido emoji como portada). Cerrar con `chequeo-lanzamiento.py <oferta>` en verde.
4. .claude/agents/landing-constructor.md: agregar "Si la landing sale de quiz-landing u otra plantilla, igual va portada en presentacion e img real por bono desde portada/extras/; correr chequeo-lanzamiento antes de entregar".
5. .claude/agents/landing-auditor.md punto 6: agregar "Con quiz o sin quiz: contar <img> en presentacion (>=1, portada) y en bonos (= n bonos); emoji como portada = BLOQUEAR. Pegar la salida del script, no opinion".
6. .claude/agents/creador-creativos.md, plantilla de copy-anuncios.md: quitar la cabecera "Mismo titulo y descripcion (literales)... sin precio"; poner: "Titulo: <nombre del producto> (sin emoji ni oferta). Descripcion: <promesa> (sin emoji ni oferta). Texto principal: maximo 5-6 lineas".
7. .claude/agents/meta-armador.md linea 85: aclarar que "copiar con todos los emojis" vale SOLO para CLONES; en oferta nueva/modelada titulo y descripcion siguen el punto 6. Agregar: "mejoras IA: solo enhance_cta + inline_comment, el resto OPT_OUT explicito en el payload".
8. .claude/agents/meta-auditor.md: compuerta "correr payload-meta.py verificar y chequeo-lanzamiento.py; rojo = CORREGIR al armador (regla 67)". Leer lo PUBLICADO (ads_get_creatives), no el copy de staging.
9. Leccion Tipo de Apego (armador: titulo/descripcion literal de copy-anuncios.md): UPDATE agregando "literal salvo que viole el punto 6; el script manda".

Recurrencia: SI (3+ strikes por la misma causa: texto sin compuerta). Respuesta = checklist/script en los agentes existentes.
