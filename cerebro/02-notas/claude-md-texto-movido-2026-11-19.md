---
- 2026-12-18 regla 61: subtitulos de video nuevos a mitad de pantalla (Franco), unico cambio al formato. [[ficha-regla-videos-creativos]]
type: nota
created: 2026-11-19
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-19 (Franco: simplificar sin perder nada)"
---

# CLAUDE.md: texto movido y cambios del 2026-11-19

## Punto clave
Aca queda TEXTUAL todo lo que se acorto o cambio en CLAUDE.md el 2026-11-19 (reglas 29, 43, 47 completas y cada frase reemplazada). Nada se perdio; CLAUDE.md conserva la regla corta y apunta aca.

Respaldo completo previo: _staging/respaldo-2026-11-19/CLAUDE.md.bak (temporal; esta nota es la copia durable).

## Cambio 1
ANTES:
```
29. CORTE EN BREAK EVEN EXACTO (Franco, 2026-10-23; 2026-11-14: el corte por perdida de ~15 USD y el CPA sin compra quedan DEROGADOS por D33 final: se apaga a las 48 h sin ganancia y por los 3 dias cerrados; el break even sigue siendo la vara de "ganancia"). Se corta ANTES, en el punto de equilibrio, no
   despues de perder. Break even medido con las comisiones reales de Shopify Payments (muestra de
   39 pedidos de Emprende Global): procesamiento 4.7% de la venta + contracargos (tasa x (venta +
   15 USD)) = factor neto ~0.90-0.915. ROAS de equilibrio por campana = 1/factor = 1.10-1.12 (se
   usa 1.12); con costos fijos de apps (~216 USD/mes en Emprende Global) el profit real exige
   ROAS ~1.20. En CPA: CPA de equilibrio = ticket promedio x factor neto = ~20 USD (espanol) y
   ~24 USD (frances). Regla: se pausa el conjunto/campana cuando gasto >= ingreso REAL x factor
   neto (profit estimado <= 0) y el gasto ya pasa de ~15 USD; o cuando gasto >= 1 CPA de
   equilibrio sin ninguna compra. Se mide con la venta REAL de Shopify (UTM), no con el numero
   de Meta (ver Vigentes: la verdad es Shopify). EXCEPCION puntual: metricas que "vuelan" (CTR >= 4%, costo por carrito
   <= 5 USD, inicios de pago en subida, compras acercandose) permiten hasta 2 CPA de equilibrio;
   Claude lo declara en el diario con los numeros que lo justifican.
```
AHORA:
```
29. CORTE EN BREAK EVEN (Franco, 2026-10-23; 2026-11-14: corte por perdida ~15 USD y CPA sin compra DEROGADOS por D33: se apaga a las 48 h sin ganancia y por los 3 dias cerrados). Vigente: la "ganancia" se mide con la venta REAL (Impultienda/Shopify, UTM) x factor neto ~0.90-0.915 (procesamiento 4.7% + contracargos); ROAS de equilibrio 1.12, con costos fijos de apps ~1.20. Metricas que "vuelan" (CTR>=4%, costo por carrito<=5 USD, inicios de pago en subida) permiten hasta 2 CPA de equilibrio, declarado en el diario. Detalle y CPA de equilibrio: [[claude-md-texto-movido-2026-11-19]].
```

## Cambio 2
ANTES:
```
43. NAVEGADOR DE TRABAJO: SE CIERRAN SOLO LAS PESTANAS PROPIAS, NUNCA EL NAVEGADOR (Franco, 2026-11-19; reemplaza
   la version del 2026-10-26). Al terminar una tarea, Claude cierra SOLO las pestanas que abrio esa tarea (ojos.py
   pestanias antes y despues). PROHIBIDO matar chrome.exe o cerrar la ventana del Chrome de trabajo (puerto 9333): otro
   chat o tarea puede estar usandolo (2026-11-19 se cerraron pestanas de Gmail ajenas al matar el proceso).
   Varios chats o tareas programadas a la vez: cada uno se ocupa SOLO de lo suyo y respeta lo que hace el otro; nunca
   se interrumpe, cierra ni navega una pestana ajena. La ventana se cierra recien cuando NO queda ningun chat ni tarea
   usandola; con uno solo trabajando, queda abierta normal.
   UNA sola ventana del Chrome de trabajo por vez (Franco, 2026-10-31): tareas en paralelo = pestañas
   dentro de esa ventana; nunca ventanas nuevas ni Playwright aparte (no tiene la sesion de Shopify).
   Franco (2026-10-31): la ventana NUNCA aparece en su pantalla. Se abre SOLO con
   ~/herramientas/chrome-trabajo/abrir-oculto.ps1 (fuera de pantalla, minimizada). Sin --headless (Shopify lo bloquea).
   [[2026-10-13-operar-admin-shopify-desde-chrome]]
```
AHORA:
```
43. NAVEGADOR DE TRABAJO (Franco, 2026-11-19; en lo operativo manda la 69). Se cierran SOLO las pestanas propias; PROHIBIDO matar chrome.exe o cerrar la ventana del Chrome de trabajo (9333); una sola ventana, tareas paralelas = pestanas; la ventana nunca aparece en pantalla de Franco (sin --headless, Shopify lo bloquea); nunca se toca una pestana ajena. Texto completo: [[claude-md-texto-movido-2026-11-19]]. [[2026-10-13-operar-admin-shopify-desde-chrome]]
```

## Cambio 3
ANTES:
```
47. PESTANIAS DEL NAVEGADOR DE TRABAJO (Franco, 2026-10-31). Cada pestana de captura se cierra al
   terminar su captura; queda abierta SOLO la que se esta mostrando. Al cerrar la tarea, `ojos.py pestanias`
   debe devolver solo lo que no abrio la tarea. Sin esperas ni capturas extra para cerrar: es cerrar y seguir.
   [[2026-10-31-portada-sin-promesa-ni-producto-y-pestanias-abiertas]]
```
AHORA:
```
47. PESTANIAS (Franco, 2026-10-31; manda la 69). Cada pestana de captura se cierra al terminar; queda abierta solo la que se muestra. Texto completo: [[claude-md-texto-movido-2026-11-19]]. [[2026-10-31-portada-sin-promesa-ni-producto-y-pestanias-abiertas]]
```

