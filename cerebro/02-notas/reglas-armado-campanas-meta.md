---
type: nota
created: 2026-10-12
tags: [meta-ads]
source: "Lautaro, cerebro propio (criterio declarado en sus sesiones 2026-10-12 a 2026-10-20; hallazgos verificados en sus cuentas), destilado para Nahue 2026-10-21"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Reglas fijas de armado de campanas en Meta"]
---

# Reglas fijas de armado de campanas en Meta

> NOMBRE DE CAMPANA (Franco, 2026-12-05): "<Pais> <nombre de la oferta en ESPANOL> - dd/mm/aa" (fecha de inicio). Solo la campana; conjunto, anuncios y tienda no cambian. RENOVACIONES (Franco, 2026-12-08): campana de renovacion de anuncios = "<Pais> <Oferta> - RENOVACIONES - dd/mm/aa", ej. "Japón S/O - RENOVACIONES - 09/12/26".

## Punto clave
Todo conjunto de venta va en "maximizar el numero de conversiones" con evento COMPRAS, sin
costo por resultado y sin catalogo, con destino a la pagina de PRODUCTO. Claude entrega todo
publicado con la campana en pausa y conjunto y anuncios activos: Lautaro solo prende la
campana. Todo anuncio lleva los UTM fijos y sale en Instagram. Rige hasta que Lautaro diga
lo contrario. Actualizada 2026-10-21 con las reglas 13 a 20 de su cerebro.

## Detalle
Criterio declarado por Lautaro el 2026-10-12 ("queremos vender"):
1. Objetivo de rendimiento: maximizar el numero de conversiones.
2. Evento de conversion: Compras, siempre.
3. Nunca objetivo de costo por resultado/compra (puja de volumen mas alto) salvo orden.
4. Nunca catalogo.
5. Destino: pagina de producto (/products/...), nunca la pagina principal.
6. Inicio 00:00 del dia siguiente (hora Buenos Aires), salvo "subilos en el momento".
7. Entrega: publicado, campana PAUSADA, conjunto y anuncios ACTIVOS.
8. El pixel de la oferta tiene que estar conectado a la cuenta publicitaria (no solo al
   portfolio) y cargado en el conjunto y en el seguimiento de cada anuncio. Y tiene que
   recibir la COMPRA: en Impultienda cada pixel lleva SU token de API de conversiones (sin
   token no le llega ninguna compra; regla dura 23). Antes de prender o escalar, "Comprar - Ultima
   recepcion" del pixel tiene que ser posterior a la ultima venta de la tienda; si la tienda
   vende y el pixel no, no se decide con datos de Meta (2026-10-19: una cuenta paso 8 dias sin
   compras en Meta mientras la tienda vendia).
9. Sin cuenta de Instagram, la identidad en Instagram es la pagina de Facebook.
10. El borrador se entrega limpio: lo reemplazado se borra en el mismo paso, nada
    duplicado ni "VIEJO" a la vista.
11. Pagina de Facebook: la de la oferta en ese idioma, buscada entre TODAS las paginas de
    Lautaro (no la unica que muestra la cuenta). Si ninguna coincide, se pregunta.
12. Drive: cada oferta tiene POR SUBIR / SUBIDOS / WINNERS. Lo subido a Meta pasa a
    SUBIDOS; WINNERS se usa de ejemplo para creativos nuevos.
13. Nombres (2026-10-13): "VENECIA" es SOLO la estrategia CBO 1-1-10. Una ABO 1-1-1 (un
    conjunto por anuncio con presupuesto propio) se llama "ABO TEST 1-1-1 | pais | pagina".
    Fecha en el nombre (2026-10-18): toda carpeta de tanda en Drive arranca con la fecha en
    que se creo ("DD/MM <IDIOMA> ..."); al subirla a Meta se renombra "SUBIDO DD/MM -
    <nombre>" con la fecha de subida. Todo anuncio termina en " | DD-MM", la fecha en que se
    subio a Meta (igual que las campanas: "... | 18-10").
