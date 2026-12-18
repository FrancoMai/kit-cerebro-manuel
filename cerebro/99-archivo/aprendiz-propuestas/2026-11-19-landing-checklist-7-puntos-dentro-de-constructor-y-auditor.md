# Propuesta 2026-11-19: checklist de 7 puntos de landing DENTRO de landing-constructor y landing-auditor

Accion: UPDATE de la leccion [[2026-11-19-promesa-concreta-landing-carrusel-portada-sin-fondo-celular]] (recurrencias: 1 -> 3) + parche a 2 agentes. Recurrencia: SI, 3 strikes (misma causa: pressione alta, luego otra landing, luego menopausia IT).

## Senal de deteccion
Armas, corriges o auditas una landing (H1, beneficios, carrusel, portada, contador, bonos, garantia).

## Causa raiz (1 frase)
Las correcciones de Franco quedaron en notas y lecciones sueltas, no como pasos escritos dentro del constructor y del auditor; cada landing nueva se arma de cero y se corrige a mano despues.

## Leccion (UPDATE: agregar al "Como evitar" de la leccion existente; subir recurrencias a 3)
Frontmatter: se mantiene el de la leccion existente, `recurrencias: 3`.

## Punto clave
Una landing nueva sale ya corregida: los 7 puntos que Franco corrigio 3 veces viven como checklist dentro del constructor y como compuerta dura en el auditor. Ejemplo: oferta de menopausia Italia repitio los errores de presion alta.

Accion (los 7 puntos):
1. H1 = dolor + plazo/resultado (nunca solo el nombre del producto).
2. Antes de los beneficios, el rotulo "Con esta guia obtendras:" (en el idioma del mercado); beneficios emocionales (como se siente el cliente), no tecnicos.
3. Carrusel = seccion aparte ("Hojea la guia / Esto encontras adentro"), paginas interiores, object-fit contain, sin recortar, sin portada.
4. Portada del hero y de presentacion SIN fondo, la misma.
5. Contador en rojo y grande.
6. Bonos: precio tachado + GRATIS, nunca "Incluido"; apilados (una columna) en movil.
7. Garantia con la frase "Ninguna pregunta" (en el idioma del mercado: sin preguntas, sin vueltas).

## Linea de INDEX (UPDATE de la linea 90, [ofertas]: agregar al final)
`... ; landing: 7 puntos fijos (H1 dolor+plazo, "Con esta guia obtendras:" + beneficios emocionales, carrusel aparte contain sin portada, portada sin fondo, contador rojo grande, bonos tachado+GRATIS apilados, garantia "ninguna pregunta") ya vienen dentro de landing-constructor y landing-auditor (recurrencia 3).`

## Linea de checklist (<=220 caracteres, sin oferta)
2026-11-19 | landing-constructor/auditor | Landing: H1 dolor+plazo; "Con esta guia obtendras:" + beneficios emocionales; carrusel aparte contain sin portada; portada sin fondo; contador rojo; bonos tachado+GRATIS; garantia sin preguntas.
(Largo ~215; enlace: [[2026-11-19-promesa-concreta-landing-carrusel-portada-sin-fondo-celular]])

## Parches exactos (los aplica el orquestador; yo no edito agentes)
A) `.claude/agents/landing-constructor.md` (y copia en `~/.claude/agents/`), seccion "## Compuertas que NO se negocian" (linea 45): agregar subseccion "### Checklist de 7 puntos (3 strikes, 2026-11-19)" con los 7 puntos de arriba, y la frase: "Se cumplen al ESCRIBIR el HTML, no despues; la oferta nueva no se entrega al auditor sin tildarlos."
B) `.claude/agents/landing-auditor.md` (y copia en `~/.claude/agents/`), seccion "## Compuertas duras" (linea 16): agregar los mismos 7 como compuertas numeradas, cada una = MEJORAR si falla; verificarlas leyendo el HTML real (h1, rotulo, `object-fit:contain` en el carrusel, ausencia de la portada dentro del carrusel, fondo de la imagen del hero, color y tamano del contador, texto "Incluido" ausente en bonos, frase de garantia) y a 390 px.
C) `02-notas/reglas-de-franco-para-agentes.md`, "Checklist aprendido": agregar la linea de checklist de arriba (solo tras PASA del auditor-aprendizajes).

## Ya hay estructura de bonos/H1 en otra regla? Verificacion previa
Grep de INDEX: la linea 90 cubre promesa, carrusel y portada sin fondo; NO cubre rotulo de beneficios emocionales, contador rojo, bonos tachado+GRATIS ni garantia "ninguna pregunta". Por eso UPDATE y no ADD.