## Cambio 4
ANTES:
```

54. POSTCOMPRA SIEMPRE
```
AHORA:
```

71. POSTCOMPRA SIEMPRE (antes "54" repetida; los agentes que citan "regla 54" para postcompra = esta)
```

## Cambio 5
ANTES:
```
1 campana, 1 conjunto, 5 anuncios; jamas se renuevan creativos solos.
```
AHORA:
```
1 campana, 1 conjunto, N anuncios (ficha vigente: 1-1-3); jamas se renuevan creativos solos (rehacer lo que no sirve: regla 65).
```

## Cambio 6
ANTES:
```
1 conjunto, 5 anuncios.
```
AHORA:
```
1 conjunto, N anuncios (ficha vigente: 1-1-3).
```

## Cambio 7
ANTES:
```
Test 25 USD por campana y oferta
```
AHORA:
```
Test 15 USD/dia por campana y oferta (2026-11-14; antes 25 USD)
```

## Cambio 8
ANTES:
```
- Reglas 1-17, 19-23, 25 (d), 26-28, 31-37, 41, 43, 46-47: vigentes sin cambios.
```
AHORA:
```
- Reglas 1-17, 19-23, 25 (d), 26-28, 31-37, 41, 46: vigentes (43 y 47 las ordena la 69; 14, 29, 44 y 61 con las precisiones de su texto).
```

## Cambio 9
ANTES:
```
se sabe; el detalle va a la nota, no al chat.
```
AHORA:
```
se sabe; el detalle va a la nota, no al chat.
   Precedencia (2026-11-19): 21 y 49 fijan el techo de largo; 33 (panel al abrir), 35 (procedencia) y 53 (APRENDIZAJE) suman UNA linea cada una; la 66 manda el estilo simple y su plantilla solo cuando se le pide algo a Franco.
```

## Cambio 10
ANTES:
```
sigue valiendo "prepara y muestra".
```
AHORA:
```
sigue valiendo "prepara y muestra". Escalar o replicar por senal ya es orden vigente (Vigentes, D32-D38).
```

## Cambio 11
ANTES:
```
no alcanza con la nota: pedime que lo confirme.
```
AHORA:
```
no alcanza con la nota: pedime que lo confirme (los PRECIOS no entran aca: los fija Claude, ver Vigentes).
```

## Cambio 12
ANTES:
```
fuera del tope
```
AHORA:
```
fuera del presupuesto que fija Franco
```

## Cambio 13
ANTES:
```
testimonios ni contadores de urgencia inventados.
```
AHORA:
```
testimonios inventados ni contadores de urgencia inventados (el unico es el de 15 min de la regla 44).
```

## Cambio 14
ANTES:
```
58. TRES ORDER BUMP PRE-COMPRA EN TODA OFERTA
```
AHORA:
```
58. TRES ORDER BUMP PRE-COMPRA EN TODA OFERTA NUEVA (clones: regla 70)
```

## Cambio 15
ANTES:
```
61. FORMATO DE EDICION DE VIDEO: OBLIGATORIO EN TODA OFERTA
```
AHORA:
```
61. FORMATO DE EDICION DE VIDEO: OBLIGATORIO EN TODA OFERTA NUEVA (clones: regla 70)
```

## Cambio 16
ANTES:
```
sello de marca abajo a la derecha
```
AHORA:
```
sello (portada en miniatura, regla 64) abajo a la derecha
```

## Cambio 17
ANTES:
```
se mantienen playwright,
```
AHORA:
```
se mantienen playwright (instalado; para trabajo no se usa: regla 69),
```

## Cambio 18
ANTES:
```
- Ventas: la verdad es Shopify/Impultienda. Cada dia se concilia pedidos con utm_source=facebook contra
  compras de Meta; si difieren, manda Shopify y se anota la causa.
```
AHORA:
```
- Ventas (Franco, 2026-11-19): la verdad es SOLO Impultienda, hoy y en el futuro; ninguna oferta vende ya por Shopify (solo se mira por reclamos o contracargos de ventas viejas). Cada dia se concilia pedidos con utm_source=facebook contra
  compras de Meta; si difieren, manda Impultienda y se anota la causa.
```

## Cambio 19
ANTES:
```
ficha vigente: 1-1-3)
```
AHORA:
```
ficha vigente: 1-1-3 hasta que Franco diga 1-1-5)
```

## Cambio 20
ANTES:
```
la verdad de ventas sigue siendo Shopify/Impultienda
```
AHORA:
```
la verdad de ventas es Impultienda
```

## Cambio 21
ANTES:
```
con la venta REAL (Impultienda/Shopify, UTM)
```
AHORA:
```
con la venta REAL (Impultienda, UTM)
```

## Cambio 22
ANTES:
```
estructura de 6 bloques: promesa, dolores, beneficios,
   presentacion con un unico boton, garantia, bonos
```
AHORA:
```
estructura de 8 bloques desde 2026-11-13: promesa con imagen del producto, dolores, imagen de oferta general, beneficios, carrusel del producto por dentro,
   presentacion con un unico boton, garantia de 7 dias, bonos; ver [[checklist-landing-terminado]]
```

## Cambios de la segunda tanda (Franco respondio en el chat el 2026-11-19)
## Cambio 100
ANTES:
```
13. ESTE CEREBRO ARRANCA VACIO A PROPOSITO. Trae la arquitectura (reglas, comandos,
   skills, herramientas), no el conocimiento de nadie: el contenido lo pone el dueno.
   Las skills citan notas, lecciones y rutas del sistema donde se crearon
   (~/cerebro/02-notas/..., ~/fuentes/desarmes/..., lecciones con fecha). Si lo que
   cita no existe aca: NO lo busques, NO lo reconstruyas, NO lo inventes. Segui con
   lo que dice la skill, y si lo que falta es un dato del negocio, preguntaselo al
   dueno. Cuando una skill habla de "la casa" o de una operacion real, es el sistema
   donde se creo: aca el criterio es del dueno de este cerebro.
```
AHORA:
```
13. NO APLICAR (Franco, 2026-11-19: ya no vale; el cerebro tiene contenido propio y las skills citan notas que SI existen aca). Texto original en [[claude-md-texto-movido-2026-11-19]].
```

## Cambio 101
ANTES:
```
Hasta que este conectado, Chrome
   de trabajo con las protecciones de la leccion 2026-10-13. 
```
AHORA:
```
El MCP ya esta conectado (la parte de Chrome de trabajo
   "hasta que este conectado" NO APLICAR, 2026-11-19; texto en [[claude-md-texto-movido-2026-11-19]]). 
```

