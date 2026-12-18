---
type: ficha-regla
created: 2026-12-11
version: 2026-12-11
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "CLAUDE.md vigente, literal (generar-fichas.py v2); texto largo en [[claude-md-texto-completo-2026-12-11]]"
aliases: [Ficha Investigacion de ofertas y mercados]
---
# Ficha de reglas: Investigacion de ofertas y mercados

## Punto clave
Reglas operativas de investigacion de ofertas y mercados, LITERAL de CLAUDE.md; cada regla vive en UNA sola ficha. Manda lo vigente.
Cambiar una regla = CLAUDE.md + su ficha (propagar-regla.py). Historia y texto largo: [[claude-md-texto-completo-2026-12-11]].

## Reglas

### Vigentes (2026-10-31): leer esto primero
- MODELAR (Franco, 2026-11-20): "modela X + link" = skill modelar-oferta (modelo-espia -> _staging/<oferta>/modelo.md -> lanzar-oferta modo MODELAR); cero texto literal del competidor. Nombre corto (2026-11-29): promesa >~60 caracteres = nombre de 3-7 palabras; la promesa va de subtitulo y H1.
- PROMESA, MAGIC Y STACK (Franco, 2026-12-11): promesa = "logra <resultado medible> en <tiempo> mediante <metodo con nombre>" + subpromesa; nombre corto con MAGIC; cada bono mata una objecion real; stack 4-10x el precio (3 bonos de la 56). [[decisiones-franco-videos-impultienda-y-ofertas-2026-12-11]]
- VISION RECTORA (Franco, 2026-12-11): Claude como maquina que genera dinero sola en loops y se mejora cada dia con autocapacitacion. [[vision-franco-maquina-10-de-10-2026-12-10]]
- BANCO DE IDEAS (Franco, 2026-12-10): toda idea de oferta va como fila a [[banco-de-ideas-de-ofertas]] con puntaje por datos; nunca se borra, solo cambia de estado.
- FIRECRAWL (Franco, 2026-11-20; 2026-12-12): 9 cuentas (5 sumadas 2026-12-12); "sin creditos" = `py -3 ~/herramientas/firecrawl-rotar.py`; si las 9 estan en 0, la investigacion NO se frena: sigue sola con ads_library_search (conector Meta) + WebSearch + Playwright (nunca Facebook por navegador); nunca crear cuentas ni pagar. Aviso URGENTE por Telegram si el total baja de 300 (`firecrawl-rotar.py --alerta 300`, tarea 01:00). [[firecrawl-cuentas-y-rotacion]]
- RECOMENDACIONES DE ACIERTO (Franco, 2026-12-12; NO son regla dura: "a tener en cuenta mas todavia que todo el resto", peso alto en el puntaje, nunca bloquean):
  - P1: pesa mucho a favor que en ESE pais un competidor lleve 30+ dias con 10+ anuncios activos y haya 3 vendedores distintos.
- SUBNICHO CON DEMANDA PROBADA Y COMPRADOR CON PLATA (Franco 2026-12-12): tambien el que llega en el pedido de modelar (sin evidencia = angulo del competidor, fuente en modelo.md); todo subnicho que se sugiera de una oferta ganadora se basa en datos de lo que ya se compra (anuncios activos de ese angulo/subnicho en la Biblioteca, 2+ vendedores o anuncio vivo 30+ dias, o ventas propias), nunca por ocurrencia; y apunta a gente con plata que paga por resolver un problema urgente (duenos de casa, profesionales en ejercicio, padres, jubilados con ahorro, dueños de negocio), nunca a publicos sin plata (estudiantes, desocupados). Sin evidencia = se usa el angulo probado del competidor. Cada subnicho sugerido lleva su evidencia (fuente). [[ficha-regla-investigacion]] Vale tambien para el subnicho escrito en el prompt de Franco o en el pedido al trabajador: es idea suelta, se mide igual; si ya se armo con el, corregir antes de lanzar.
  - P2: en el lote, priorizar subnichos/angulos de lo que ya vendio (Sabiduria Oculta, Biblia Etiope, Tablas y Bocados) en sus mercados con compradores; Navidad/estacion esta funcionando: no penalizarla.
  - P5: a los 3 dias cerrados, cada oferta perdedora lleva etiqueta de por que perdio: "no interesó" (CTR/clics bajos), "landing no convenció" (clics y visitas sin ventas; mirar Clarity), "precio/checkout no cerró" (iniciaron pago sin comprar). La escribe `ofertas_datos.py` en ofertas.json (campo diagnostico) y en la columna "Que dijo Franco"/dato del banco; investiga-oferta la lee antes de puntuar.
  - No se agrega: frenar estacion ni prohibir clonar no ganadoras.
