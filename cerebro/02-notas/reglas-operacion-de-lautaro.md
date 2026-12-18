---
type: nota
created: 2026-10-15
tags: [meta-ads, ofertas]
status: activa
moc: "[[moc-meta-ads]]"
source: "Lautaro, ordenes dadas entre 2026-10-12 y 2026-10-21 (memoria de su cerebro), entregadas a Nahue el 2026-10-15 y actualizadas para Nahue el 2026-10-21"
aliases: ["Reglas de operacion de Lautaro"]
---

# Reglas de operacion de Lautaro

## Punto clave
Son ordenes del dueno del negocio (Lautaro), no sugerencias: todo armado de Meta, toda
tanda de creativos y todo manejo de Drive las sigue hasta que Lautaro diga otra cosa.
Armado completo: [[reglas-armado-campanas-meta]]. Testeo y escala: [[protocolo-testeo-meta-ads]].
Actualizada 2026-10-21: descorche nuevo, fechas en carpetas y anuncios, 9x16 aparte, link de
Drive al terminar, UTM, una oferta activa por cuenta, pais de pago y testeos que no se bajan.
En un cerebro que no es de Nahue, esto es el criterio probado de Lautaro: punto de partida,
no criterio propio del dueno hasta que el lo confirme (regla 11).

## Meta Ads: armado
- Inicio: start_time del conjunto a las 00:00 del dia siguiente (-03:00, fecha de
  `python3 ~/herramientas/hoy.py`), salvo "subilos en el momento". Programar no es prender.
  Unica excepcion fija: el descorche (abajo).
- Venta: "Maximizar el numero de conversiones" (OFFSITE_CONVERSIONS), evento COMPRAS
  (PURCHASE), puja LOWEST_COST_WITHOUT_CAP. Nunca costo por resultado (sin COST_CAP, sin
  bid_amount, sin ROAS minimo) salvo orden. Nunca catalogo. Destino SIEMPRE la pagina de
  producto (/products/...), verificado en cada anuncio.
- Entrega: campana PAUSADA, conjunto y anuncios ACTIVOS, todo publicado por el conector
  (campana en PAUSED y despues ads_activate_entity con publish_as_active=false). Lautaro solo
  prende la campana.
- Pixel: el de la oferta tiene que verse desde la CUENTA (ads_get_datasets con el
  ad_account_id), no solo desde el portfolio; va en el conjunto (promoted_object) y en el
  seguimiento de cada anuncio (tracking_specs). Si no aparece, frenar y pedirle a Lautaro que
  lo conecte (el conector no puede).
- Reusar el pixel de la oferta (2026-10-19): si la oferta pasa a otra cuenta, se comparte el
  MISMO pixel al portfolio nuevo y se conecta a esa cuenta. No se crean pixeles nuevos salvo
  pedido o que compartir no sea posible (avisarlo en una linea antes de crear).
- Pagina: la que coincide con la marca e idioma de la oferta, buscada entre TODAS las paginas
  (ads_get_user_pages, no solo las de la cuenta). Si ninguna coincide, preguntar.
- Instagram INDISPENSABLE (2026-10-14): cuenta de IG de la oferta o "Usar pagina de Facebook".
  Prueba despues de publicar: effective_instagram_media_id en CADA creativo
  (ads_get_creatives). Si falta en alguno, la campana no esta entregada.
- UTM en TODO anuncio (2026-10-18), de cualquier tienda o cuenta, descorche incluido, en
  Seguimiento > Parametros de URL (url_tags), tal cual:
  `utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}`
  Por el conector va con el creativo INLINE en ads_create_ad (ads_create_creative no tiene
  url_tags y el creativo no se edita despues). Verificar en el primer anuncio de cada tanda
  antes de cargar el resto.
- Borrador limpio: lo reemplazado se BORRA en el mismo paso; no se pausa ni se renombra
  "VIEJO-". El conector no saca objetos del borrador (un DELETED queda a la vista): no crear
  de mas y tener pagina, pixel y link definitivos antes de crear. Lo trabado lo saca Lautaro
  con "Descartar borrador" en el Administrador: decirlo de entrada.