## Cambio 102
ANTES:
```
Plugins sin uso en 15 dias: desactivados (superpowers, context7,
   claude-code-setup, frontend-design, code-review, watch). MCP: se mantienen playwright (instalado; para trabajo no se usa: regla 69), firecrawl (perplexity: sin uso real y sin cuota, Franco lo borra 2026-11-09)
   y los conectores de claude.ai usados en 15 dias; serena se saco. Revisar cada 30 dias.
```
AHORA:
```
Plugins sin uso en 15 dias: desactivados; lista y MCP de ese dia (NO APLICAR como estado actual, 2026-11-19): [[claude-md-texto-movido-2026-11-19]]. Playwright no se usa para trabajo (regla 69). Revisar cada 30 dias.
```

## Cambio 103
ANTES:
```
(nada de FAQ,
   "como funciona", testimonios extra)
```
AHORA:
```
(nada de "como funciona" ni testimonios extra; un FAQ
   opcional SOLO despues del bloque 8 y solo si aporta, Franco 2026-11-19)
```

## Cambio 104: comision real medida (Franco pidio medirla, 2026-11-19)
Datos (listar_ventas ultimos 90 dias, 8 tiendas con ventas; NL, Pressione y Notti nacieron hoy, sin medir):
- Impul Pay: 28 ordenes, 608,27 USD (84,2%). Stripe: 9 ordenes, 114,10 USD (15,8%). Total 722,37 USD. Articolazioni: 0 ventas.
- Plan Max: comision 2% por venta (ver_plan). Plan USD 59/mes; hoy en prueba gratis, proximo cobro 2026-12-14 con descuento de 59 USD (no se si queda en 0: verificar en el panel).
- Impul Pay: Whop 2,5% total (dato de Franco, no confirmado por la base de Impultienda: dice % + monto fijo sin cifra) + plan 2% = 4,5%. Si el 2,5% ya incluye el plan, seria 2,5%.
- Stripe (oficial, stripe.com/us/pricing): 2,9% + 0,30 USD, +1,5% tarjeta internacional, +1% si hay conversion, disputa 15 USD. Con ticket medio 12,68 USD: 2,9+2,4 fijo+1,5 intl+2 plan = ~8,8% (estimado: no se que parte es tarjeta internacional ni metodos locales).
- Mezcla: 0,842x4,5 + 0,158x8,8 = ~5,2% -> factor 0,948; ROAS de equilibrio 1,055 sin contracargos.
- No se: contracargos reales, cuota fija de Whop, si el post-compra paga 0,30 aparte en Stripe, costo real del plan tras el descuento.

## Cambio 105 (poda 2026-11-19, 2da tanda)
Se sacaron de CLAUDE.md: regla 13 (NO APLICAR), reglas 43 y 47 (las cubre la 69), anexo archivado, textos "NO APLICAR/DESCARTADO/DEROGADOS", seccion Skills (lista completa en _staging/skills-seccion-claude-md-2026-11-19.txt). Textos originales: git (commit 1535cc9) y arriba.
Regla 29 nueva: factor 0.948 sin contracargos; plan Unlimited 200 USD/mes desde 2026-12-14 (2% comision); Whop 2.5% = dato de Franco, doc oficial dice 2.7% + 0.30 USD (+1.5% internacional): sin confirmar.

## Cambios de reglas 2026-11-26 (log de 1 linea por cambio)
- CLAUDE.md Vigentes: NUEVO "CHECKOUT SOLO EMAIL + NOMBRE + APELLIDO" y "IMPUL PAY Y LA LLC" (la verificacion de Impul Pay no se menciona a Franco; se corrigieron 10 menciones viejas en regla-impulpay y _staging); "UNA SOLA PASARELA" ampliada con TW+HK = Impul Pay (detalle en regla-impulpay-o-stripe-por-pais, 0000); "Antes de escribir CUALQUIER cosa" ampliada a reglas (grep, UPDATE en el mismo lugar, log aqui, barrer _staging).
- Memoria: feedback-checkout-sin-telefono ampliada a direccion; sin entrada nueva en MEMORY.md (no pesa tokens).
- 2026-11-26: D30 mercado de test de ofertas nuevas Italia -> Rumania (ganadora RO ROAS>=3 todos, 2-3 GR/HU/CZ); luca_bot.py ganadora_roas_ro_todos
- 2026-11-26: ficha-lanzamiento-vigente 3 bumps -> 5+4+4 (D52).
- 2026-11-26: ESTILO DE EBOOK: via panel con Collage (no impultienda_generar_ebook), verificar el 1ro antes del lote; leccion 2026-11-26-ebook-impultienda-collage-por-panel-y-verificar-el-primero

