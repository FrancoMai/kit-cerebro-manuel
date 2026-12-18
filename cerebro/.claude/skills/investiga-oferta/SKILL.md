---
name: investiga-oferta
description: Valida con datos si una IDEA de oferta de Franco es ganadora ANTES de invertir y, si lo es, entrega el PROMPT FINAL de "modela" listo para pegar en otro chat. Usar cuando Franco diga "investiga X", "investigá X", "/investiga-oferta X", "fijate si X es ganadora", "vale la pena lanzar X". Busca la idea Y la AMPLIA a variantes, subnichos y huecos que Franco no vio (cada una validada en la Biblioteca de Anuncios de los mercados grandes), da veredicto VERDE/AMARILLO/ROJO, investiga a fondo a los 3 mejores competidores, angulos, foros y mercados, y elige donde lanzar. Solo investiga: nunca lanza, nunca gasta en Meta.
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py investigacion oferta-precios --pieza skill-investiga-oferta` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


> Antes de producir, nombra las herramientas y tecnicas que usaria el mejor profesional de este rubro para esta pieza y usalas; no actues un personaje.
> REVISION ADVERSARIA + JUEZ (Franco 2026-12-11), antes de dar el veredicto VERDE: lanzar 3 agentes en paralelo (model sonnet, effort high), cada uno intentando demostrar que el veredicto VERDE (datos, competencia, mercado elegido) esta mal: uno por oferta/promesa, uno por landing/checkout, uno por anuncios/compliance. Un agente juez decide que criticas son validas; las validas vuelven al constructor y el trabajador decide si las aplica. No reemplaza a los auditores existentes ni frena a Franco.


# investiga-oferta (Franco, 2026-12-08)

Franco escribe pocas palabras ("investiga libro de oraciones para dormir"). Claude hace todo solo, sin preguntar, y devuelve: veredicto con numeros + (si gana) el prompt final.
Nunca lanza, nunca crea tiendas ni campanas, nunca gasta en Meta. Gasta solo creditos de busqueda (Firecrawl: si se acaban, `py -3 ~/herramientas/firecrawl-rotar.py`; si las 9 cuentas estan en 0, NO frenar: seguir solo con ads_library_search (conector Meta) + WebSearch + Playwright, nunca Facebook por navegador, nunca crear cuentas ni pagar; Franco 2026-12-12, [[ficha-regla-investigacion]]).

## RECOMENDACIONES DE ACIERTO (Franco 2026-12-12; peso ALTO en el puntaje, NO regla dura, nunca bloquean)
- P1: pesa mucho a favor que en ESE pais un competidor lleve 30+ dias con 10+ anuncios activos y haya 3 vendedores distintos (medirlo en el pais donde se lanzaria, no solo en los grandes).
- SUBNICHO CON DEMANDA PROBADA Y COMPRADOR CON PLATA (Franco 2026-12-12): tambien el que llega en el pedido de modelar (sin evidencia = angulo del competidor, fuente en modelo.md); todo subnicho que se sugiera de una oferta ganadora se basa en datos de lo que ya se compra (anuncios activos de ese angulo/subnicho en la Biblioteca, 2+ vendedores o anuncio vivo 30+ dias, o ventas propias), nunca por ocurrencia; y apunta a gente con plata que paga por resolver un problema urgente (duenos de casa, profesionales en ejercicio, padres, jubilados con ahorro, dueños de negocio), nunca a publicos sin plata (estudiantes, desocupados). Sin evidencia = se usa el angulo probado del competidor. Cada subnicho sugerido lleva su evidencia (fuente). [[ficha-regla-investigacion]]
- P2: en el lote, priorizar subnichos/angulos de lo que ya vendio (Sabiduria Oculta, Biblia Etiope, Tablas y Bocados) en sus mercados con compradores; Navidad/estacion esta funcionando: no penalizarla.
- P5: antes de puntuar, leer la etiqueta `diagnostico` de ofertas parecidas en _staging/torre/ofertas.json y el banco ("no interesó" = cambiar angulo/gancho; "landing no convenció" = mirar Clarity/landing; "precio/checkout no cerró" = precio/checkout, no el nicho). Fuente: [[ficha-regla-investigacion]].
- VENTAS: toda venta o ROAS real se mira cruzando Impultienda Y Meta (y Utmiflow, Stripe/Impul Pay si hay); si no coinciden, conciliar tienda por tienda antes del veredicto (Franco 2026-12-12).

## Carpeta
`_staging/investiga-<slug>-<YYYY-MM-DD>/` (fecha de `py -3 ~/herramientas/hoy.py`). Todo lo grande va a archivo (regla 54); al chat solo el resumen.
Archivos: `variantes.md`, `biblioteca.md`, `veredicto.md`, `competidores.md`, `angulos.md`, `voz-cliente.md`, `mercados.md`, `PROMPT-FINAL.md`.

## Paso 0: el cerebro primero (regla 35, 53)
- `py -3 ~/herramientas/consultar-cerebro.py <2-3 palabras del nicho>`.
- Grep del nicho en 02-notas, 04-lecciones/INDEX.md y [[tabla-rendimiento-por-mercado]]: ya lo vendimos? donde rindio? que fallo?
- Si ya hay una oferta nuestra del nicho: decirlo en el veredicto (puede ser clonar/replicar, no modelar).

## Paso 0b: AMPLIAR LA IDEA (Franco, 2026-12-08, regla dura)
La idea de Franco es el PUNTO DE PARTIDA, no el limite. Ej: "insuficiencia cardiaca" -> no quedarse ahi. Antes de buscar, abrir el arbol de posibilidades en `variantes.md` (minimo 15 variantes, 10+ subnichos):
- Condiciones vecinas y la causa/consecuencia (hipertension, colesterol, arritmia, piernas hinchadas, post-infarto, corazon debil).
- Subnichos por AVATAR (edad, sexo, el que lo sufre vs el familiar que lo cuida, recien diagnosticado vs cronico).
- Subnichos por DESEO o momento (recetas/dieta, ejercicios suaves, dormir, ansiedad, bajar la medicacion con su medico, vivir mas anos).
- Formatos (recetario, plan de X dias, guia, rituales/oraciones, quiz) y mecanismos (alimentos, respiracion, habitos).
- Como lo busca la gente (sinonimos, palabras de la calle, en cada idioma grande).
- HUECOS: lo que la gente pide en foros/comentarios y casi nadie vende.
Cada variante se valida en el Paso 1 con la MISMA vara (no de memoria). La idea original va siempre primera.

## Paso 1: Biblioteca de Anuncios en los MERCADOS GRANDES (Franco 2026-12-08)
Primero los grandes, porque ahi esta la prueba de que el nicho vende: Estados Unidos (EN), Brasil (PT), Espana + LatAm (ES), Francia (FR), Alemania (DE), Italia (IT). Despues, si hace falta, otros.
- Usar la skill `espia-ofertas` (sus URLs de filtros, dos ejes, regla de 3 anunciantes, web vs WhatsApp/DM, descarta VSL) y en paralelo el agente `buscador-anuncios-ganadores-ps` (regla 54: agentes en una tanda, salida a archivo).
- Palabras clave en el idioma de cada mercado (3-5 variantes por idioma, sinonimos y como lo dice la gente), para la idea original Y para cada variante del Paso 0b (agentes en paralelo por grupo de variantes).
- Lo que aparezca en la Biblioteca que no estaba en el arbol (anunciantes del nicho vendiendo otra cosa) se suma como variante nueva: la Biblioteca tambien descubre huecos.
- Solo productos digitales low-ticket (ebook/guia/curso corto). Meta via Biblioteca de Anuncios SIN login o ads_library_search (regla SEGURIDAD META: nunca login en Facebook por script).
- Anotar por anunciante: pais, idioma, anuncios activos, dias activo del mas viejo, canal (web/DM), link landing, precio, formato.
- PROBLEMA, NO SOLO PRODUCTO (Franco 2026-12-11, [[decisiones-franco-videos-impultienda-y-ofertas-2026-12-11]] D11): en la Biblioteca buscar tambien el DOLOR; libros fisicos, juegos o cursos que se venden para ese problema SUMAN puntaje (senal de hambre) pero nunca validan solos: la compuerta sigue siendo productos digitales con anunciantes reales en Meta.

## Paso 2: VEREDICTO (la vara, Franco 2026-12-08)
Se da para la idea original Y para cada variante: tabla en `variantes.md` (variante | anunciantes | anuncios activos | dias | competencia | VERDE/AMARILLO/ROJO), ordenada de mejor a peor. Si una variante le gana a la idea original, decirlo y recomendar esa (regla 10: la decision es de Franco; la original se informa igual).
- VERDE GANADORA: 3+ anunciantes DISTINTOS, cada uno con 10+ anuncios activos y 30+ dias corriendo, vendiendo por WEB.
- AMARILLO DUDOSA: hay competidores pero no pasan todos los filtros. Decir que falta y proponer 1-3 nichos vecinos que SI pasen (buscarlos de verdad, no de memoria).
- ROJO NO GANADORA: decirlo claro con el motivo y los numeros, "no invertir". Proponer 1-3 alternativas vecinas verificadas.
OBLIGATORIO (Franco, 2026-12-10): con AMARILLO o ROJO, buscar en el MISMO turno nichos cercanos en la Biblioteca hasta dar con 1-3 en VERDE (con sus numeros); nunca cerrar con "no lanzar" sin esa busqueda ni ofrecerla como opcional. Firecrawl sin creditos = rotar y seguir.
Rojo o amarillo sin alternativa verde (tras esa busqueda real) = termina aca. Verde = sigue con la MEJOR verde (original o variante); las otras verdes quedan listadas como proximas ofertas.

## Paso 3: a fondo, solo si es VERDE (agentes en paralelo)
1. Funnel hacking de los 3 MEJORES (mas anuncios x mas dias): agente `modelo-espia` sobre cada uno -> anuncios, landing, checkout, bumps, postcompra, precios, bonos, garantia. Cero texto literal. Si una landing se ve floja para lo que escala: skill `cloaker-xray`.
2. Angulos (Franco 2026-12-08: siempre con datos y masivo): listar los angulos de TODOS los anunciantes encontrados y contar cuantos anuncios y dias tiene cada uno. Salida en `angulos.md`:
   - angulos SATURADOS (todos lo usan: funciona pero compite),
   - angulos GANADORES con mas volumen (anuncios x dias),
   - angulos VACIOS para destacarnos: dolores y deseos que aparecen fuerte en la voz del cliente y que casi ningun anuncio usa.
   Cada angulo con su numero (anuncios, dias, anunciantes) y la fuente.
3. Voz del cliente: skill `voz-cliente` (30+ citas verificadas) en foros, Reddit, Quora, reseñas de Amazon/Goodreads, comentarios de los anuncios y TikTok, en los idiomas grandes. Quejas de los productos de la competencia = lo que el nuestro hace mejor.
4. Ganchos: los TikTok del nicho con mas likes (regla 57/59), fuente anotada.
5. Que les falta: huecos de los 3 competidores (bonos debiles, sin plazo, promesa vaga, mal postcompra, sin metodo nombrado) -> como la nuestra es MEJOR.
6. Si el formato ganador es quiz, anotarlo (el prompt llevara "con quiz"). Si la investigacion lo justifica, sugerir M1.

## Paso 4: DONDE LANZAR (despues del veredicto verde)
- Para cada mercado donde lanzariamos (los de [[cpm-paises-meta-donde-lanzar-2026-11-14]], Rumania primero, y los de [[tabla-rendimiento-por-mercado]]): buscar la oferta en la Biblioteca de ese pais e idioma. Cuantos competidores hay? (0 = oceano azul pero sin prueba; muchos = prueba pero mas competencia).
- Cruzar: CPM del pais, poder de compra, rendimiento historico nuestro en ese mercado y en nichos parecidos, idioma, y regla de pasarela [[regla-impulpay-o-stripe-por-pais]].
- Elegir 1-2 paises (2do solo si comparte idioma; al ganar se escala a paises concretos, idioma recien con 15-20 mercados nuevos (referencia), Franco 2026-12-10) con el motivo en numeros. Tabla corta en `mercados.md`.

## Paso 5: PROMPT FINAL (`PROMPT-FINAL.md` y pegado en el chat dentro de un bloque de codigo)
Debe arrancar con "modela" (y "con quiz" / "M1" si corresponde) y traer TODO lo que el otro chat necesita, cumpliendo CLAUDE.md:
```
modela <nombre corto en espanol> en <pais(es)> [con quiz] [M1]
Variante elegida: <original o variante del Paso 0b> | Otras verdes para despues: <...>
Competidores a modelar (los 3 mejores), CADA UNO con link de la Biblioteca de Anuncios (pais + view_all_page_id) + link de la landing + anuncios activos y dias (Franco 2026-12-02: sin la Biblioteca el prompt es "escaso"): <biblioteca1> <landing1> | <biblioteca2> <landing2> | <biblioteca3> <landing3>
Nombre: <nombre en idioma del mercado> (traduccion: ...)
Promesa (con plazo, regla PROMESA CON TIEMPO): <...> (traduccion: ...)
Pais e idioma: <...>  | Motivo: <numeros del Paso 4>
Avatar: <...>
Mecanismo con nombre: <...>
Angulo principal: <ganador con datos> | Angulo para destacarnos: <vacio con datos>
Que hacemos MEJOR que ellos: <huecos del Paso 3.5>
Bonos sugeridos: <...>
5 bumps + 4 upsells + 4 downsells sugeridos (ticket >= 1,5x, meta 100 USD): <...>
Ganchos de video (TikTok del nicho, con fuente): <...>
Citas reales del cliente (5-10): <...>
Precio: lo fija Claude con metodo Luca (D5), front 17,99-19,99 USD en moneda local (minimo 17,99 nueva, 19,99 ganadora; excepcion India/Filipinas 12,99; Franco 2026-12-11).
Presupuesto: 15 USD/dia CBO, inicio manana 00:00 AR. Campana en TESTEOS GLOBAL act_<CUENTA_META> (S/O: ESCALA GLOBAL S/O).
Pruebas: <tabla anunciante | pais | anuncios activos | dias>
Carpeta de la investigacion: _staging/investiga-<slug>-<fecha>/
```
Reglas del prompt: nombre y promesa en el idioma del mercado con traduccion al lado; nombre corto si la promesa pasa ~60 caracteres; nada de nombres/handles de terceros fuera de los links (privacidad); el otro chat sigue modelar-oferta + lanzar-oferta tal cual (este prompt no reemplaza sus reglas).

## Paso 6: BANCO DE IDEAS (Franco 2026-12-10, regla dura)
- GANADORA = MUCHOS SUBNICHOS (Franco 2026-12-11, [[decisiones-franco-videos-impultienda-y-ofertas-2026-12-11]] D7): toda oferta ganadora (ROAS real >=1,8) se modela a si misma para otros subnichos (mismo producto base, otra landing, angulo, avatar y anuncios) donde no se probo o no funciono; cada subnicho va como fila al banco de ideas.
La idea investigada Y cada variante del Paso 0b (verde, amarilla o roja; le guste o no a Franco) queda como fila en `02-notas/banco-de-ideas-de-ofertas.md` (UPDATE si ya esta: estado, puntaje, semaforo, dato con numeros, que dijo Franco). Nunca se borra una fila. Sin nombres ni links de competidores.

## Respuesta a Franco (regla 66, simple)
1. Veredicto en una linea (VERDE/AMARILLO/ROJO) + los numeros (competidores, anuncios, dias).
1b. Lo que encontre AMPLIANDO: las 3-5 mejores variantes/huecos con su veredicto y numeros (tabla corta); si una supera la idea original, decirlo primero.
2. Si VERDE: donde lanzar y por que (1-2 lineas), angulo con el que nos destacamos (1 linea), y el PROMPT FINAL en bloque de codigo para copiar.
3. Si no: por que no y las alternativas verificadas.
Al diario: una linea con el veredicto y la carpeta.

- FIRECRAWL SIN EXCUSAS (Franco 2026-12-12): si el MCP de Firecrawl da sin creditos pero el rotador muestra cuentas con saldo, usar `py -3 ~/herramientas/firecrawl-api.py scrape|map` (API directa, rota sola); nunca entregar landing, precio u oferta "sin verificar" ni analisis superficial: se resuelve antes o se le piden cuentas a Franco. [[ficha-regla-investigacion]]

- MODELAR CON CIENCIA (Franco 2026-12-12): todo prompt de "modela X" lleva lo medido del competidor (landing, pago, paginas, bonos, precio, bumps, postcompra, anuncios por pais) con fuente + la orden de re-medir, calcular AOV del competidor y break even con el precio propio; nivel profesional editorial. [[2026-12-12-modelar-con-datos-desarme-profundo]]

- INVESTIGAR A FONDO TODA IDEA (Franco 2026-12-18): toda idea de oferta que diga Franco se analiza y se crea siempre; antes de armarla, investigar el PROBLEMA del avatar en todos lados (foros, Reddit, YouTube, TikTok, Biblioteca de Anuncios del tema y de temas vecinos) hasta saber que vende realmente y cual es el angulo mas ganador, con datos y fuente; ROJO en la Biblioteca no frena una idea que Franco quiere lanzar: va como oferta NUEVA con investigar-mercado + voz-cliente completos. [[ficha-regla-investigacion]]