- Nombres: VENECIA = SOLO la estrategia 1-1-10 (CBO, 1 conjunto, 10 anuncios). Una ABO 1-1-1
  se llama "ABO TEST 1-1-1 | <pais> | <pagina>". Si pide "una venecia" y despues cambia a ABO,
  cambia tambien el nombre.
- Fecha en el nombre (2026-10-18): todo anuncio termina en " | DD-MM" con la fecha en que se
  subio a Meta, igual que las campanas ("... | 18-10").
- Una sola campana de testeo por mercado (2026-10-16): lo nuevo entra como conjuntos (1
  anuncio, 5 USD) a la ABO "| TESTEOS" ya prendida; nunca otra campana.
- Una oferta ACTIVA por cuenta publicitaria (2026-10-18): una cuenta puede servir a dos
  ofertas siempre que no esten activas juntas. Antes de armar, leer sus campanas (y
  borradores): si tiene OTRA oferta activa, no se arma ahi; se avisa y se propone otra
  cuenta. Si la orden nombra una cuenta que choca con el mapa de cuentas de la oferta, una
  linea de confirmacion antes de crear. Los choques se le marcan a Lautaro; no se mueve nada solo.
- Pais de pago de una cuenta (2026-10-20): Argentina o Estados Unidos, en USD, con la tarjeta
  de la LLC. Nunca Colombia (Meta suma 19 % de IVA encima de cada cobro). PROHIBIDO subir
  anuncios o mantener ofertas en cuentas que cobren IVA de Meta. El pais no lo muestra el
  conector: se ve en Facturacion y pagos -> Informacion del negocio -> Direccion. Antes de
  armar en una cuenta nueva, que Lautaro lo mire o leerlo ahi.

## Trafico = descorche
- Toda campana de TRAFICO es solo descorche: calentar una cuenta nueva para que Meta no la
  vea peligrosa. No se pregunta estructura ni presupuesto.