- 2026-11-26: procedimiento-postcompra: downsell CON juego (alinea con regla 71 y leccion Ieslea RO); se derogo "downsell sin juego".
- 2026-11-27: lanzar-oferta + reglas-de-franco-para-agentes: 8 lecciones de Tipo de apego RO (2a persona, jurado sobre guion, precios/titulos literales, reparto quiz/pixel/portadas).
- 2026-11-27: lanzar-oferta + LECCIONES TEST APEGO RO (8); modelar-oferta + seccion QUIZ.
- 2026-11-27: ESTILO DE EBOOK collage siempre -> ESTILO COMPETENCIA EN VIDEOS Y EBOOKS (videos = libro >=70 %, TikTok menos, ebook realista; precios/5+4+4/landing igual). Regla 61 piso libro 50 % -> 70 %. [[regla-estilo-competencia-videos-ebooks-que-cambia-y-que-no]]
- 2026-11-27 (2): bonos/upsells siguen en collage siempre; en anuncios solo portadas de bonos; tanda = 1 clasico (molde Fegato IT) + 2 nuevos estilo competencia. [[regla-estilo-competencia-videos-ebooks-que-cambia-y-que-no]]
- 2026-11-27: modelar-oferta (seccion QUIZ) suma el molde obligatorio de quiz = [[referencias-quizzes-ganadores-para-modelar]] (Franco).
- 2026-11-27 (3): upsells NUNCA en anuncios (solo principal + portada de bonos); portada desde el 0 tambien en los 2 videos nuevos. [[regla-estilo-competencia-videos-ebooks-que-cambia-y-que-no]]
- 2026-11-27: QUIZ en la misma landing (skill quiz-landing), reemplaza tienda quiz + landing aparte; "X personas haciendo el test" permitido en quiz (Franco).
- 2026-11-27: quiz solo con "con quiz" en el pedido; testimonios y "quedan X cupos" permitidos en ofertas con quiz (Franco).
- 2026-11-27: quiz-landing: 7-9 preguntas, auto-avance, Continuar solo en multiple/datos, imagenes unicas e ilustrativas, <1 s en 4G, FOMO (Franco).
- 2026-11-27: Vigentes + AMPLIACION DE IDIOMA (campana por idioma tras 3d ROAS>=2 y 3 ventas; reemplaza el pedido de 'todas las campanas por idioma ya'). [[regla-ampliacion-de-idioma]]
- 2026-11-27: regla M1 (4 libros de ventas solo con la palabra M1) en Vigentes + nota regla-m1-libros-de-ventas + lanzar-oferta, modelar-oferta, oferta-investigador.
- 2026-11-28 aprende: checklist postcompra-constructor (2x1/3x1 = fijo 2x + 50%) y creador-creativos (edad clips, cajas, LUFS); skill lanzar-oferta bloque MAPA OCULTO RO.
- 2026-11-28: regla nueva anunciante y pagador en todo conjunto (leccion, INDEX, meta-armador, meta-auditor, procedimiento idioma).
- 2026-11-28: regla 65 suma control de cero borradores en toda la cuenta (leccion, INDEX, meta-armador, meta-auditor, meta-vigia).
- 2026-11-28 regla 69: cada pestana se cierra apenas se deja de usar (comando nuevo turnos.py cerrar), en chats, agentes, tareas y bots; nunca mientras se usa (Franco).
- 2026-11-28 tareas programadas (7 prompts en ~/herramientas): usan turnos.py (entrar/pestana/cerrar/salir); se saco 'matar chrome.exe' y abrir-oculto directo.
- 2026-11-28 VEREDICTO-FINAL a Franco tras auditar (clona/lanza/modela) en skills clonar-oferta, lanzar-oferta, modelar-oferta y molde worker IL.
- 2026-11-28: skill clonar-oferta + bloque CIERRE-<PAIS> del worker; el chat reporta solo de ahi (clon SK).
- 2026-11-29: Vigentes + CANDADO DE OFERTA (candado-oferta.py; skills modelar/lanzar/clonar).

- 2026-11-29: UNA SOLA PASARELA + tienda Argentina = solo Argentina; resto de habla hispana en tienda nueva (Franco).
- 2026-11-29: CANDADO v3 (auditoria): hook cubre Read/Bash/PowerShell/Impultienda, cualquier version de DUENO.txt, 72 h, sesion real + alias; carpeta fija al arrancar; comandos mia/tienda/liberar. Causa: prompt 'crea oferta-<slug>' tardio + ruta adivinada.
- 2026-11-29 (auditoria 1-8): escala/apagado = una sola fuente (regla 45 / luca_bot.py; se retira ROAS>=7 x2 y +20% cada 3-4 dias de Vigentes LUCA, regla 29, lanzar-oferta, meta-ads, analista-anuncios; test 25->15 USD en meta-ads y analista); bot 03:00->01:00 en Gasto; Ampliacion+BIDCAP 01:30->01:45; regla 72 con horario real; trabajador claude -p = Agent en primer plano (meta-vigia incluido); M1: libros solo los lee oferta-investigador.
- 2026-11-29: MODELAR: nombre corto (3-7 palabras) si la promesa armada pasa de ~60 caracteres; promesa completa como subtitulo y H1 (Franco).
- 2026-11-29: CBO por defecto: presupuesto en la campana en toda campana nueva/clon/ampliacion; solo BIDCAP en el conjunto (Franco). Reemplaza el "ABO" de meta-armador 3b (2026-11-25).
- 2026-11-29: regla 23: el token CAPI lo genera y carga siempre Claude con capi-token.js; se quito 'se pasa el paso al dueno'.
- 2026-11-29: AMPLIACION DE IDIOMA + excepcion orden directa (una campana con el pais dentro).
- 2026-11-29 meta-auditor compuerta 16 (segmentacion = pedido) + trampas clon espanol en clonar-oferta
- 2026-11-30: luca_bot.py suma BIDCAP 0$: campana BIDCAP prendida 24 h+ sin invertir (<1 USD) -> limite de puja +25% en sus conjuntos, presupuesto sin tocar; se repite cada madrugada 01:00 hasta que gaste (Franco).
- 2026-11-30: regla 45 BIDCAP: apagar solo con 30 USD sin ventas (dias no cuentan); con ventas como normales; escala = presupuesto x2 sin tocar puja (Franco).
- 2026-11-30: regla 72 + atencion: 2da corrida 14:30 y cuenta <mail-personal> (solo clientes), orden de Franco.
- 2026-11-30 regla CBO: se suma el caso duplicar (ads_duplicate_entity copia ABO del original) en reglas-armado-campanas-meta, skill meta-ads y meta-auditor.
- 2026-11-30: compuertas mecanicas por script (payload-meta.py verificar lee tambien degrees_of_freedom_spec; chequeo-lanzamiento.py compuertas: copy con emoji y -75% de hoy + texto largo, landing con portada en presentacion e img por bono); INDEX linea del payload dorado reemplazada por [[2026-11-30-regla-sin-script-se-repite-compuerta-mecanica]] (Franco).
- 2026-11-30: regla 70 suma FORMAS DE PAGO = Chrome de trabajo ?country=XX, firecrawl solo landing (Franco).
- 2026-11-30: QUIZ molde aprobado = test-atasament-anxios (preg 1-2 unica, 3+ multiple, 57% explicita, carga con testimonios, resultado sin relleno + tarjeta candado); en CLAUDE.md QUIZ, skill quiz-landing y referencias-quizzes (Franco).
- 2026-12-01: regla 60 francia -> CP CEREBRO <ID> (francia dada de baja por Meta); zona horaria de tiendas Europe/Paris -> America/Argentina/Buenos_Aires; inicio de campanas 00:00 AR.
- 2026-12-02: MODO HIBRIDO de trabajadores (lanzar-trabajador.ps1 + vigilar-trabajador.py, claude --bg, candado con ayudantes) reemplaza claude -p y $env:CEREBRO_DUENO en CLAUDE.md (CANDADO, vigia) y en lanzar/clonar/modelar; receta rota del 02/12 eliminada; regla Write() invalida quitada de settings.
- 2026-12-02: regla 75 nueva (todo lo que corre solo se arregla solo) y molde de simpleza agregado a la regla 66 (Franco).
- 2026-12-02: multianunciante OPT_OUT obligatorio y verificador corregido (creative_features_spec) en payload-meta.py, hook-armado-meta.py, payload-dorado y agentes meta.
- 2026-12-02 CERO INGLES: regla nueva en Vigentes + 6 agentes (constructor y auditores)