14. Trafico de descorche: optimizacion clics en el enlace (LINK_CLICKS) y destino sitio web;
    hay cuentas no habilitadas para "visitas al perfil" (verificado 2026-10-13). Arranca EN EL
    MOMENTO (unica excepcion a las 00:00; 2026-10-19). SIN TOPE (2026-10-20: "no lo hagas mas
    con tope, ponele 2usd diarios y ya cuando gaste 1 lo apaga el bot"): CBO 2 USD/dia, sin
    presupuesto total ni fecha de fin; se apaga al gastar 1 USD. Hasta que un bot lo haga
    solo, se revisa a mano. Las de venta siguen a las 00:00.
    [[2026-10-13-meta-ads-trafico-descorche-link-clicks]]
15. El conector puede meter un catalogo en la campana al CREARLA (2026-10-13): leer el
    promoted_object recien creado y vaciarlo. [[2026-10-12-meta-borrador-se-convierte-en-catalogo]]
16. INDISPENSABLE (2026-10-14): no se entrega ninguna campana cuyos anuncios no salgan en
    Instagram, con cuenta de IG o con "Usar pagina de Facebook". Prueba: cada creativo trae
    effective_instagram_media_id (ads_get_creatives). Regla dura 18 de CLAUDE.md.
    [[payload-dorado-anuncio-meta]]
17. UNA SOLA CAMPANA DE TESTEO por mercado (2026-10-16): todo testeo nuevo se suma como
    conjuntos nuevos (1 anuncio por conjunto, 5 USD) a la ABO de testeo ya prendida
    ("ABO TEST 1-1-1 | <pais> | <pagina> | TESTEOS"), nunca una campana nueva.
18. UNA OFERTA ACTIVA POR CUENTA PUBLICITARIA (2026-10-18): antes de armar en una cuenta se
    leen sus campanas y borradores; si tiene otra oferta activa, no se arma ahi. Detalle en
    [[reglas-operacion-de-lautaro]].
19. UTM EN TODO ANUNCIO (regla dura 20 de CLAUDE.md; 2026-10-18: "apliques de ahora en mas siempre los utms de
    impultienda a mis anuncios"). Cualquier tienda (Impultienda o Shopify) y cualquier
    cuenta, descorche incluido. Cadena exacta, sin tocar:
    `utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}`
    - Fuente: panel de Impultienda, Configuracion > Meta / Tracking > UTMIFLOW ("Pega esto en
      Meta para atribuir las ventas a cada anuncio... Cruza el gasto con tus ventas por ID de
      anuncio"). utm_id es el ID del ANUNCIO, no de la campana.
    - Sin la cadena, Meta ya agrega utm_source=fb, utm_medium=paid y los IDs de campana,
      conjunto y anuncio; la cadena suma los NOMBRES y deja utm_id = ID del anuncio, que es por
      donde cruza UTMIFLOW.
    - Donde va: url_tags del creativo (se fija al crear el creativo y no se edita despues). En
      el Administrador: anuncio > Seguimiento > Parametros de URL.
    - Por el conector: ads_create_creative NO tiene url_tags y ads_creative_update no lo
      cambia. El anuncio se crea con el creativo INLINE en ads_create_ad:
      {"object_story_spec":{...},"url_tags":"<cadena>"}. En el primer anuncio de cada tanda se
      verifica por artefacto (Seguimiento > Parametros de URL, o el link de
      ads_get_ad_preview) antes de cargar el resto.
    - Hallazgo (2026-10-18, cuenta con borrador): el creativo INLINE quedo con error de
      borrador 2446880 "WhatsApp number required" (6 intentos). Anduvo ads_create_creative
      (con instagram_user_id) + ads_create_ad con creative_id, que sale SIN UTM: los UTM se
      cargaron despues en el Administrador. Esa via choca con hook-armado-meta (frena
      creative_id): decidirlo con Lautaro antes.
    - Lo ya publicado: se edita EN EL LUGAR por API; si la API no puede, en el Administrador con Claude in Chrome (SEGURIDAD META, nunca el Chrome de trabajo) (ads_update_entity no cambia
      el creativo). Abrir adsmanager.../manage/ads/edit/standalone?act=<cuenta>&selected_ad_ids=<ids>,
      Seguimiento > Parametros de URL, pegar, Cerrar y "Publicar" de la barra. Queda el mismo
      ID de anuncio; Meta le crea un creativo nuevo, lo manda a revision otra vez y reinicia el
      aprendizaje del conjunto.
    - TRAMPA: el dialogo "Revisar borradores" que abre "Publicar" trae TILDADOS borradores
      NUEVOS ajenos de la misma campana (de otro chat o de otra persona). Recorrer la lista
      entera (se dibuja de a 13 filas), destildar todo lo que no sea "ACTUALIZADO" propio y
      recien ahi publicar.
20. PAIS DE PAGO DE UNA CUENTA NUEVA (2026-10-20): Argentina o Estados Unidos, divisa USD,
    pagando con la tarjeta de la LLC; NUNCA Colombia (Meta suma 19 % de IVA encima de cada
    cobro sin NIT colombiano). PROHIBIDO anunciar o mantener ofertas en cuentas con IVA de
    Meta. El pais se fija en "Seleccionar ubicacion y divisa" al cargar el primer pago y el
    conector NO lo muestra: antes de armar en una cuenta nueva, verlo Claude por API o Claude in Chrome (nunca pedirselo a Lautaro, regla 27),
    en en Facturacion y pagos -> Informacion del negocio -> Direccion.

Compuerta: ~/herramientas/hook-armado-meta.py frena altas que rompen 1-5, 8 y 11 (mapa de
paginas en ~/herramientas/paginas-por-dominio.json, si existe). Exceptua trafico/descorche. Desde 2026-11-10 tambien frena el creativo (create_ad o update con creativo) sin inline_comment OPT_IN (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), Franco 2026-12-05), con otras mejoras o con asset_feed_spec.
Desde 2026-10-18 tambien frena todo ads_create_ad sin los UTM de la regla 19 (o con
creative_id), descorche incluido. Funciona solo si esta registrado en ~/.claude/settings.json
(lo registra el usuario, no Claude).

Hallazgos operativos verificados en cuentas reales:
- En una cuenta con catalogo, un BORRADOR abierto en el Administrador aparece convertido:
  catalogo, carrusel "product.name", link a la home, puja de 100 USD, inicio "ahora". Paso 3
  veces. Publicado por el conector y despues editado, anduvo bien.
- El conector no conecta pixeles a cuentas ni descarta objetos de un borrador.
- Imagenes de Drive a Meta: usar lh3.googleusercontent.com/d/<ID> (la URL de descarga
  directa falla con imagenes; con videos si anda).

## Rehacer = borrar lo anterior (Franco, 2026-11-17; regla 65)
Si un anuncio/conjunto/campana/borrador se rehace, lo viejo se borra en Meta en el mismo paso (status=DELETED; creativos huerfanos ads_creative_delete). Antes de crear: listar; despues: contar. La campana queda con exactamente los anuncios de la ficha (hoy 3), no 6. Nunca borrar activos con gasto/ventas sin orden de Franco.

## Aplicacion
Antes de cada armado: chequear pixel en la cuenta, cuenta sin otra oferta activa y con pais
sin IVA, armar con estas reglas, releer el borrador y publicarlo en pausa por el conector.
Operacion diaria: [[reglas-operacion-de-lautaro]]. Testeo: [[protocolo-testeo-meta-ads]].

## Tipo de anuncio en el nombre (Franco, 2026-11-14; todas las ofertas)
Todo anuncio que se sube a Meta arranca con su tipo: "PS - " si es Problema-Solucion, "PC - " si es de Prospeccion. Ej.: "PS - Nombre del archivo | 14-11". Asi se distingue en cualquier oferta sin abrir el video. Solo cambia el nombre de los anuncios nuevos; lo ya publicado no se renombra salvo orden de Franco. Antes de crear cada anuncio se decide el tipo y se verifica en el borrador (meta-auditor).

## Checklist fijo por anuncio (Franco, 2026-11-10; todas las ofertas)
Inicio manana 00:00 hora AR (Franco 2026-12-01; la cuenta francia esta inactiva, regla 60) · misma pagina FB en Instagram (sin via por conector: queda el default, la pagina de Facebook; dato, no paso de Franco) · destino = landing de la oferta con "Destinos personalizados" TODO apagado (destination_spec WEBSITE_AND_SHOP_OPT_OUT) · texto principal LARGO literal al avatar ideal (dolores, deseos, beneficios, promesa, storytelling congruente; angulo distinto por video) · titulo con la oferta en idioma del mercado · 1 descripcion (link_description; asset_feed_spec dinamico no sirve en Ventas) · CTA "Ver detalles" (SEE_DETAILS) · IA solo inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), Franco 2026-12-05) DESDE EL BORRADOR (prioridad: todo certificado al 100% antes de publicar, no se corrige despues) via degrees_of_freedom_spec.creative_features_spec (el conector lo permite; se aplica tambien al creativo YA publicado re-enviandolo completo + activar; no se lee en vivo, solo eco del borrador). SI META RECHAZA UN ANUNCIO (Franco, 2026-11-10): avisarle, hallar la causa, corregir, republicar y verificar vivo (ACTIVE, sin DISAPPROVED/WITH_ISSUES; IN_PROCESS = releer). Detalle: [[payload-dorado-anuncio-meta]].