- Desde 2026-10-20 ("no lo hagas mas con tope, ponele 2usd diarios y ya cuando gaste 1 lo
  apaga el bot"): CBO a 2 USD/dia (daily_budget 200), SIN presupuesto total y SIN fecha de fin
  (ni stop_time ni end_time en los conjuntos). Arranca EN EL MOMENTO (sin las 00:00) y se
  publica activa. Se apaga al gastar 1 USD; mientras no haya un bot que lo haga solo, se
  revisa a mano y se avisa. Reemplaza el tope de 1,5 USD del 2026-10-19.
- 3 conjuntos x los mismos 5 anuncios. Creativos inofensivos (perritos, paisajes): imagenes
  ya existentes o las mas baratas posibles, nunca una tanda cara. LINK_CLICKS a WEBSITE.
- Despues de subirla: carpeta en Drive con esas imagenes.

## Testeo, escala y lo que esta pausado
- Testeos NO se bajan (2026-10-20): ni el presupuesto de la campana de testeo ni el de sus
  conjuntos. Los cortes por ROAS son solo para CBO de volumen. Si el nombre dice TESTEO,
  TESTEOS, ABO TEST o es una 1-1-1, solo se reporta. Una orden puntual de Lautaro sobre un
  testeo vale porque es suya.
- Presupuestos: en su propio chat Lautaro delego subir y bajar presupuestos de campanas
  ACTIVAS (2026-10-20). Esa delegacion es de su chat: en el cerebro de Nahue sigue la regla
  dura 14 (se prepara y Lautaro da la orden) salvo que el lo autorice por escrito para Nahue.
  Nunca incluye prender campanas nuevas ni lo pausado.
- Antes de prender algo pausado: mirar el registro de actividad de la cuenta
  (ads_account_get_activity_logs). Si lo pauso Lautaro en las ultimas 24 h, no se prende con
  un "si" suelto: una linea "La pausaste vos a las HH:MM, ¿la prendo igual?".
- Anuncios con buen costo por carrito (2026-10-16): se analizan SIEMPRE, incluidos los
  rechazados. Abrir sus imagenes y decir que tienen en comun y en que se diferencian de los
  caros, y el riesgo de rechazo. El carrito se registra incompleto: no es la unica senal.

## Creativos
- Mejorar lo existente, no repetir (2026-10-15): antes de rehacer, abrir la version anterior,
  anotar 3 o mas defectos concretos y volver cada uno instruccion; despues comparar lado a
  lado y rehacer lo que no la supere. Decir que mejoro.
- Molde del que vende (2026-10-21): antes de una tanda, mirar los anuncios CON COMPRAS de la
  cuenta y el mercado que mejor vende esa oferta, abrir esas piezas y usarlas de molde
  (escena, producto en cuadro, remate), adaptadas al idioma. No inventar escenas nuevas sin
  compararlas contra esas.
- Releer el criterio de la oferta justo antes de escribir los prompts (no al inicio de la
  sesion): la seccion "Criterio del dueno" de la nota de imagenes de la oferta y su marca
  local por pais. La marca de la pieza sale de ahi, nunca de una referencia.
- Oferta de contenido para adultos (2026-10-21): en ningun anuncio se ven nalgas (tanga de
  espaldas, de rodillas o encima), aunque esten desenfocadas atras. Plano de la cintura para
  arriba o pareja de frente o de costado con la cadera tapada. Abrir cada pieza y la
  miniatura de cada video antes de entregar.
- UGC (2026-10-17): SIEMPRE gancho viral, cortes dopaminicos, graficos, subtitulos dinamicos,
  urgencia y un CTA clarisimo con flecha; acelerado x1,2-1,3; el producto en el video igual
  al real. Procedimiento: [[ugc-ia-dopaminico-procedimiento]].
- Pagina de Facebook de una oferta: perfil y portada de nivel profesional, en lo posible una
  persona sosteniendo el producto; perfil legible en circulo chico; portada 1640x624 con el
  producto centrado. Buscar primero en los assets de la oferta; si hay que generar, cotizar antes.
- Presentacion (bio) de una pagina de Facebook, en el idioma de la oferta y con emojis:
  (1) titulo corto + emoji; (2) promesa en una linea; (3) tres atributos separados por " · ";
  (4) prueba social con emoji de estrella; (5) distintivo "Pagina oficial / Tienda oficial de
  ... · L'originale" con emoji; (6) llamado a la accion con emoji de flecha hacia abajo.
  Lautaro rechazo imponer "solo numeros reales" en la prueba social: si hay un riesgo puntual
  (Meta, salud), va en una linea al lado, sin aplicarlo.
- Lo que Lautaro le dijo a las apps (2026-10-11, no reconfirmado): anuncios de Meta en 3
  partes (texto principal corto con emojis, titulo corto con emoji, descripcion con un
  testimonio de 5 estrellas); prompts de imagen en ingles, muy detallados, con pequenos
  defectos para realismo y el texto dentro de la imagen en el idioma del mercado; guiones de
  40-60 s que corten el scroll.
- Timers (2026-10-18): ningun contador, cuenta regresiva o "vence hoy" de landing, checkout o
  post-compra se cambia, se apaga ni se propone sacar.
- Resenas (2026-10-14): no pedir que se reemplacen las resenas de las landings ni nombrarlas
  como causa en un diagnostico.

## Drive
- Cada oferta: POR SUBIR / SUBIDOS / WINNERS (WINNERS = ejemplos para armar o pedir creativos).
- Una carpeta por tanda o pedido, que arranca con la fecha de creacion ("DD/MM <IDIOMA> ...").
  En la raiz SOLO las 4x5 (lo que se sube a Meta); las 9x16 en la subcarpeta "9x16 (las mismas
  N, formato historia)" (2026-10-19). Al pasar el link: "N imagenes".
