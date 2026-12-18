---
name: modelar-oferta
description: Modela la oferta de un competidor y la lanza con nuestro metodo. Usar cuando Franco diga "modela esta oferta", "modelá X", "modelar" y pase un link (Biblioteca de Anuncios de Meta, landing, web). Corre el Paso M (funnel hacking con el agente modelo-espia) y despues lanzar-oferta completo con el modelo como guia. No es clonar (clonar-oferta copia lo NUESTRO a otro pais).
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py investigacion oferta-precios landing-tienda anuncios-meta videos-creativos --pieza skill-modelar-oferta` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


> Antes de producir, nombra las herramientas y tecnicas que usaria el mejor profesional de este rubro para esta pieza y usalas; no actues un personaje.
> Copy: 1) escribi la version base; 2) magnifica el argumento central x10; 3) escribi el contraargumento mas fuerte del cliente y respondelo en el texto; 4) segui el proceso de un copywriter profesional (investigacion de voz del cliente -> gancho -> prueba -> oferta), nunca 'mejoralo' a secas. Nombre y promesa de Franco siguen literales.
> REVISION ADVERSARIA + JUEZ (Franco 2026-12-11), antes de activar la campana (gastar plata): lanzar 3 agentes en paralelo (model sonnet, effort high), cada uno intentando demostrar que la pieza (promesa + landing + anuncios) esta mal: uno por oferta/promesa, uno por landing/checkout, uno por anuncios/compliance. Un agente juez decide que criticas son validas; las validas vuelven al constructor y el trabajador decide si las aplica. No reemplaza a los auditores existentes ni frena a Franco.


- M1 (Franco 2026-11-27, regla dura): si el pedido trae la palabra "M1" (cualquier mayuscula), leer SOLO [[regla-m1-libros-de-ventas]] (2 KB). Las 4 notas de libros (~54 KB) las lee UNA vez oferta-investigador y las destila en la seccion "## Base M1" de la ficha; el orquestador, los constructores, los auditores y el prompt de un trabajador NO las leen ni las nombran (2026-11-29: inflaban el contexto del orquestador, que se compactaba y perdia su carpeta). Todos siguen "Base M1"; registrar la oferta como grupo M1. Sin "M1": ignorar los libros y marcar grupo NORMAL.
- 3 BONOS EXACTOS (Franco, 2026-12-10, regla dura; metodo Luca D30+ manda sobre D8 "2 a 4"): toda oferta NUEVA o MODELADA lleva EXACTAMENTE 3 bonos gratis (ni 1, ni 2, ni 4, ni 5), cada uno con portada de libro, valor tachado + GRATIS, y 1 <img> por bono en el bloque 8. Modelar no copia la cantidad del competidor. Bono que sobra de duplicar_tienda se convierte en uno de los 3, nunca se borra dejando 2. Menos o mas de 3 = ROJO/BLOQUEAR (chequeo-lanzamiento.py compuertas). Clones: copian el original. [[2026-12-10-landing-con-1-bono-en-vez-de-3]]

- ESTILO COMPETENCIA (Franco 2026-11-27, manda sobre lo viejo de este archivo en ofertas nuevas/modeladas): leer y cumplir la tabla de [[regla-estilo-competencia-videos-ebooks-que-cambia-y-que-no]]. Tanda de 3 = 1 CLASICO (molde Fegato IT que vendio) + 2 NUEVOS (F1-F4, libro >=70 %, TikTok solo gancho + 1-2 tomas, dato por pagina, CTA de curiosidad). Ebook PRINCIPAL en infografia realista; bonos/upsells collage de Impultienda; en anuncios solo la PORTADA de los bonos y los UPSELLS NUNCA; portada del libro desde el segundo 0 tambien en los 2 nuevos aunque el gancho sea TikTok (D31). Precios, cantidades y landing no cambian.

- CANDADO DE OFERTA (Franco 2026-11-29, regla dura; caso: el trabajador del bebe se compacto y armo la Biblia de otro chat): (1) al arrancar, `py -3 ~/herramientas/candado-oferta.py tomar _staging/oferta-<slug> --chat <ID> --link "<link de Franco>" --id <page id del competidor o slug>`; OCUPADA o CARPETA EQUIVOCADA (la carpeta no menciona el id en modelo/brief/estado) = no trabajar ahi, avisar a Franco en 1 linea. (2) El prompt del trabajador lleva la carpeta FIJA y el link; PROHIBIDO leer o escribir otra carpeta oferta-* ni elegir carpeta por "la mas reciente". (3) Tras compactar o retomar: `verificar` antes de escribir; NO ES TUYA = volver a la carpeta del link de tu pedido original. (4) La carpeta se FIJA AL ARRANCAR (antes del nombre de la oferta: oferta-<pais>-<id del link o fecha-hora>) y NO se renombra ni se crea otra despues; prohibido en el prompt del trabajador 'crea/renombra _staging/oferta-<slug>'. (5) Tras compactar o si muere un trabajador: `candado-oferta.py mia` da TU carpeta; jamas deducirla por fecha, por ruta.txt de otro o por 'la que ya existe'. (6) Al crear la tienda: `candado-oferta.py tienda <carpeta> <store_id>` (el hook frena a otros chats en esa tienda). (7) Antes de retomar una oferta cortada: ListAgents; si otro chat la esta armando, no tocar. (8) Al lanzar: `candado-oferta.py liberar <carpeta>`. BLOQUEO AUTOMATICO v3 (hook-candado-oferta.py): carpeta o tienda de otro chat (DUENO.txt vivo <72 h) = escritura, lectura por Bash/Read y escritura en su tienda de Impultienda negadas. `tomar` sin --chat usa el id del chat; el trabajador se lanza con lanzar-trabajador.ps1 (ver MODO HIBRIDO), que lo anota como ayudante del candado; ya no se usa $env:CEREBRO_DUENO.
- MODO GERENTE (Franco 2026-12-09, se SUMA al modo hibrido): si este chat es el GERENTE (skill gerente), el trabajador se lanza con `py -3 ~/herramientas/gerente/gerente.py lanzar <carpeta> <carpeta>/pedido-trabajador.md` y NO se corre vigilar-trabajador.py: lo cuida la tarea Cerebro-Gerente-Vigilante y se ve en la torre. Chat suelto: sigue igual que abajo. El trabajador no toca CLAUDE.md, MEMORY, 04-lecciones, MOCs, HOT ni git (propone en _staging/aprendiz-propuestas) y avisa con `py -3 ~/herramientas/gerente/aviso.py`. [[procedimiento-modo-gerente-y-torre]]
- MODO HIBRIDO (Franco 2026-12-02, reemplaza toda receta vieja de `claude -p`): la oferta la arma UNA sesion de fondo por oferta, lanzada SOLO con `powershell -NoProfile -File ~\herramientas\lanzar-trabajador.ps1 -Carpeta <carpeta del candado> -Pedido <carpeta>\pedido-trabajador.md` (claude --bg: sesion completa, visible con `claude agents`, Franco la mira con `claude attach <id>`, se retoma con su memoria). El script la anota como AYUDANTE del candado (ella y sus agentes escriben sin chocar). Adentro: agentes en paralelo y en segundo plano permitidos, meta-vigia incluido (la sesion no muere al responder). Inmediatamente despues el chat duenio corre en segundo plano CON LA HERRAMIENTA PowerShell (desde Bash de fondo falla: py no existe, medido 2026-12-02) `py -3 ~\herramientas\vigilar-trabajador.py <carpeta>`: VEREDICTO-FINAL = avisar a Franco; DESTRABA SOLO, sin Franco: CAIDA = la retoma con su memoria; QUIETA (termino sin veredicto o espera algo) = la retoma con "segui, nadie te va a responder" y su ultima pantalla; TRABADA (45 min sin avance) = la frena y la retoma con su ultima pantalla y orden de cambiar de enfoque; 4 destrabes sin avance = MUERTO y el chat duenio termina la oferta el mismo desde estado.md. Bitacora: <carpeta>igilante.log. Prohibido `claude -p` para ofertas, flags de permisos (--dangerously-skip-permissions, --permission-mode) y worktrees. Varias ofertas a la vez = un trabajador por oferta, cada uno con su candado. Requiere en ~/.claude/settings.json `"worktree": {"bgIsolation": "none"}` (sin eso la sesion de fondo no puede escribir en el cerebro; el script sale 3 "SIN AJUSTE" y la oferta se arma en el chat duenio con agentes, como antes, sin pedirle nada a Franco).

# modelar-oferta (Franco, 2026-11-20)

Puerta fina. NO repite lanzar-oferta: agrega un paso antes y le pasa el modelo.

## Diferencias con las otras dos
- lanza X = oferta nueva, investigacion y voz de cero.
- clona X = copia literal de una oferta NUESTRA a otro mercado (skill clonar-oferta).
- modela X = oferta nueva cuya GUIA es la oferta de un competidor. Mismo proceso que lanza X + Paso M.

## Entrada
Link(s) del competidor + pais/idioma + presupuesto (si falta: 15 USD/dia, D32). Nombre y promesa: ver abajo.
Cuenta como orden de lanzar (igual que "lanza X"): se lanza completo.

## Paso M: espiar (UNA vez, un solo agente)
Lanzar el agente `modelo-espia` con los links. Escribe `_staging/<oferta>/modelo.md` (ficha corta, plantilla en el agente).
Fila en `estado.md`: `M Modelo | modelo-espia | - | LISTO | 1 | fecha`. Si el modelo.md ya existe y tiene fecha, no se repite.

## Nombre y promesa (Franco, 2026-11-20, regla dura)
> PROMESA, MAGIC Y STACK (Franco 2026-12-11, regla dura, oferta nueva/modelada; [[decisiones-franco-videos-impultienda-y-ofertas-2026-12-11]] D8-D10): promesa = "logra <resultado medible> en <tiempo> mediante <metodo con nombre propio>" + subpromesa ("accederas a ... para que empieces en los proximos <tiempo>"); vender el despues, simple, palabras del avatar. Sin nombre de Franco: nombre corto MAGIC (Magnetico, Avatar, Goal, Intervalo, Contenedor). Cada bono mata UNA objecion real nombrada (cero relleno) y el stack vale 4-10x el precio. Mandan: nombre/promesa de Franco si los dio y 3 bonos exactos (regla 56).
1. Si Franco da nombre/promesa: literal, como en lanza X (regla NOMBRE Y PROMESA de CLAUDE.md).
2. Si NO da: Claude los arma desde la promesa del competidor (modelo.md) y nuestro formato, sin copiarla literal:
   resultado concreto + avatar/rango + plazo o metodo + objecion quitada. Directa, sin marca inventada.
   Ejemplos de Franco: "Guia paso a paso para dormir a tu bebe de 0 a 2 anos sin dejarlo llorar";
   "Escaleras, sillas y caminatas sin dolor de rodilla en solo 7 dias con 10 minutos por dia".
   Plazo/numero solo si el competidor o la investigacion lo sostienen. Se guarda en brief-franco.md y la ficha con
   `origen: armado por Claude desde modelo`; despues es intocable como si lo hubiera dado Franco.
   Idioma: se escribe en el idioma del mercado con traduccion al lado.
   NOMBRE CORTO (Franco 2026-11-29): si la promesa pasa de ~60 caracteres, nombre del producto/portada = resumen de 3-7 palabras con el resultado; la promesa completa = subtitulo de portada + H1/subtitulo de landing. Se guardan los dos en brief-franco.md (nombre_corto + promesa).

## Despues: lanzar-oferta completo
Invocar la skill `lanzar-oferta` con la oferta y avisar en el pedido: "MODO MODELAR: leer _staging/<oferta>/modelo.md".
Cada etapa usa el modelo segun la tabla de lanzar-oferta (seccion MODO MODELAR). Todos los auditores y el chequeo
de lanzamiento corren igual.

## Que se toma y que no se toca
- SE TOMA del competidor: angulo, promesa (reescrita), avatar, mecanismo, idea de bonos, logica de precio/ancla,
  ganchos de sus anuncios con mas dias activos (cuenta para la regla 57/59b como fuente), orden de argumentos.
- NO SE TOCA lo nuestro: landing 8 bloques, 5 order bump + 4 upsells + 4 downsells (D52), postcompra HTML con juego y A/B, 15 min, cero testimonios,
  -75% y precios D5, portada de libro, formato de video (61, 64), 1-1-3, cuenta TESTEOS GLOBAL (cuenta-del-dia.py), pixel 3 patas, UTM.
- PROHIBIDO: copiar texto literal, imagenes, videos, portada, marca o nombre del competidor. Se reescribe con nuestra voz.

## Si Franco dice "modela X con quiz" (Franco, 2026-11-27: solo con esa palabra)
- (Franco 2026-11-27, reemplaza las dos tiendas) UNA sola landing: quiz + venta en el mismo HTML de la tienda clasica, con la skill quiz-landing. Nunca la tienda quiz ni Marketing > Quizzes (lentos). Anuncios apuntan a la landing. No pedir link de quiz para modelar: el molde ya esta guardado.
- Quiz con 1 imagen congruente por pantalla (tabla pregunta -> imagen en quiz-imagenes.md, misma mujer y estilo de la portada, nada que prometa que el vuelva) + colores de la paleta (WebP <=60 KB, precarga de la siguiente).
- MOLDE OBLIGATORIO (Franco 2026-11-30, reemplaza el de 11-27): todo quiz copia el ejemplo vivo test-atasament-anxios segun la seccion MOLDE APROBADO de la skill quiz-landing (preg 1-2 unica, 3+ multiple, pantalla 57% explicita, carga con testimonios, resultado sin relleno con tarjeta candado del plan; sin linea 7/14/21/28). Testimonios permitidos en ofertas con quiz.
- Clarity graba todo (quiz y venta estan en la landing).
- Diferencial vs quizzes de suscripcion: "pago unico, sin suscripcion" + garantia 7 dias en anuncios, quiz y landing.

## Cierre: vigia de aprobacion (Franco, 2026-11-24)
Como lanzar-oferta: ultimo paso = lanzar `meta-vigia` en segundo plano (15 min despues; cada 15 hasta todos activos/programados; rechazo = rehacer solo). [[2026-11-24-tras-lanzar-agente-vigila-aprobacion-cada-15-min]]

- Libros IA de Impultienda: collage por panel, verificar el 1ro antes del lote [[2026-11-26-ebook-impultienda-collage-por-panel-y-verificar-el-primero]]

- ORQUESTAR DESDE EL CHAT (2026-12-02, Psicologia oscura RO): los subagentes NO tienen Agent: el chat lanza cada auditor apenas termina su constructor; los 16 libros IA van en un agente general-purpose con generar_ebook, en paralelo con videos y landing; cada agente reporta <=10 lineas y edita SU fila de estado.md. VEREDICTO-FINAL solo con `grep PENDIENTE estado.md`=0 y el vigia viendo todo ACTIVE. [[ingenieria-inversa-modelar-psicologia-oscura-ro-2026-12-02]]

## VEREDICTO FINAL A FRANCO (Franco, 2026-11-28, regla dura: clona, lanza y modela)
- El trabajador, al terminar TODAS las auditorias, escribe en estado.md UNA linea: `VEREDICTO-FINAL: LANZADA` (solo con 0 avisos resolubles; si no, NO LANZADA) o `VEREDICTO-FINAL: NO LANZADA | <errores en 1 linea c/u y quien corrige>`. En oferta modelada (2026-11-29): `VEREDICTO-FINAL: LANZADA | modelada de <competidor> (page id X, grep modelo.md OK)`, X verificado con grep en modelo.md y brief-franco.md de la carpeta del candado; si no coincide = NO LANZADA.
- El chat principal espera esa marca con `vigilar-trabajador.py <carpeta>` en segundo plano (retoma solo si el trabajador se cae) y le dice a Franco, literal: "Listo, oferta lanzada correctamente" + link; o "La oferta NO se lanzo, hay errores a corregir" + lista corta. En modelada, el mensaje agrega esa misma fuente: "modelada de <competidor> (page id X)".
- Con errores: sin preguntar, el chat le manda la lista de errores a la MISMA sesion (`lanzar-trabajador.ps1 -Retomar`, con su memoria), que corrige con el agente que corresponde (tienda/videos/Meta), re-audita solo lo tocado y vuelve a escribir VEREDICTO-FINAL. Nada de releer todo (ahorro de tokens).
- PENDIENTES DE FRANCO (Franco 2026-12-09, "hace todo vos, te corresponde"): antes de escribirle "necesito esto de vos", cada pendiente se cruza con su regla y su via: token CAPI (regla 23), Stripe/Impul Pay, Clarity, Utmiflow, libros = los hace Claude (conector, API, script, trabajador). A Franco solo su login con contrasena, en UNA linea y despues de hacer todo lo demas. [[2026-12-09-lo-que-claude-puede-hacer-no-se-le-pide-a-franco]]


## Cierre obligatorio: ninguna campana en PAUSA sin dueno (Franco 2026-12-09)
Caso: Tablas Japon/Eslovaquia 08/12 quedaron en pausa (Chrome sin login de Impultienda), el chat cerro sin avisar y nadie las prendio. Si este trabajo termina con una campana armada sin prender:
a) Resolver el bloqueo por OTRA via antes de rendirse (reglas 48/75): conector MCP de Impultienda en vez de Chrome, Graph API con META_TOKEN en vez del conector, otro script/herramienta.
b) Si no se puede: anotarla en HOT.md (campana, cuenta, motivo, paso siguiente) y dejarlo en el resumen diario de Telegram (`py -3 ~/herramientas/telegram.py` encola; Franco 2026-12-10: solo URGENTE sale ya, mensaje simple: que campana, por que quedo en pausa, que hace Claude despues).
c) Nunca dar el trabajo por terminado con una campana en pausa sin dueno: el reporte final lista cada campana con estado ACTIVA / PROGRAMADA / EN PAUSA + motivo + donde quedo anotada.

- ANGULOS QUE VENDIERON + LIBRO SIN DESENFOQUE (Franco 2026-12-11): mirar que angulos/videos vendieron y cuales no en todos los mercados y cuentas; mas de los ganadores, cero de los perdedores. Libro y paginas nitidos en el video (aunque otro idioma); unico desenfoque = autor de la tapa final. [[regla-renovacion-creativos-ofertas-escaladas]]

- RECHAZADO NUNCA SE BORRA SIN REEMPLAZO (Franco 2026-12-11, regla dura): 1 apelacion (de dia, Claude in Chrome) y si vuelve a rechazar, REEMPLAZO nuevo (otro video del mismo angulo e idioma, o el de otro mercado de la misma oferta con voz/subtitulos del idioma); el rechazado se borra SOLO con el reemplazo ya creado. Al copiar/clonar/renovar se copian TODOS los anuncios de la ficha (los rechazados se reemplazan, no se omiten). Nunca una campana con menos anuncios de los que debe (ficha; vieja contando rechazados; renovaciones 5). El reemplazo NUNCA reusa el video/creativo rechazado (ni en otro mercado): cambia el contenido que Meta objeto (politica de dinero/salud: promesa, cifras, palabras) o usa otro creativo ya aprobado; se hace el mismo dia, no 'apelar manana'. Resuelto = reemplazo aprobado en vivo verificado; antes, 'en revision'. [[2026-12-11-rechazado-se-reemplaza-no-se-borra]] [[feedback-rechazado-se-reemplaza-no-se-borra]]
- RECHAZADO APAGADO NO SE TOCA (Franco 2026-12-14): solo se apela o reemplaza un rechazado PRENDIDO (anuncio, conjunto y campana ACTIVE); un rechazado apagado no se apela ni se reemplaza. Fuente: [[ficha-regla-anuncios-meta]]

- AGREGAR TODAS Y MONEDA UNICA (Franco, 2026-12-12): toda tienda de Impultienda (existentes y toda nueva, clon o modelada) lleva la fila 'Agregar todas' de order bumps PRENDIDA (si el conector no la trae: panel con manos.py en el Chrome de trabajo, regla 46). Congruencia total de moneda: principal, 5 bumps, upsells y downsells con precio FIJO en la moneda local de cada mercado (impultienda_precio_por_pais), para que el cliente pague todo en una sola moneda y nunca le cambie en la postcompra; se verifica con checkout real con IP del pais y captura mobile 360-414 px sin nada cortado antes de dar la tienda por lista. [[ficha-regla-postcompra]]

- SUBNICHO CON DEMANDA PROBADA Y COMPRADOR CON PLATA (Franco 2026-12-12): tambien el que llega en el pedido de modelar (sin evidencia = angulo del competidor, fuente en modelo.md); todo subnicho que se sugiera de una oferta ganadora se basa en datos de lo que ya se compra (anuncios activos de ese angulo/subnicho en la Biblioteca, 2+ vendedores o anuncio vivo 30+ dias, o ventas propias), nunca por ocurrencia; y apunta a gente con plata que paga por resolver un problema urgente (duenos de casa, profesionales en ejercicio, padres, jubilados con ahorro, dueños de negocio), nunca a publicos sin plata (estudiantes, desocupados). Sin evidencia = se usa el angulo probado del competidor. Cada subnicho sugerido lleva su evidencia (fuente). [[ficha-regla-investigacion]] Vale tambien para el subnicho escrito en el prompt de Franco o en el pedido al trabajador: es idea suelta, se mide igual; si ya se armo con el, corregir antes de lanzar.

- FIRECRAWL SIN EXCUSAS (Franco 2026-12-12): si el MCP de Firecrawl da sin creditos pero el rotador muestra cuentas con saldo, usar `py -3 ~/herramientas/firecrawl-api.py scrape|map` (API directa, rota sola); nunca entregar landing, precio u oferta "sin verificar" ni analisis superficial: se resuelve antes o se le piden cuentas a Franco. [[ficha-regla-investigacion]]

- MODELAR CON CIENCIA (Franco 2026-12-12): todo prompt de "modela X" lleva lo medido del competidor (landing, pago, paginas, bonos, precio, bumps, postcompra, anuncios por pais) con fuente + la orden de re-medir, calcular AOV del competidor y break even con el precio propio; nivel profesional editorial. [[2026-12-12-modelar-con-datos-desarme-profundo]]

- PIXEL SIN ACCESO EN LA CUENTA (Franco 2026-12-14): antes de crear anuncios en cualquier cuenta, si Meta devuelve error 1815045 (cuenta sin acceso al pixel) se corre `py -3 ~/herramientas/compartir-pixel.py <pixel> <cuenta>` y se reintenta una vez (meta_ads.py lo hace solo); nunca se le pide a Franco compartir el pixel. [[ficha-regla-anuncios-meta]]