PRESUPUESTO EN LA CAMPANA (CBO) POR DEFECTO (Franco, 2026-11-29, regla dura): toda campana nueva, modelada, clon, replica o ampliacion de idioma/mercado lleva daily_budget en la campana (bid_strategy LOWEST_COST_WITHOUT_CAP) y el conjunto sin daily_budget. Solo las BIDCAP llevan presupuesto en el conjunto ([[procedimiento-armar-bidcap-copia-campana]]), o lo que Franco pida distinto. Las ABO ya publicadas se dejan como estan. DUPLICAR TAMBIEN (Franco, 2026-11-30): ads_duplicate_entity copia el presupuesto del ORIGINAL; si el original es ABO, la copia sale ABO. Tras duplicar y ANTES de publicar: daily_budget a la campana (bid_strategy LOWEST_COST_WITHOUT_CAP) y conjunto sin daily_budget; verificar por lectura (campana con daily_budget, conjunto sin) en CADA campana creada. Error: variaciones POV S/O 30/11, HU/GR/CZ salieron ABO por duplicar originales ABO. Error que lo origino: meta-armador decia "ABO" desde 2026-11-25 y muchas ofertas salieron con presupuesto en el conjunto.

- HORA DEL CAMBIO (Franco 2026-12-05): en campana viva los anuncios nuevos/de reemplazo nacen en PAUSA; activar nuevos y borrar viejos a las 00:00 AR del dia siguiente, nunca a mitad del dia (Meta comprime el presupuesto del dia).

## Cuentas y paginas (Franco, 2026-12-18; reemplaza Cuenta unica 2026-12-11)
CP CEREBRO (act_<CUENTA_META>) y CP CEREBRO 2 (act_<CUENTA_META>) quedaron DESHABILITADAS por Meta (2026-12-18): solo lectura de historial. Toda campana nueva se crea en el portfolio MindSet Primero: lanzar/modelar/clonar en testeo = TESTEOS GLOBAL act_<CUENTA_META> (max 10 nuevas por dia de inicio); escalar/replicar/renovar/idioma/BIDCAP = ESCALA Winners act_<CUENTA_META>; Sabiduria Oculta = ESCALA GLOBAL S/O act_<CUENTA_META>. Pagina Create True Life <ID> (S/O: <ID>), sin instagram_user_id. La cuenta la da cuenta-del-dia.py. Si el pixel de la oferta no esta asignado a la cuenta, compartir-pixel.py antes de crear. Freno: hook-armado-meta.py, meta_ads.py y vigilante.py (alarma). Texto completo: regla 60 de [[ficha-regla-anuncios-meta]].