- M1 (Franco, 2026-11-27): solo si Franco escribe "M1" con "lanza/modela X": oferta basada en los 4 libros [[regla-m1-libros-de-ventas]]; se marca M1 o NORMAL en [[registro-pruebas-meta-ads]].
- QUIZ (Franco, 2026-11-27): solo con "con quiz" = skill quiz-landing (quiz + venta en la misma landing, nunca el de Impultienda); molde test-atasament-anxios. [[referencias-quizzes-ganadores-para-modelar]]

### Reglas duras
35. Antes de responder, mirar lo que ya existe (Franco, 2026-10-23): cerebro, skills, herramientas, conectores y otros chats; decir de donde salio; si Franco y el cerebro chocan, manda Franco. [[2026-10-16-lo-hecho-en-otros-chats-se-busca-antes-de-decir-que-no-esta]]
53. El cerebro se nutre de si mismo (Franco, 2026-11-09): antes de actuar `consultar-cerebro.py <2-3 palabras>`; despues "APRENDIZAJE: <regla general>"; al cerrar `sintesis-cerebro.py`. [[cerebro-que-se-nutre-de-si-mismo]]

## Tambien aplican (viven en otra ficha)
- ver ficha-regla-bot-escala: LUCA
- ver ficha-regla-clonar: SUGERIR ESCALA O REPLICA

## Notas de detalle
- [[decisiones-franco-videos-impultienda-y-ofertas-2026-12-11]] [[vision-franco-maquina-10-de-10-2026-12-10]] [[banco-de-ideas-de-ofertas]] [[firecrawl-cuentas-y-rotacion]] [[regla-m1-libros-de-ventas]] [[registro-pruebas-meta-ads]] [[referencias-quizzes-ganadores-para-modelar]] [[2026-10-16-lo-hecho-en-otros-chats-se-busca-antes-de-decir-que-no-esta]] [[cerebro-que-se-nutre-de-si-mismo]]

- FIRECRAWL SIN EXCUSAS (Franco 2026-12-12): si el MCP de Firecrawl da sin creditos pero el rotador muestra cuentas con saldo, usar `py -3 ~/herramientas/firecrawl-api.py scrape|map` (API directa, rota sola); nunca entregar landing, precio u oferta "sin verificar" ni analisis superficial: se resuelve antes o se le piden cuentas a Franco. [[ficha-regla-investigacion]]

- MODELAR CON CIENCIA (Franco 2026-12-12): todo prompt de "modela X" lleva lo medido del competidor (landing, pago, paginas, bonos, precio, bumps, postcompra, anuncios por pais) con fuente + la orden de re-medir, calcular AOV del competidor y break even con el precio propio; nivel profesional editorial. [[2026-12-12-modelar-con-datos-desarme-profundo]]

- INVESTIGAR A FONDO TODA IDEA (Franco 2026-12-18): toda idea de oferta que diga Franco se analiza y se crea siempre; antes de armarla, investigar el PROBLEMA del avatar en todos lados (foros, Reddit, YouTube, TikTok, Biblioteca de Anuncios del tema y de temas vecinos) hasta saber que vende realmente y cual es el angulo mas ganador, con datos y fuente; ROJO en la Biblioteca no frena una idea que Franco quiere lanzar: va como oferta NUEVA con investigar-mercado + voz-cliente completos.