- 2026-12-02: regla 59 f musica viral del nicho; NOMBRE Y PROMESA + promesa con tiempo; regla 56 titulo de beneficios = resultado y hero con boton solo avatar de impulso (Franco).
- 2026-12-02: regla 59 f suma investigar la musica en TikTok del nicho con fuente anotada (Franco).
- 2026-12-02: Vigentes suma AVISAR ANTES de editar anuncios publicados (reinicia aprendizaje) y Secuencia/Lo mas destacado/multianunciante prohibidos verificados en cada campana nueva (Franco).
- 2026-12-02: auditoria (/auditoria): identidad de Vigentes y regla 44 pasa a Good Living Today en FB e IG (decision de Franco 2026-11-17 que CLAUDE.md no tenia).
- 2026-12-02 · INDEX 165 + clonar-oferta:203: LANZADA solo con 0 avisos resolubles (caso GB+CA)

- 2026-12-02: regla 56, se quita la excepcion 'hero con contador+boton si el avatar compra por impulso'; bloque 1 = solo promesa + libro, H1 corto + subtitulo, beneficios = resultados (Franco, landing Velas RO).
- 2026-12-02: CLAUDE.md regla 65 (control final) + 'CADA CHAT SE HACE CARGO DE SUS BORRADORES': decidir publicar/descartar con datos antes de terminar; descartes automaticos nocturnos rechazados por Franco.
- 2026-12-02: AOV piso 12 -> 17,99 USD; regla 56 sin variante hero con contador+boton (portada -> dolores). Tablas y Bocados RO+GR.
- 2026-12-02: regla 69 + BARRIDO SOLO: turnos.py cierra en cada uso las pestanas sin dueno de 20+ min, repetidas o en blanco (barrer-huerfanas); causa: scripts abrian pestanas sin anotarlas (41 abiertas).

- 2026-12-03: + Vigentes SEGURIDAD META (solo API oficial, cero navegador por script en Facebook, nunca otra cuenta tras una baja).
- 2026-12-03: SEGURIDAD META: web solo por Claude in Chrome; Chrome de trabajo nunca en Facebook.
- 2026-12-03: regla 23: token CAPI = usuario del sistema por API; capi-token.js retirado.
- 2026-12-03: reporte Telegram suma MAILS real y prohibe pedir celular Impultienda (telegram-escucha.py)
- 2026-12-03: regla dura MAILS DE CLIENTES en Vigentes + reintento automatico en atencion-diaria.ps1
- 2026-12-03: AOV/Clarity: optimizacion diaria sin parar en todas las tiendas; precios por poder adquisitivo por pais; Clarity solo cambios criticos; cada cambio a Telegram con link (CLAUDE.md linea AOV, clarity-analista, postcompra-constructor, scripts 03:00 y 03:40).
- 2026-12-03: SEGURIDAD META: Biblioteca de Anuncios por Chrome de trabajo sin login (ventana privada); borradores y apelaciones 100% API; contar borradores con Claude in Chrome.
- 2026-12-03: regla 52 y 69: Playwright SI se usa para todo lo que Claude determine mas efectivo, menos Meta (antes 'no se usa para trabajo').
- 2026-12-03: Perfil: reemplazado el 'no supongas a que se dedica' por el perfil real de Franco (productos digitales, Meta Ads + Impultienda, 100k USD/mes lanzando ofertas).
- 2026-12-03: CLAUDE.md achicado de 78 KB a 34 KB (plan _staging/achicar-cerebro-2026-12-03): cada regla conserva numero, sentido y marcas de Franco; el texto completo anterior queda TEXTUAL en [[claude-md-detalle-2026-12-03]]. Nueva regla GUARDAR SIN ENGORDAR (Antes de escribir) con topes 40/15/40 KB que avisa recordatorios.py.
- 2026-12-05: nueva NOMBRE DE CAMPANA EN ESPANOL (Vigentes): campana = oferta en espanol + pais + fecha; resto igual.
- 2026-12-05: regla 60 UPDATE: CP CEREBRO 2 (<ID>) tambien cuenta; lo de la cuenta francia no cuenta como activo.
- 2026-12-08 regla 45: SIN SUBIDAS de presupuesto + bot en CP CEREBRO 2 (Franco).
- 2026-12-08 CORRECCION Franco: sin subidas era SOLO por hoy 08/12 (flag con fecha); queda vigente bot en CP CEREBRO 2.
- 2026-12-08: regla NOMBRE DE CAMPANA suma el caso RENOVACIONES (Franco).
- 2026-12-08: regla nueva AMPLIACION EN LA MISMA CP Y ADAPTADA (Franco).
- 2026-12-09 14:32 Regla 45: protecciones del bot (dias sin gasto no cuentan, ROAS total >=1,5 protege, 2+ ventas = VALE REPLICAR); regla 60 incluye CP CEREBRO 2; regla 65: campana armada en pausa por bloqueo = HOT+Telegram y se prende ese dia.
- 2026-12-09 18:51 CLAUDE.md ordenado: reglas 71 y 73-75 movidas a su lugar (1..75 ascendente dentro de Reglas duras), texto y numeros sin cambios.
- 2026-12-09 18:51 CRITERIO GANADORA (Franco): ROAS real >=1,8 (antes >=2; reemplaza "ganadora en RO = ROAS>=3 replica en todos, 2-3 solo GR/HU/CZ"); 1,12-1,8 con ventas = SENAL, probar en 2 mercados mas. Linea LUCA y regla 45 ESCALA (aviso REPLICAR). El +20% con ROAS>=2 no cambia.
- 2026-12-09 18:51 1-1-5 aclarado como SOLO renovaciones de ofertas escaladas (Ofertas NUEVAS y regla 44 decian "1-1-3 hasta que Franco diga 1-1-5").
- 2026-12-09 20:05 Regla 76 nueva RESPUESTA COMPLETA A LA PRIMERA (Franco): 4 pasadas antes de 'listo'; hook-completitud.py en Stop.
- 2026-12-09 21:00 AMPLIACION DE IDIOMA: aclarado que el disparo queda en ROAS >=2 + 3 ventas aunque GANADORA pase a 1,8 (Franco, chat cerebro-04: "no, la dejes en 2"). Guardado por guardian.
- 2026-12-09 23:16 MODO GERENTE (Franco, aprobado en el diseno 2026-12-09): CANDADO/MODO HIBRIDO suma el nucleo del gerente (dueno = chat que recibio la orden, vigilante solo arregla lo del gerente, trabajador no toca reglas ni git, guardian guarda solo); regla 33 suma (f) torre como panel en vivo; regla 72 suma la excepcion del vigilante cada 5 min; regla 50 suma que el chat gerente se compacta y no se cambia por tema. Detalle: [[procedimiento-modo-gerente-y-torre]].
- 2026-12-10 07:58 CAMBIO MASIVO / mejoras IA: suma "Coleccion" a lo PROHIBIDO y que vale igual por post id o de cero; listo solo viendolas apagadas como las ve Franco (Franco, chat cerebro-f2: "esas dos mejoras tienen que estar desactivadas"). Guardado por guardian.
- 2026-12-10 08:00 PERFIL: suma PRIORIDAD (Franco, chat cerebro-53): mas que los 100k, que de 10 ofertas nuevas las 10 sean ganadoras; todo con datos reales. Tambien en panel-ceo. Guardado por guardian.
- 2026-12-10 08:03 TORRE V2 (Franco, chat gerente): regla 33 (f) pasa a "acceso directo Torre de control + lo que Franco responde en un casillero lo guarda y ejecuta el resolutor"; nueva linea BANCO DE IDEAS en Vigentes (toda idea, guste o no, a [[banco-de-ideas-de-ofertas]]). Detalle: [[procedimiento-modo-gerente-y-torre]] y [[vision-franco-maquina-10-de-10-2026-12-10]].
- 2026-12-10 08:26 MODELO Y POTENCIA + RESPALDO-CP (Franco, chat gerente): CANDADO/MODO GERENTE suma que toda sesion de fondo usa el modelo y la potencia elegidos en la torre; regla 72 suma Respaldo-CP 02:45 (copia diaria de las 3 cuentas de Meta al cerebro). Detalle en [[procedimiento-modo-gerente-y-torre]].
- 2026-12-10 08:43 MODELO Y POTENCIA pasa a regla dura: predeterminado de todo = Opus con potencia baja, Fable solo si Franco lo pide (antes: "lo que Franco elige en la torre"); Respaldo-CP suma las landings de Impultienda y queda comprimido. Franco, chat gerente.