- Al subirla a Meta: la carpeta pasa a SUBIDOS y se renombra "SUBIDO DD/MM - <nombre>" con la
  fecha de subida (2026-10-18). Las viejas con "SUBIDO - " no se tocan sin pedido.
- Si el POR SUBIR de la oferta esta vacio: buscar en TODOS los POR SUBIR y mirar los nombres
  de archivo; confirmar antes de subir (ya hubo tandas archivadas en la oferta equivocada).
- Al terminar una tanda (imagenes o videos, subidos o listos para subir) se avisa CON el link
  de su carpeta de Drive y "N imagenes + M videos" (2026-10-21). Sin Drive la tanda no esta
  entregada: la ruta de _staging o mandar los archivos sueltos no alcanza.
- Mover un archivo de Drive solo lo puede su dueno; renombrar si se puede como editor. Lo que
  Nahue sube a su Drive personal solo lo mueve Nahue: Lautaro pidio pasarle la propiedad a la
  cuenta que usa su conector. [[2026-10-13-drive-editor-no-mueve-archivos-ajenos]]

## Avisos y comunicacion con Lautaro
- Menos palabras (2026-10-18, regla dura 21): resultado + lo que falta + una recomendacion. Decir lo que se
  cree mejor y por que en una linea, aunque la orden diga otra cosa: lo reversible se ejecuta
  y la alternativa se avisa; plata y escala siguen siendo su boton.
- Lo que Lautaro dice que ya vio en sus cuentas se toma como dato y no se re-verifica. La
  regla 9 aplica a lo que afirma Claude o una maquina.
- Avisos de cambios en campanas: primero la cuenta con su oferta y su portfolio; debajo, una
  campana por linea "nombre: antes - despues" (presupuesto o puja); linea en blanco entre
  campanas. Nunca una campana sin cuenta, oferta y portfolio.
- Pedirle algo tecnico: (1) que gana el, en una linea y sin siglas; (2) si es urgente;
  (3) pasos numerados con los nombres tal como aparecen en pantalla; el objeto a tocar (pixel,
  cuenta) con su nombre e ID leidos hoy, no copiados de una nota vieja.
- Profit: siempre NETO (ventas - comisiones de la pasarela - gasto de Meta). Comisiones que
  declaro Lautaro: Shopify 7 %, Impultienda 8,5 %.
- Material externo (llamadas, videos, guias): se guarda estructurado y con cruce contra el
  negocio: que ya se hace, que choca con el criterio de Lautaro (decide el) y un plan con
  primer paso y quien lo hace. Lo ajeno queda marcado como ajeno en source:.

## Navegador y herramientas
- Pestanas: cada script abre la suya y la cierra, tambien si falla. Al terminar, cerrar las de
  scripts viejos sin tocar las que usa otro chat o el usuario (si la URL cambia sola, hay
  alguien). Dejar una pestana abierta por Chrome: sin ninguna, connectOverCDP falla.
- Playwright MCP usa un solo perfil: si otra sesion lo tiene ("Browser is already in use"),
  no matarlo. En paralelo hace falta --isolated en la config del MCP (la cambia el usuario).
- Subir archivos grandes a Drive: el conector sube solo base64 inline. Lo que anda es Chrome:
  parchear HTMLInputElement.prototype.click por javascript_tool, Nuevo -> Subir archivo,
  file_upload (maximo 10 MB por llamada; videos comprimidos a ~9,4 MB con ffmpeg en 2
  pasadas) y verificar por el conector (search_files, tamano igual al local).
- APIMart es una API REST, no un MCP: se usa con scripts. La clave vive en una variable de
  entorno o en ~/herramientas/.env, nunca en el vault ni en el chat. Cada llamada gasta
  saldo: cotizar y pedir OK.

## Aplicacion
Leer antes de cada armado o tanda. Si una orden de Lautaro contradice algo de aca, manda la
orden mas nueva: se aplica y se actualiza esta nota con fecha.
