---
name: quiz-landing
description: SOLO cuando Franco dice "con quiz" ("lanza X con quiz", "modela X con quiz"); sin esa palabra NO hay quiz. Arma el QUIZ de una oferta dentro de la MISMA landing de Impultienda (quiz primero, pagina de venta despues, sin cambiar de pagina) con el molde y la psicologia de los quizzes ganadores. Usar cuando Franco diga "oferta con quiz", "hace un quiz", "lanza X con quiz", "modela este quiz", o cuando lanzar-oferta/modelar-oferta lleven quiz. NO pide link de referencia: el molde ya esta guardado. Nunca usa los quizzes de Impultienda (lentos).
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py landing-tienda oferta-precios --pieza skill-quiz-landing` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


> Antes de producir, nombra las herramientas y tecnicas que usaria el mejor profesional de este rubro para esta pieza y usalas; no actues un personaje.
> Copy: 1) escribi la version base; 2) magnifica el argumento central x10; 3) escribi el contraargumento mas fuerte del cliente y respondelo en el texto; 4) segui el proceso de un copywriter profesional (investigacion de voz del cliente -> gancho -> prueba -> oferta), nunca 'mejoralo' a secas. Nombre y promesa de Franco siguen literales.


# quiz-landing (Franco, 2026-11-27, regla dura)

## Decision de Franco
- CUANDO: solo si Franco escribe "con quiz" en el pedido (lanza X con quiz / modela X con quiz). Sin eso, la oferta va normal, sin quiz (Franco, 2026-11-27).
- El quiz NO se hace con la tienda quiz ni con Marketing > Quizzes de Impultienda: cargan lento las imagenes y el salto a la landing. La velocidad es la clave.
- TODO va en UNA landing de la tienda clasica (guardar_html): el anuncio apunta a la landing; arriba se ve el quiz; al terminar, el mismo HTML muestra el resultado y la pagina de venta de 8 bloques (regla 56) con el boton al checkout de la misma tienda (bumps y postcompra igual que siempre).
- No pedir link para modelar: el molde son los 3 quizzes de [[referencias-quizzes-ganadores-para-modelar]]. Si Franco pasa uno nuevo, se recorre entero y se suma a esa nota.
- Pago unico sin suscripcion + garantia 7 dias en quiz, resultado y anuncios.


## MOLDE APROBADO: test-atasament-anxios (Franco, 2026-11-30, MANDA sobre todo lo de abajo)
Ejemplo vivo que se copia en TODO quiz: https://<tienda>.impultienda.ar (tienda test-atasament-anxios, oferta-test-apego-ansioso-ro). Antes de armar uno nuevo: leer su HTML con impultienda_leer_html y copiar estructura, CSS y JS; solo cambian textos, imagenes, paleta y la logica de puntaje del nicho.
1. PREGUNTAS: la 1 y la 2 de UNA opcion (avanzan solas al tocar). Desde la 3 en adelante, TODAS de eleccion MULTIPLE con boton "Continuar".
2. PANTALLA 57% (despues de la pregunta 4): anillo SVG animado que llena hasta 57% + texto EXPLICITO que entiende cualquiera: "De 100 <avatar> de <su edad> que respondieron como vos, 57 lo lograron en solo 21 dias:" + 3 resultados concretos como hechos (con emoji) + "Siguieron el plan solo 10 minutos por dia. Vos podes ser la proxima." Sin metaforas (nada de plantas) ni frases ambiguas.
3. CARGA CON TESTIMONIOS: tarjetas .tc (estrellas, comillas, avatar con inicial, nombre, "✓ hizo el test") que rotan con fundido mientras carga.
4. RESULTADO 100% PERSONALIZADO Y SIN RELLENO, en este orden: titulo con su nombre y nivel + medidor -> UNA sola respuesta suya, la mas fuerte ("Nos dijiste: ...") -> 1 linea de su categoria -> antes/despues -> "Tu plan te lleva a:" + lo que eligio querer (verde) -> TARJETA CANDADO "<Nombre>, tu plan de 21 dias esta listo ✓ 100%": paso 1 abierto y gratis (un ejercicio util ya), semanas 1-3 con 🔒, titulo visible y detalle borroso (blur 4px), y en rojo "Viste 1 de 4 partes. El resto de tu plan esta bloqueado." -> boton que late "🔓 Desbloquea mi plan completo" -> testimonios -> el mismo boton repetido. PROHIBIDO: resumen de todas sus respuestas, lista de 3 problemas, linea de tiempo 7/14/21/28, bloques de texto largos (Franco: "relleno").
5. TESTIMONIOS: estilo profesional de las tarjetas .tc del molde (aprobados por Franco tal cual); 3 en el resultado.
FILTRO ANTES DE MOSTRAR (ingenieria inversa [[ingenieria-inversa-quiz-v3-molde-aprobado-2026-11-30]]): todo numero dice quien/cuantos/cuanto tiempo/que lograron; cero metaforas o imagenes decorativas; nada que solo repita respuestas; algo gratis + lo demas visible y bloqueado; captura mobile + miniatura. Leer el HTML UNA vez a _staging y publicar con reemplazos chicos (ahorra tokens). Audio: Gemini 2x 503 = Whisper ya.
Objetivo del resultado: minima friccion y la sensacion "si no desbloqueo el siguiente paso me falta algo".

## CORTO, RAPIDO Y CON FOMO (Franco, 2026-11-27, manda sobre lo de abajo)
- LARGO: 7-9 preguntas en total (contando edad), maximo ~12 toques de portada a venta. Cada pregunta tiene que tocar una emocion o dar un dato para personalizar; si no, se saca. Carga 8-12 s, no mas.
- CONTINUAR: las preguntas de 1 opcion avanzan SOLAS al tocar, SIEMPRE. "Continuar" va SOLO donde es obligatorio: eleccion multiple y datos (peso/altura/nombre). Nunca mezclar en preguntas iguales.
- PUENTES SIN TOQUE EXTRA: el texto puente ("no estas sola", "elegiste X...") va como encabezado corto arriba de la pregunta siguiente, no como pantalla aparte con boton. Maximo 2 puentes en todo el quiz.
- IMAGENES: una por pantalla, TODAS distintas (prohibido repetir) y que ILUSTREN lo que dice esa pantalla (la emocion o la situacion exacta de la pregunta). En quiz-imagenes.md cada fila dice "que muestra y que emocion despierta"; imagen decorativa o repetida = CORREGIR. Si no hay imagen que sume, mejor emoji grande que una foto de relleno.
- VELOCIDAD: la PAGINA (desde que el servidor responde) muestra la portada en <0,6 s en 4G lento medido; el servidor de Impultienda tarda 0,5-1,2 s en responder y no depende de nosotros (medido 2026-11-27): total esperado 1,4-2 s. Medir servidor y pagina por separado (Chrome de trabajo con red limitada, Network.emulateNetworkConditions ~1,6 Mbps). Imagenes del quiz <=40 KB; solo la portada se carga al inicio, la siguiente se precarga al tocar; fuente del sistema (sin fuentes externas); JS minimo.
- FOMO Y EMOCION (FUNDAMENTAL): cada pregunta deja una intriga ("tu respuesta ya muestra un patron que tienen 7 de cada 10..."), la barra dice "faltan 2 para ver tu resultado", el diagnostico muestra el nivel y deja ver solo una parte ("lo que esto significa para vos y como salir esta en tu plan ↓"), para que quiera seguir leyendo. Recorrido emocional: identificacion -> dolor -> esperanza -> deseo de saber mas.

## Velocidad (compuerta: si no se cumple, no esta listo)
- Un solo HTML: CSS y JS en linea, sin librerias externas, sin fuentes externas pesadas (maximo 1 familia, font-display:swap).
- Cada pantalla es un <section> que se muestra/oculta con JS: CERO recargas de pagina entre preguntas ni al pasar a la venta.
- Imagenes en Recursos de Impultienda, WebP, <=60 KB las del quiz (<=120 KB las de la venta), con width/height fijos. La de la portada con fetchpriority="high"; la siguiente pantalla se precarga mientras la persona responde (new Image().src). Las de la pagina de venta, loading="lazy".
- Medir antes de "listo": firecrawl_scrape mobile:true con location del pais (regla 70/74) y tiempo de carga de la portada; la portada tiene que verse completa al instante en celular.
- Al pasar a la venta: scroll al tope y la venta ya esta en el mismo documento (no se pide nada al servidor).

## Psicologia del quiz (no puede faltar NINGUNA)
1. Curiosidad + "es para mi": portada con la promesa (nombre/promesa literales de Franco), el avatar ("mujeres +40") y "test de 1 minuto"; la primera respuesta (edad) ya esta en la portada: el primer toque es facil y ya empezo.
2. Esfuerzo invertido: pocas preguntas pero intensas (7-9, ver CORTO arriba), 1 por pantalla, barra de progreso que avanza rapido al principio.
3. Pertenencia: "No estas sola: es muy comun en mujeres como vos" + testimonios en la carga y en la venta (Franco 2026-11-27: permitidos en ofertas con quiz).
4. Espejo del dolor: opciones en primera persona con las palabras del cliente ("me miro al espejo y no me reconozco"); salen del banco de citas de voz-cliente.
5. Personalizacion visible: cada puente REPITE lo que eligio ("elegiste panza y cintura..."); el nombre y los datos (edad, peso, meta) aparecen en el diagnostico, en el plan y en el titulo de la venta ("Ana, tu plan para bajar 10 kg"). Que sienta que se lo hicimos a ella.
6. Educacion y objeciones: pantalla puente cada 2-3 preguntas que presenta el metodo y mata una objecion (precio, tiempo, dificultad, "ya probe de todo").
7. Numero propio: altura/peso/meta (o un puntaje) -> un numero (IMC, "bajar 10 kg", "nivel 7/10"). Lo medible hace creer en el plan.
8. Micro-compromiso: "¿Te comprometes 1 semana?" antes del resultado; todas las opciones avanzan (consistencia).
9. Anticipacion: carga de 8-12 s con checklist que se tilda ("analizando tu edad... tus habitos...") y %.
10. Diagnostico: el numero + SU respuesta mas fuerte + lo que quiere lograr en verde (ver MOLDE APROBADO; nada de listas de problemas).
11. Plan listo y bloqueado: tarjeta candado del MOLDE APROBADO (paso 1 gratis, semanas con 🔒 y borrosas, "Viste 1 de 4 partes"). Sin linea de tiempo.
12. Urgencia y movimiento (Franco 2026-11-27 lo pide en el quiz): "X personas estan haciendo el test ahora" en la portada (numero que varia en un rango chico) y "oferta disponible hasta hoy <fecha>" + el contador de 15 min de la regla 44 en la venta. Tambien "quedan X cupos" en el checkout/venta (Franco 2026-11-27, permitido en ofertas con quiz).
13. Ancla de valor: "Todo esto vale <tachado = precio/0,25> -> hoy <precio> (-75%)", bonus con valor, garantia 7 dias, FAQ, boton repetido.

## Venta dentro del quiz: portadas reales (Franco 2026-11-30, compuerta por script)
- B6 PRESENTACION = `<img>` de la portada principal + boton unico. B8 BONOS = un `<img src="portada/extras/bN">` (recurso de Impultienda) por bono. PROHIBIDO un emoji como portada (div.bk con 🕐/🙏/📜 = error de RO Angelicales).
- Marcar los bloques con comentarios `<!-- B6 PRESENTACION -->` y `<!-- B8 BONOS -->`, guardar el HTML publicado en `landing/publicada.html` y cerrar con `py -3 ~/herramientas/chequeo-lanzamiento.py compuertas <oferta>` en VERDE.

## Estructura fija del HTML
P0 portada (promesa + avatar + edad como botones + "X personas haciendo el test" + "✓ gratis · resultado al instante")
P1 pertenencia -> P2-P4 cuerpo/situacion/zonas (multiple) -> puente que repite -> P5-P7 dolor en 1a persona, intentos fallidos, por que fallaron -> puente objecion -> P8-P9 que quiere lograr, sintoma -> puente "como funciona" -> datos (altura, peso, meta con -5/-1/+1/+5 o regla deslizable; nombre opcional) -> "objetivo claro: 75 -> 65" -> habitos (rutina, sueno) -> micro-compromiso -> que resultado quiere primero -> (tras la pregunta 4: pantalla 57%) -> CARGA con testimonios -> RESULTADO con tarjeta candado -> VENTA (8 bloques, personalizada con sus datos) -> checkout.
Nichos sin peso (apego, oracion, dinero): el "numero propio" es un puntaje/nivel calculado de las respuestas, y la linea de tiempo usa la meta del nicho.

## Reglas que siguen valiendo
Precio solo con tokens {{price}}/{{original_price}} (regla 74); checkout solo email + nombre + apellido; 1 imagen congruente por pantalla y paleta de la oferta (identidad.md); idioma del mercado en todo; cero descargos medicos; mobile perfecto 360-414 px; Clarity, pixel+CAPI, UTMIFLOW como toda tienda. Las respuestas del quiz se guardan en localStorage para personalizar la venta (no hace falta servidor).

## Proceso en 1 vuelta (ingenieria inversa 2026-11-27: [[ingenieria-inversa-quiz-en-landing-unica-test-apego-ro-2026-11-27]])
- Recorrer cualquier quiz (propio o ajeno) con `~/herramientas/chrome-trabajo/recorrer-quiz.js` (Chrome de trabajo), nunca firecrawl_interact (se cuelga). Paywall en blanco a bots: 1 intento y SIN VERIFICAR.
- Un solo agente arma quiz + venta; las correcciones van al MISMO agente por SendMessage (ya tiene el contexto).
- Imagenes: primero reusar las ya hechas de la oferta; APIMart solo si falta una que ilustre.
- Cifras del copy de anuncios (preguntas, minutos) = las del quiz publicado, en el mismo paso; "copia identica" nunca pisa una cifra que cambio.
- Postcompra: 8 precios distintos y cada downsell < su upsell antes de dar por listo.
- Checkout: Impultienda solo recibe por link email/nombre/apellido (?name=) y ?upsells=; no cambia por nivel (doc oficial). Pasar ?name= y no pre-marcar bumps.

## Terminado =
Medicion en 4G lento (servidor y pagina por separado) + Recorrido completo en celular por firecrawl (o Chrome de trabajo) de portada a checkout, sin recargas, con las 13 piezas de psicologia marcadas en _staging/<oferta>/quiz-check.md, y landing-auditor APROBAR.


## Cierre obligatorio: ninguna campana en PAUSA sin dueno (Franco 2026-12-09)
Caso: Tablas Japon/Eslovaquia 08/12 quedaron en pausa (Chrome sin login de Impultienda), el chat cerro sin avisar y nadie las prendio. Si este trabajo termina con una campana armada sin prender:
a) Resolver el bloqueo por OTRA via antes de rendirse (reglas 48/75): conector MCP de Impultienda en vez de Chrome, Graph API con META_TOKEN en vez del conector, otro script/herramienta.
b) Si no se puede: anotarla en HOT.md (campana, cuenta, motivo, paso siguiente) y dejarlo en el resumen diario de Telegram (`py -3 ~/herramientas/telegram.py` encola; Franco 2026-12-10: solo URGENTE sale ya, mensaje simple: que campana, por que quedo en pausa, que hace Claude despues).
c) Nunca dar el trabajo por terminado con una campana en pausa sin dueno: el reporte final lista cada campana con estado ACTIVA / PROGRAMADA / EN PAUSA + motivo + donde quedo anotada.