- 2026-12-10 AOV: precio fijado por Franco en el pedido manda sobre el piso 17,99 (ideal 19,99+). Antes: el piso mandaba y se avisaba.
- 2026-12-10 (Franco, torre): VIGIA de anuncios se amplia de lanza/clona/modela a TODO trabajo que sube o cambia ads; 1 apelacion por anuncio, despues rehacer hasta aprobar (CLAUDE.md ANUNCIOS COMPLETOS Y VIGIA; meta-vigia).
- 2026-12-10 (Franco, torre): 12 agentes Sonnet -> opus/effort low; auditor-cerebro sigue Haiku.
- 2026-12-10: PRECIOS D5 no aplica a clones: el clon copia el precio del original vivo (Franco 2026-11-28, confirmado en torre 2026-12-10).
- 2026-12-10: postcompra-constructor y leccion 2026-11-11: downsell CON juego en A y B (antes 'sin juego, juego = B').
- 2026-12-10 | Pixel D26 pata 2: SIN conversion personalizada por dominio en CLAUDE.md, decisiones D26 y agentes meta-armador, clon-tienda, clon-auditor (Franco, torre, 2026-12-10).
- /actualizar solo trae y lista; kit nunca entra sin consultar a Franco; copias a terceros en repo privado propio (torre 2026-12-10)
- 2026-12-10: BIDCAP: nota procedimiento-armar-bidcap-copia-campana y encabezado de luca_bot.py alineados a Franco 2026-11-30 (30 USD sin ventas, x2 puja igual, +25% puja si no gasta, publicada activa por ejecutor 01:45) (incongruencia inc-20ba2354, torre).
- 2026-12-10: moldes alineados a PROMESA CON TIEMPO (14 agentes + reglas-de-franco-para-agentes) (Franco, torre, 2026-12-10)
- 2026-12-10: piso del front unificado a 17,99 USD en todo mercado (CLAUDE.md PRECIOS, D41/D44, leccion 2026-11-09, resumen Luca); '12 USD' y '~17 USD este' superseded; precio fijado por Franco manda. (Franco, torre, 2026-12-10)
- 2026-12-10: moldes Meta: standard_enhancements tolerada si Meta la prende (Franco 2026-12-05); antes armador/auditor exigian NO OPT_IN.
- 2026-12-10 regla 72: suma Respaldo-GitHub 03:55 y Vigilante 04:00 a la lista (Franco, torre; incongruencia de horarios).
- 2026-12-10: ampliacion de idioma con alcance por continentes para espanol/portugues escrita en CLAUDE.md, regla-ampliacion-de-idioma y ampliacion-idioma.prompt.md (Franco, torre).
- 2026-12-10 (Franco, torre, r-e95baf6a00): incongruencia escala-y-replica resuelta: D30/D32/D34b/D35/D38/D41 de decisiones-oferta-2026-11-14 marcadas REEMPLAZADAS por CLAUDE.md + regla 45 (15 USD, x2 ROAS>4, 1-1-3, ganadora 1,8, 3 cuentas); D41 de Rumania renombrada D41-RO; reglas-de-franco-para-agentes, bot-luca nota y skill lanzar-oferta alineadas; mercados_tabla.py ahora suma las 3 cuentas.
- 2026-12-10: regla 23 suma via capi-impul-env.js cuando el clasificador bloquea leer META_TOKEN (Franco, torre, r-616ba340cf).
- 2026-12-10: UNA SOLA PASARELA: preferida vuelve a ser Impul Pay (paga en el dia) si tiene todos los medios locales; reemplaza 00b del 05/12.
- 2026-12-10: pasarela = la que muestra TODOS los medios locales del celular; empate = Impul Pay.
- 2026-12-10: Telegram a Franco = solo resumen diario 06:00 + URGENTE (telegram.py encola por defecto; --urgente sale ya). Reglas AOV y 65 ajustadas.
- 2026-12-10 VIGIA 15 MIN: vigia-rechazos cada 15 min (antes 10 h), gracia 6 h (antes 72 h); skills meta-ads/lanzar-oferta/creativos/gerente con la linea.
- 2026-12-10 AMPLIACION DE IDIOMA: idioma solo tras 20+ mercados nuevos; escalar ganadora = paises concretos primero (Franco).
- 2026-12-10 AMPLIACION DE IDIOMA ajuste: no es 20 fijo; clave = mercados primero, referencia 15-20 paises, piso 15 en el bot (Franco).
- 2026-12-10: regla 56 suma 3 BONOS EXACTOS (Franco); D8 "2 a 4 bonos" reemplazado por "exactamente 3".
- 2026-12-10: RENOVACION EN OFERTA ESCALADA suma "nunca conjunto en la original" (Franco; duplica gasto y el bot mide por campana).

- 2026-12-11: RENOVACION EN OFERTA ESCALADA suma: angulos ganadores/perdedores de todos los mercados + libro sin desenfoque (solo autor). Detalle en [[regla-renovacion-creativos-ofertas-escaladas]].

- 2026-12-11: reglas 33 y 65 compactadas en CLAUDE.md (tope 40 KB); texto completo textual en [[claude-md-detalle-2026-12-03]].
- 2026-12-11: regla 72 compactada (lista de horarios textual en [[claude-md-detalle-2026-12-03]]; vive tambien en [[procedimiento-automatizaciones-madrugada]]).
- 2026-12-11: nueva linea VISION RECTORA en Vigentes (Franco).
- 2026-12-11 | AOV/PRECIOS: piso 17,99 nueva, 19,99 ganadora y clones de ganadora, redondeo arriba, excepcion India+Filipinas 12,99 -> [[regla-precio-minimo-front-y-paises-pobres]]
- 2026-12-11: /orden, /aprende y /jardin en paralelo sin pisarse: bloque CANDADO-ORDEN + ~/herramientas/orden-candado.py (tomar/liberar/estado/reponer); CLAUDE.md Comandos y /actualizar.
- 2026-12-11: nueva linea MODO 2 / ESCALA VERTICAL en Vigentes + skill escala-vertical (Franco).
- 2026-12-11: hook-script-roto.py (PostToolUse, settings.json) vigila .py/.ps1 de herramientas y arregla solo; leccion heredoc recurrencia 3 pasa a compuerta.
- 2026-12-11: CUENTA UNICA CP CEREBRO reemplaza AMPLIACION EN LA MISMA CP (todo se crea en CP CEREBRO; CP CEREBRO 2 solo con "activa el metodo 10 y 10"); regla 60 reescrita; nueva CONGRUENCIA TOTAL AL GUARDAR; AOV, CANDADO y AMPLIACION DE IDIOMA compactadas (texto literal en claude-md-detalle-2026-12-03).

- 2026-12-11: regla 77 nueva (todo en un solo mensaje al final, cero texto entre herramientas). Franco.

- 2026-12-11: excepcion regla 72: control-cambio-anuncios.py a las 00:15 tras cambios de 00:00 (orden Franco). Leccion [[2026-12-11-reemplazo-anuncios-nombre-visible-y-control-post-cambio]].
- 2026-12-11: CLAUDE.md suma PROMESA, MAGIC Y STACK y regla 70 clonacion por Impultienda desde 14/12 (Franco).
- 2026-12-11 regla 54: suma excepcion Impultienda (cambio masivo = 1 trabajador secuencial).
- 2026-12-11: regla 46 suma SIN CUOTA MCP = panel via manos.py (Franco).
- 2026-12-11: SALUD STRIPE agregada a UNA SOLA PASARELA (rechazo Impul Pay >10%, ganadora informada, tareas y disputas semanales); quitados 2 ejemplos de nombres de campana (viven en claude-md-detalle).
- 2026-12-11: CLAUDE.md compactado (de 42 KB a 29 KB), texto completo en [[claude-md-texto-completo-2026-12-11]]; CONGRUENCIA/PROPAGAR pasan a "una regla, un lugar" (fuente unica + linea operativa autosuficiente en cada molde; propagar sigue obligatorio); suma CANARIO, ENTREVISTAR PRIMERO, FUENTE POR NUMERO, ESFUERZO.
- 2026-12-11: regla 45 suma "sin_subir_ofertas" (bloqueo de subidas por oferta y dia); primer uso: Sabiduria Oculta el 12/12 (Franco).
- 2026-12-11: ANUNCIOS COMPLETOS Y VIGIA + regla 65 suman RECHAZADO NUNCA SE BORRA SIN REEMPLAZO (1 apelacion, despues reemplazo; borrar solo con reemplazo creado; nunca menos anuncios que la ficha) (Franco).
- 2026-12-12: ANUNCIOS COMPLETOS Y VIGIA suma: reemplazo de rechazado con creativo distinto (nunca el mismo video); resuelto solo con aprobado en vivo [[2026-12-11-rechazado-se-reemplaza-no-se-borra]] (aprendiz + auditor PASA).
- 2026-12-12: regla 75 suma AUTORREPARACION (diagnosticar, mejor via, tope 2 vias, otro agente; URGENTE solo plata/marca/irreversible); linea completa en [[ficha-regla-forma-trabajo]] [[2026-12-12-trabajo-trabado-se-resuelve-solo-sin-urgente]]
- 2026-12-12: suma MEJORA COMPROBADA (medir antes/despues set fijo + tablero negocio; sin mejora = revertir) y UNA REGLA UN LUGAR en moldes; completo en [[ficha-regla-forma-trabajo]]
- 2026-12-12: Ventas -> verdad = Impultienda CONCILIADA con Meta y demas fuentes (Utmiflow, Stripe/Impul Pay); discrepancia o tienda en fallas = DATOS INCOMPLETOS. FIRECRAWL -> 4 en 0 = seguir con ads_library_search + WebSearch + Playwright; URGENTE <300. Recomendaciones P1/P2/P5 (no duras) en ficha-regla-investigacion.
- 2026-12-12 (tarde): Ventas del bot -> nunca frena por datos faltantes; ventas Impultienda por tienda (subdominio del anuncio) / gasto Meta; Utmiflow y Meta reparten y cruzan (reemplaza la version 'conciliada / DATOS INCOMPLETOS').
- 2026-12-12: FIRECRAWL pasa de 4 a 9 cuentas (Franco sumo 5).

- 2026-12-12: AOV suma RESCATE 1 PRODUCTO (Franco): tiendas con bump <35% o post-compra <15% historico van primero; bumps 20-35% permitidos; minimo 2 productos por cliente. Fuente [[ficha-regla-postcompra]].
- 2026-12-12: AGREGAR TODAS + MONEDA UNICA (Franco) en toda tienda Impultienda, nuevas y existentes. Fuente [[ficha-regla-postcompra]].

- 2026-12-12: nueva regla SUBNICHO CON DEMANDA PROBADA Y COMPRADOR CON PLATA (Franco) en CLAUDE.md, ficha-regla-investigacion, investiga-oferta, modelar-oferta, modelo-espia, oferta-investigador.
- 2026-12-12: SUBNICHO CON DEMANDA PROBADA ampliada al subnicho del prompt de Franco / pedido al trabajador (idea suelta, se mide igual).
- 2026-12-12: Firecrawl: MCP en 0 con saldo en otras cuentas = firecrawl-api.py; prohibido entregar 'sin verificar' (Franco).

- 2026-12-12: CUENTA UNICA -> TOPE 10 POR CUENTA (CP CEREBRO hasta 10 por dia de inicio, despues CP CEREBRO 2) + cola de ofertas ("encola").
- 2026-12-12: regla 75 suma resolutor automatico de la torre (autoresolutor.py).
- 2026-12-12: regla 75 suma ESPERA-RECURSO (creditos/limites: otra via igual o se retoma solo).
- 2026-12-12: regla 75 suma auditoria completa obligatoria medida por _gates.
- 2026-12-13: auditoria posterior automatica retirada; Franco: auditores ANTES de lanzar, despues solo rechazos.
- 2026-12-14: rechazados solo se reemplazan si estan prendidos (Franco).
- 2026-12-14 ESFUERZO/REINTENTOS: claude -p con --model explicito; reintento de tarea con IA tope 1/dia y nunca si dejo artefacto (fuga de tokens).
- 2026-12-14 regla 45 Protecciones: + CRUCE ROTO (Meta compras > Impultienda asignadas = no apagar, REVISAR CRUCE).
- GANADORA redefinida (Franco 14/12): mercado con 8+ ventas y ROAS>=1,8, ventas pesan mas; mercados de replica con historial
- 2026-12-14: NADA PENDIENTE NI TRABADO sumada a ficha-regla-forma-trabajo (extiende 75).
- SIN LIMITES FIJOS + guarda esto automatico (Franco 14/12); cola de a 3 -> sin tope
- 2026-12-14 regla 45: 1 venta/CLAVAR/REASIGNAR/BIDCAP 20+ (Franco)

- 2026-12-14: regla 75 "URGENTE solo plata, marca o irreversible" -> "URGENTE: plata, marca, irreversible, o la respuesta afirma algo que hizo Franco / elige accesos, credenciales o instalaciones fuera de lista blanca" (autoresolutor firmo por Franco compras y aceptaciones; prueba en _staging/torre/prueba-urg).
- 2026-12-14 regla 45: retirado REASIGNAR; x2 con 5+ ventas; idioma 10+ ventas
- 2026-12-14 regla 45: escalones 100/250/400 reemplazan x2; +20% desde 1,8; revision 48 h <2,1 mitad
- 2026-12-14 18:47 CLON POR BOTON 100% (Franco): tiendas clon siempre con lanzar_clon_paises (plan Unlimited activo); manual solo excepcion; MCP caido = panel por Chrome de trabajo. Fuente [[ficha-regla-clonar]].
- 2026-12-14 guardian: TORRE SIN STAND-BY sumada a ficha-regla-forma-trabajo (extiende 75).
- 2026-12-14 SENAL retirada (Franco)
- 2026-12-14 18:55 TORRE SIEMPRE AL DIA (Franco): reconciliar_pendientes.py + hora del dato y boton bloqueado si viejo. [[ficha-regla-forma-trabajo]]
- 2026-12-14 regla 45: escala en cadena cada 48 h
- 2026-12-14 22:58 NINGUNA OFERTA A MEDIAS: colgados.huerfanas en vigilante. [[ficha-regla-forma-trabajo]]
- 2026-12-14: regla 70 / ficha-regla-clonar: CLON POR BOTON (lanzar_clon_paises) -> CLON MANUAL con clon-tienda; el boton de Impultienda cobra tokens (~10 USD por pais), prohibido hasta que Franco avise que es gratis (Franco 2026-12-14).

- 2026-12-16: ADD vigente PROMPT ENTERO (correcciones de prompt van dentro del prompt reentregado, nunca aparte).
- 2026-12-16: PAGINA UNICA: Good Living Today -> Good Life Today <ID> (Good Living Today suspendida por Meta). Fuente: ficha-regla-anuncios-meta.
- 2026-12-17: ADD DUDA SOBRE META en ficha-regla-anuncios-meta (SEGURIDAD META); nucleo en CLAUDE.md pendiente del chat dueno (_staging/aprendiz-propuestas/2026-12-17-duda-sobre-meta.md).
- 2026-12-18: PAGINA UNICA Good Life Today + CUENTA UNICA CP CEREBRO -> Create True Life <ID> y 3 cuentas nuevas (ESCALA GLOBAL S/O, ESCALA Winners, TESTEOS GLOBAL); CP CEREBRO 1 y 2 deshabilitadas.
- 2026-12-18 (2): SUPERSEDE CUENTA UNICA CP CEREBRO (2026-12-11), TOPE 10 POR CUENTA (CP2 desde la 11), "metodo 10 y 10" y regla 60 vieja -> CUENTAS Y PAGINAS (TESTEOS GLOBAL max 10/dia, ESCALA Winners, ESCALA GLOBAL S/O) + SEGURIDAD Y CONTINGENCIA META + TARJETA solo Mercury; texto completo en regla 60 de ficha-regla-anuncios-meta.
- 2026-12-18 regla 61: subtitulos de video nuevos a mitad de pantalla (Franco), unico cambio al formato. [[ficha-regla-videos-creativos]]
- 2026-12-18: nueva regla INVESTIGAR A FONDO TODA IDEA (ficha-regla-investigacion)
