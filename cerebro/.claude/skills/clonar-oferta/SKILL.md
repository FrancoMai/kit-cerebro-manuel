---
name: clonar-oferta
description: Clona o duplica una oferta YA lanzada en otro mercado (otro pais/idioma). Usar cuando Franco diga "clona X", "duplica X", "replica X en <pais>". Es un proceso APARTE de lanzar-oferta: copia literal y solo traduce. Nunca usar con ofertas nuevas.
---
## Reglas vigentes (PLAN-FICHAS, Franco 2026-12-11)
**PRIMER PASO OBLIGATORIO:** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py clonar oferta-precios anuncios-meta --pieza skill-clonar-oferta` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de abajo choca con la ficha, manda la ficha. (La inyeccion automatica con !`...` queda pendiente: el chequeo de permisos la bloquea y la skill no carga, medido 2026-12-11.)


- CANDADO DE OFERTA (Franco 2026-11-29, regla dura; caso: el trabajador del bebe se compacto y armo la Biblia de otro chat): (1) al arrancar, `py -3 ~/herramientas/candado-oferta.py tomar _staging/oferta-<slug> --chat <ID> --link "<link de Franco>" --id <page id del competidor o slug>`; OCUPADA o CARPETA EQUIVOCADA (la carpeta no menciona el id en modelo/brief/estado) = no trabajar ahi, avisar a Franco en 1 linea. (2) El prompt del trabajador lleva la carpeta FIJA y el link; PROHIBIDO leer o escribir otra carpeta oferta-* ni elegir carpeta por "la mas reciente". (3) Tras compactar o retomar: `verificar` antes de escribir; NO ES TUYA = volver a la carpeta del link de tu pedido original. (4) La carpeta se FIJA AL ARRANCAR (antes del nombre de la oferta: oferta-<pais>-<id del link o fecha-hora>) y NO se renombra ni se crea otra despues; prohibido en el prompt del trabajador 'crea/renombra _staging/oferta-<slug>'. (5) Tras compactar o si muere un trabajador: `candado-oferta.py mia` da TU carpeta; jamas deducirla por fecha, por ruta.txt de otro o por 'la que ya existe'. (6) Al crear la tienda: `candado-oferta.py tienda <carpeta> <store_id>` (el hook frena a otros chats en esa tienda). (7) Antes de retomar una oferta cortada: ListAgents; si otro chat la esta armando, no tocar. (8) Al lanzar: `candado-oferta.py liberar <carpeta>`. BLOQUEO AUTOMATICO v3 (hook-candado-oferta.py): carpeta o tienda de otro chat (DUENO.txt vivo <72 h) = escritura, lectura por Bash/Read y escritura en su tienda de Impultienda negadas. `tomar` sin --chat usa el id del chat; el trabajador se lanza con lanzar-trabajador.ps1 (ver MODO HIBRIDO), que lo anota como ayudante del candado; ya no se usa $env:CEREBRO_DUENO.
- MODO GERENTE (Franco 2026-12-09, se SUMA al modo hibrido): si este chat es el GERENTE (skill gerente), el trabajador se lanza con `py -3 ~/herramientas/gerente/gerente.py lanzar <carpeta> <carpeta>/pedido-trabajador.md` y NO se corre vigilar-trabajador.py: lo cuida la tarea Cerebro-Gerente-Vigilante y se ve en la torre. Chat suelto: sigue igual que abajo. El trabajador no toca CLAUDE.md, MEMORY, 04-lecciones, MOCs, HOT ni git (propone en _staging/aprendiz-propuestas) y avisa con `py -3 ~/herramientas/gerente/aviso.py`. [[procedimiento-modo-gerente-y-torre]]
- MODO HIBRIDO (Franco 2026-12-02, reemplaza toda receta vieja de `claude -p`): la oferta la arma UNA sesion de fondo por oferta, lanzada SOLO con `powershell -NoProfile -File ~\herramientas\lanzar-trabajador.ps1 -Carpeta <carpeta del candado> -Pedido <carpeta>\pedido-trabajador.md` (claude --bg: sesion completa, visible con `claude agents`, Franco la mira con `claude attach <id>`, se retoma con su memoria). El script la anota como AYUDANTE del candado (ella y sus agentes escriben sin chocar). Adentro: agentes en paralelo y en segundo plano permitidos, meta-vigia incluido (la sesion no muere al responder). Inmediatamente despues el chat duenio corre en segundo plano CON LA HERRAMIENTA PowerShell (desde Bash de fondo falla: py no existe, medido 2026-12-02) `py -3 ~\herramientas\vigilar-trabajador.py <carpeta>`: VEREDICTO-FINAL = avisar a Franco; DESTRABA SOLO, sin Franco: CAIDA = la retoma con su memoria; QUIETA (termino sin veredicto o espera algo) = la retoma con "segui, nadie te va a responder" y su ultima pantalla; TRABADA (45 min sin avance) = la frena y la retoma con su ultima pantalla y orden de cambiar de enfoque; 4 destrabes sin avance = MUERTO y el chat duenio termina la oferta el mismo desde estado.md. Bitacora: <carpeta>igilante.log. Prohibido `claude -p` para ofertas, flags de permisos (--dangerously-skip-permissions, --permission-mode) y worktrees. Varias ofertas a la vez = un trabajador por oferta, cada uno con su candado. Requiere en ~/.claude/settings.json `"worktree": {"bgIsolation": "none"}` (sin eso la sesion de fondo no puede escribir en el cerebro; el script sale 3 "SIN AJUSTE" y la oferta se arma en el chat duenio con agentes, como antes, sin pedirle nada a Franco).

- CUENTA Y ADAPTAR (Franco 2026-12-18, reemplaza CUENTA UNICA CP CEREBRO): todo clon/ampliacion se CREA en la cuenta que da `py -3 ~/herramientas/cuenta-del-dia.py <inicio> --reservar <carpeta>` (Franco 2026-12-18: testeo/clon = TESTEOS GLOBAL act_<CUENTA_META>, max 10 nuevas por dia; escala/replica/idioma/renovacion/BIDCAP = ESCALA Winners act_<CUENTA_META>; Sabiduria Oculta = ESCALA GLOBAL S/O act_<CUENTA_META>; CP CEREBRO y CP CEREBRO 2 deshabilitadas, solo lectura de historial) [[ficha-regla-anuncios-meta]], aunque el original haya corrido en CP CEREBRO / CP CEREBRO 2 (deshabilitadas). Si la oferta es regional (ingredientes/tradiciones de un pais), libro, bonos, landing, imagenes y videos se ADAPTAN al mercado nuevo, con nombre y promesa traducidos fiel.

# clonar-oferta (regla 70 del cerebro; Franco 2026-11-19)

**Palabras que lo activan:** clona, duplica, replica la oferta X en <pais>. Si es una oferta nueva de cero ("lanza X") es otra skill: lanzar-oferta. NUNCA mezclar: aca no se usan landing-constructor, oferta-investigador, creador-creativos ni las reglas 58, 59 (b, c) ni la ficha 1-1-3.

## Principios (decididos por Franco 2026-11-19)
- **CLONAR = COPIAR Y PEGAR LA ULTIMA VERSION VIVA (Franco, 2026-11-19).** Se duplica exactamente lo que esta publicado AHORA (Impultienda, Meta, carpeta final de videos), no lo de _staging ni versiones viejas: el original pudo cambiar. Antes de activar se re-compara contra lo vivo.
- **NORMA FUNDAMENTAL: NADA EN OTRO IDIOMA QUE EL DEL MERCADO.** Libro, anuncios, landing, imagenes, portadas, videos, checkout, mails, todo traducido. Lo unico que cambia es el idioma (y precio local/dominio); el resto, identico. clon-auditor busca restos del idioma de origen en cada pieza.
1. **El ORIGINAL MANDA.** El clon tiene EXACTO lo que tiene el original: si tiene 5 bumps y 4 anuncios, el clon lleva 5 y 4. Las reglas de oferta nueva no se aplican.
1b. **Orden literal de Franco sobre campanas (2026-11-29):** "incluyendo idioma" = UNA campana de idioma con el pais dentro; copiar su frase literal en worker-clon.txt con cuantas campanas van. [[2026-11-29-orden-incluyendo-idioma-es-una-sola-campana]]
2. **Clon literal (regla 62a):** mismo ebook, landing, videos, gancho, guion y orden; solo cambian idioma (con variante local), precio = el del ORIGINAL VIVO (Franco 2026-11-28; nunca D5), dominio, voz y subtitulos. PISO (Franco 2026-12-11): si el original vivo esta en menos de 19,99 USD, el clon de una ganadora sube a 19,99 USD (redondeo arriba en moneda local) y bumps/upsells/downsells suben en la misma proporcion; excepcion solo India y Filipinas (12,99 USD) [[regla-precio-minimo-front-y-paises-pobres]].
3. **"Clona X en <pais>" = orden de activar** (regla 14): si clon-auditor y meta-auditor dan APROBAR, Claude activa solo. Presupuesto 15 USD/dia.
4. Sigue valiendo: 16 (cobro-por-mercado primero), 20 (UTM), 23 (CAPI), 60 (la cuenta que da `py -3 ~/herramientas/cuenta-del-dia.py <inicio> --reservar <carpeta>` (Franco 2026-12-18: testeo/clon = TESTEOS GLOBAL act_<CUENTA_META>, max 10 nuevas por dia; escala/replica/idioma/renovacion/BIDCAP = ESCALA Winners act_<CUENTA_META>; Sabiduria Oculta = ESCALA GLOBAL S/O act_<CUENTA_META>; CP CEREBRO y CP CEREBRO 2 deshabilitadas, solo lectura de historial) [[ficha-regla-anuncios-meta]]), 65 (borrar sobrantes), 68 (1 pixel por tienda), 43/69 (navegador de turnos), D26 pata 2 (pixel compartido; SIN conversion personalizada por dominio: Franco 2026-11-23 "no lo hagas"), D41 (Rumania primer pais en ofertas nuevas desde 2026-11-26; no aplica al clon).

## Orquestacion (Claude es el orquestador; carpeta `_staging/<oferta>-<pais>/` con `estado.md` que declara `origen: <carpeta del original>`)
> Boton de Impultienda prohibido mientras cobre tokens (Franco 14/12).
0. `consultar-cerebro.py clonar oferta`. Confirmar pais destino y que el original tiene ventas/aprobacion (si no, avisar en una linea).
1. **cobro-por-mercado** del pais (regla 16).
2. Agente **clon-extractor** -> `manifiesto-origen.md`.
3. En paralelo (independientes): **clon-traductor** -> traducciones y precios; luego **clon-tienda** (necesita la traduccion) y **clon-videos** (necesita la traduccion) en paralelo.
4. **clon-auditor** compara todo contra el manifiesto. Si dice CORREGIR o BLOQUEAR: el orquestador manda la lista EN EL MISMO TURNO al trabajador (clon-tienda / clon-traductor / clon-videos) y re-audita, en lazo hasta APROBAR (regla 67). Cambiar de enfoque si falla igual (regla 54).
5. **Meta (el orquestador directo; meta-armador solo si son 6+ anuncios)**: copia la estructura de anuncios del ORIGINAL (mismo numero de conjuntos y anuncios), copys traducidos, los videos del clon, en PAUSA, via payload-meta.py (cuenta de cuenta-del-dia.py: TESTEOS GLOBAL; S/O = ESCALA GLOBAL S/O). Presupuesto 15 USD. Barrido de cierre (regla 65).
6. **meta-auditor** (APROBAR fresco) y `py -3 ~/herramientas/chequeo-lanzamiento.py <clon>` en verde.
7. Activar (orden implicita de "clona"); meta-auditor verifica justo despues.
8. Cierre: diario, registro-pruebas-meta-ads (regla 19), **aprendiz** (APRENDIZAJE), `sintesis-cerebro.py`, abrir la carpeta de videos.

## Trampas medidas (clon NL 2026-11-19: 21 errores de herramienta, 3 vueltas de auditor)
- **Manifiesto con inventario de IMAGENES CON TEXTO** (url, que dice, idioma): el clon NL salio con portada, of2x1solo, ULTIMODIAENOFERTA, imgur y Diseno_20 sin traducir porque nadie las listo. Toda imagen con texto se rehace (aunque en el original este en otro idioma). Un solo agente extractor, no 3 por partes.
- **Imagenes:** `CRITERIO_OK=1` desde el primer comando de APIMart (el hook frena 4 veces si no). Comparar con `miniatura.py --par <original> <copia>` (1 lectura de ~50 KB en vez de 2 de 100-470 KB); cada imagen se mira UNA vez.
- **Impultienda, tienda clasica con HTML propio:** `desactivar_producto` y `alternar_seccion` NO sirven (dan error): lo que sobra se saca editando el HTML con `guardar_html` (reemplazos + token). `listar_productos` siempre con `store_id`. Tests A/B de postcompra: `listar_tests_ab` antes de tocar ofertas B.
- **Meta:** `ads_get_ad_entities` no acepta `parent_ids` (usar `filtering`). Antes de `ads_creative_delete`, `ads_get_creative_ads` (vacio = huerfano).
- **Chrome de trabajo por CDP dio timeout 5 veces:** para ver landing/checkout usar conector + `firecrawl_scrape` con location; Chrome solo si no hay otra via.
- **Auditor una vez, completo:** pasarle la lista de fallas del manifiesto entera; corregir todo junto y re-auditar una sola vez.

## Trampas medidas (clon IN 2026-11-20: 3 agentes Meta muertos por contexto, 4 vueltas de clon-auditor, UPI 1 h)
- **Cobro primero y completo, ANTES de todo (paso 1):** tras `duplicar_tienda` la tienda queda SIN Stripe conectado. Conectar la pasarela del original, y si el pais tiene medio local de Stripe (UPI, iDEAL, BLIK, etc.): (1) `activar_markets` + `configurar_mercado` con la moneda local (UPI exige INR), (2) `metodos_locales_stripe` (con `activar`), (3) mirar el checkout con `firecrawl_scrape` proxy **basic** + location del pais + mobile + screenshot + waitFor 12000 y leer la miniatura. Proxy enhanced cae en EE.UU. Nunca decir "no se puede" sin este paso.
- **Meta del clon lo hace el orquestador directo** (4 anuncios = ~8 llamadas): meta-armador carga 16 KB de instrucciones y murio 2 veces por contexto. Copiar del original: titulo, descripcion y copy con el molde del hook (titulo "🎁 -75% OFF · <nombre>", descripcion "⭐⭐⭐⭐⭐ 5/5 - ...", texto >=700 car.) ya en el payload; start_time manana 00:00 hora de la cuenta. Recien despues, meta-auditor.
- **El manifiesto trae la URL de cada imagen** (productos, bonos, postcompra): clon-traductor no tiene conector de Impultienda y se perdio una vuelta buscandolas.
- **Barrido de restos en UNA pasada antes del primer clon-auditor:** grep del idioma de origen en HTML de landing, checkout, productos y postcompra; pie de pagina, etiquetas de % y textos de portadas (ej. "5 IN 1" se pide literal en el prompt). Reemplazos puntuales verificados con leer_html (conteo del texto viejo = 0, sin duplicar el "© 2026").
- **Parametros que fallan:** `metodos_locales_stripe` exige `activar`; `ads_get_ad_entities` usa `ad_account_id`.

## Trampas medidas (clon RO 2026-11-20: 158 llamadas, 20 agentes, 9 errores; meta-armador lanzado 5 veces)
- **Meta en clones lo hace Claude DIRECTO, no meta-armador** (se quedo sin contexto 3 veces). Receta: leer el creativo vivo del original (`ads_get_creatives` con `creative_ids`, NO `ad_ids`), copiar el JSON y cambiar SOLO video_id, textos traducidos, link y pixel; sacar `instagram_user_id` (el hook lo frena). Llamadas chicas: 1 campana, 1 conjunto, N anuncios.
- **Titulo, descripcion y copy = los del original traducidos.** El hook ya exime a los clones del molde "🎁 -75%" (lee `origen:` del estado.md). PROHIBIDO meter REGLA-OK para pasar un hook: lo bloquea el clasificador.
- **Libros:** el principal lo traduce Franco (no lanzar agente traductor de ebook); bonos/bumps/upsells recien cuando vende. Entregable: `cargar_entregable` pide `tipo` ebook|producto + `item_id` + `modo` (no "links"): leer el esquema antes.
- **Videos:** el manifiesto lista TODO texto quemado en video y portada (idioma incluido); clon-videos rehace portada y textos quemados en la PRIMERA vuelta (RO salio con portada PT y texto italiano en RO-2: 2 vueltas extra). Hojas borrosas que pasan rapido: no importan.
- **Lecturas Meta:** borradores con `object_state: draft` + `object_ids`; vivos con `filtering` por `campaign.id`.
- **Antes de activar:** sellar meta con `sellos.py sellar <clon> meta APROBAR --ext <ids>`; recien ahi chequeo-lanzamiento da verde (la ficha-maestra no se exige al clon).
- **PowerShell:** `~` no se expande en `py -3 ~/...`; usar `~\herramientas\...` o Bash.
- **cobro-por-mercado** en agente aparte se frena pidiendo Stripe: darle de entrada la via (conector `metodos_locales_stripe`, Chrome de turnos) para no reanudarlo.

## Trampas medidas (clon HU 2026-11-21: 11 agentes, ~2,1M tokens de agentes, 1 vuelta extra de clon-auditor, chat principal 178k)
- **Imagenes con texto: EDITAR la original, NUNCA regenerar.** Borrar solo el texto (inpaint) y escribir el idioma nuevo con PIL siguiendo la perspectiva. APIMart cambio pose/encuadre en 3 de 14 y costo una vuelta de auditor. Igual en video: parchear el titulo cuadro a cuadro (gen_videos_hu.py / ed07.py de _staging/oferta-sabiduria-oculta-hu/ como molde).
- **Libro del mercado: pedirselo a Franco en el PRIMER mensaje** (paso 0) y no activar sin el: sin libro el comprador recibe otro idioma. Entrega = carpeta Drive publica via rclone + cargar_entregable.
- **Lo que el original ya trae NO se le pregunta a Franco** (copy con PayPal/Amazon Pay, testimonios, contador): queda literal y va como aviso de 1 linea, nunca como pregunta que frena.
- **Texto del boton CTA en el idioma destino:** clon-traductor usa el nombre REAL de Meta del CTA del original (SEE_DETAILS = "Ver detalles", no "Mas informacion"), no una traduccion libre.
- **clon-tienda fue el agente mas caro (547k tokens, 251 llamadas):** darle las imagenes YA editadas por el traductor/un script, no que las rehaga; y firecrawl no esta en sus herramientas: la vista del pais la hace clon-auditor, no clon-tienda.
- **cobro-por-mercado sin conector Stripe:** si el pais no tiene medio local en la doc de Stripe -> Impul Pay, decision en 1 llamada; no lanzar agente aparte (118k tokens para eso).
- **Meta armado + cierre en UN agente** cuando el libro ya esta: arma, meta-auditor, activa, diario y registro. Se lanzaron 3 agentes (armar, auditar, cerrar) que releyeron el mismo contexto.
- **(RETIRADO 2026-11-23, Franco: no se hace) Conversion personalizada por dominio:** no hay herramienta en el conector; (si alguna vez vuelve: por API o Claude in Chrome, nunca el Chrome de trabajo), no queda como pendiente.
- **Tipo de cambio:** consultarlo en vivo (1 busqueda) antes de fijar el precio local; HU uso 330 HUF/USD estimado.
- **Orquestador liviano:** los avisos de cada agente al chat en <=5 lineas; el detalle va a estado.md. El chat principal llego a 178k por relayar informes largos.

## Trampas medidas (clon TR 2026-11-23: 3 rondas de anuncios rechazados por "figura publica o marca", chat 455k)
- **COMPUERTA OCR ANTES DE ACTIVAR:** OCR (rapidocr, local y gratis) de cuadros cada 0,5 s de cada video + imagenes de landing + portadas. Buscar nombres propios (autor real de la tapa: "Harry B. Joseph" en S/O), marcas (PayPal, Apple Pay...), "ahora en <idioma>" y autoridades (cientificos, medicos). Cero coincidencias o no se activa. clon-auditor la exige.
- **El manifiesto marca todo nombre propio como RIESGO-META** (autor, persona famosa, marca); clon-videos y clon-tienda lo difuminan o sacan en la 1ra vuelta (video: parche en el script del clon; imagen: OCR + blur).
- **Ante un rechazo:** leer el motivo exacto en el editor del anuncio (Chrome de turnos; ads_get_errors no lo trae), correr la compuerta OCR + copy + landing como visitante del pais, arreglar TODO junto y subir una sola vez. Nunca una pieza por ronda.
- **Crear anuncios con object_story_spec inline**, no con creative_id: con creative_id la respuesta trae ~25k tokens por anuncio.
- Al entregar campanas a Franco: link directo del Administrador, no solo IDs.
- **Rechazo por figura publica/marca (Franco 2026-11-24, sin preguntar):** OCR + copy + landing juntos (sin marcas de pago ni autoridades), pausar la campana vieja y subir una nueva de cero (15 USD), nunca re-subir en la rechazada.

## Checkout y precios del clon (Franco, 2026-11-24)
- El clon copia precios y productos del original, pero SIEMPRE queda con: pago despues de los bumps ON, fila "Agregar todas" ON, descripcion en cada bump, precios de bumps y post-compra distintos y decrecientes, y el comprador del pais ve su moneda (verificado en mobile). Si el original no cumple, se arregla en el original y en todos sus clones: [[checklist-aov-tiendas-activas]].


## Criterio de terminado
- Todo pais prometido a Franco queda lanzado; obstaculo (pasarela, moneda, Meta, API) se resuelve, nunca se descarta (Franco 2026-12-14) [[2026-11-14-lanzamiento-nunca-a-medias]].
Clon-auditor APROBAR + meta-auditor APROBAR + chequeo-lanzamiento en verde + cuenta de la campana sin sobrantes + oferta activa verificada por artefacto. Recien ahi se le dice a Franco "listo" (regla 41), en palabras simples (regla 66).
- SIN AVISOS VERIFICABLES (Franco, 2026-12-02, clon GB+CA): un clon NO se cierra con "AVISO/SIN VERIFICAR" en algo que se puede verificar. (1) Borradores: contar en el panel "Revisar y publicar" del Administrador con Claude in Chrome (Graph no filtra borradores; SEGURIDAD META, nunca el Chrome de trabajo) y descartar los propios/obsoletos; los de otra oferta en curso se listan. (2) Libros IA extra: bajar cada PDF y medir idioma con pypdf; el que no este en el idioma del mercado se regenera y se repone su portada. (3) Relleno de crear_tienda (bonos/upsells IA): borrarlo y verificar con listar_productos (panel 0/5 no alcanza).
- CLARITY (Franco, 2026-11-26, OBLIGATORIO, TODA tienda): `duplicar_tienda` copia el clarityId del original y mezcla datos. Proyecto propio con `py -3 ~/herramientas/clarity/alta_clarity.py "<nombre>" <store_id> <sub>` (Chrome de trabajo, regla 69), luego `impultienda_configurar_tracking clarity_id=<ID>` y verificar el ID en el HTML de la landing. Sin eso la tienda no se da por lista. [[procedimiento-clarity-por-tienda-y-mejora-diaria]]
- UTMIFLOW (Franco, 2026-11-24, OBLIGATORIO, TODA tienda): conectar UTMIFLOW y cargar la comision 5,2% con `node ~/herramientas/chrome-trabajo/utmiflow-conectar.js <subdominio>` (token en la variable de entorno UTMIFLOW_TOKEN, nunca en markdown; Chrome de trabajo, regla 69) y verificar con impultienda_campanas_utm: meta_ads.disponible=true, cuenta de su campana (TESTEOS GLOBAL / ESCALA Winners / ESCALA GLOBAL S/O). Sin eso la tienda no se da por lista. [[procedimiento-conectar-utmiflow-tienda-impultienda]]

## No hacer
- No corregir ni "mejorar" el original ni el clon por gusto: cualquier mejora va como advertencia de una linea al lado, no aplicada (regla 10).
- No tocar la tienda ni los anuncios del original.
- No inventar ganchos, testimonios ni bloques nuevos.
- Una mejora que el original no tenga (ej. falta de testimonios o de bumps) no se agrega al clon.

## Trampa medida (clon GR 2026-11-23)
- **ORDEN FIJO (Franco 2026-11-23): PRIMERO generar todos los libros con la IA de Impultienda, DESPUES poner UNA sola vez las portadas originales traducidas** (identicas, solo texto). Nunca portada antes de generar (generar_ebook la pisa y se paga dos veces). Comparar VIVA vs original con miniatura.py --par. [[2026-11-14-generar-ebook-pisa-portada-del-producto]]

## Ingenieria inversa clon GR 2026-11-22/23 (~2,4M tokens de agentes, 11 llamadas a agentes, 2 vueltas de auditor, chat 187k)
Gasto: tienda 720k (2 vueltas), libros+activar 430k, traductor 273k, Meta 259k, auditor 320k, portadas 163k, extractor 127k, videos 90k.
Errores: 3 imagenes con otra tipografia (05/08/09); generar_ebook piso 8 portadas; 2x1 III-IV con link heredado del original (la IA no genera con link puesto); funnel no renombrable por conector; agente dio portadas por buenas sin comparar.
Mejoras (aplicar desde el proximo clon):
1. **Plantilla de textos por imagen**: la 2da vez que se clona el mismo original, NO re-editar a ojo: guardar en `_staging/<origen>-plantillas/` por imagen la base sin texto + cajas (x,y,fuente,tamano,color,trazo). El clon nuevo solo cambia strings -> 1 script, 0 vueltas de auditor.
2. **Fuente del original identificada y guardada** junto a la plantilla (05/08/09 fallaron por fuente distinta).
3. **Libro del mercado pedido en el PRIMER mensaje** y ORDEN: duplicar tienda -> quitar en el panel los entregables heredados (2x1 etc.) -> editar_producto con nombre y descripcion TRADUCIDOS en todos (generar_ebook los copia; verificar con listar_productos) [[2026-11-24-clon-traducir-titulos-antes-de-generar-ebook]] -> generar_ebook de todos -> portadas una sola vez -> auditar. Nada de portadas antes.
4. **3 agentes en vez de 8+**: (a) extractor = diff contra el manifiesto del clon anterior (no releer todo); (b) "clon-armado" = traduccion + tienda + libros + portadas + videos en una carpeta; (c) Meta: armar + meta-auditor + activar + diario/registro. clon-auditor UNA vez al final con lista de fallas completa.
5. **Orquestador**: chat nuevo por clon (este llego a 187k por contexto fijo + relays). Avisos de agentes <=5 lineas.
6. **Precios EUR de postcompra**: el conector muestra USD; verificarlos con firecrawl location en el checkout, no dejar SIN VERIFICAR.


## A/B post-compra en clones de Sabiduria Oculta (Franco 2026-11-23, D49)
Al cerrar un clon de S/O: crear A/B en cada post-compra: A = copia literal del original CON HTML y juego (Franco 2026-12-05: A y B siempre con juego; si el original no lo tiene, se le pone); B = precio mas alto (escalera D43 vigente (47/37/27/17 USD base; D52), precio final = el que paga, tachado coherente con el %) + HTML con juego interactivo (regla 71). Ver 02-notas/decisiones-aov-franco-2026-11-23.md.

## Ingenieria inversa clon DE 2026-11-23/24 (7 agentes, 2 vueltas de clon-auditor, chat 233k, 2 criterios sin cerrar)
Que fallo contra el objetivo: se activo con (a) libro principal sin cargar y (b) medios de pago sin ver como visitante aleman (firecrawl DE: solo tarjetas; movil: recuadro en blanco). Se tardo en lo secundario (13 libros IA, cola de ~5 h, script de portadas con sondeo) y lo central quedo abierto.
1. **Objetivo primero, en este orden:** libro principal + cobro visto como visitante del pais ANTES de tocar bumps, libros extra o A/B. Si falta uno de los dos, se dice en el PRIMER mensaje y se pide ahi (libro a Franco), no al final.
2. **Cobro: verificar el recuadro de Stripe, no la pagina.** firecrawl no pinta el iframe de Stripe y el Chrome de trabajo (IP Argentina) ve USD y espanol: ninguno prueba Klarna. Via que si sirve: `metodos_locales_stripe` + `ver_markets` (DE = EUR) y una prueba con proxy basic + location DE + mobile + waitFor 15000 + accion de scroll al bloque de pago; si sigue en blanco, decir "Klarna sin ver" en 1 linea y no repetir otra via (gasto 4 intentos).
3. **ojos.py y manos.py usan el Chrome de trabajo 9333 (regla 69):** si alguna vez dicen 9222, correr `py -3 ~/herramientas/reponer-blindaje.py` (lo repone; Franco 2026-12-12).
4. **Libros IA de bumps/upsells:** lanzar generar_ebook de los 13 en la PRIMERA hora del clon (la cola tarda horas) y seguir con todo lo demas en paralelo; las portadas se suben despues con un solo script, sin sondeos largos en el chat.
5. **start_time del conjunto:** fijarlo al momento real de activar (se vencio y hubo que moverlo).
6. **clon-auditor vuelta 1 cayo por:** prueba de idioma de los PDF (pypdf), restos del idioma de origen ocultos y un typo. Correr esas 3 comprobaciones ANTES del auditor (script), asi pasa en 1 vuelta.
7. **Copy con PayPal** heredado y en DE no hay PayPal: aviso de 1 linea a Franco en la entrega (riesgo de reclamo).

## Trampas medidas (clon CZ 2026-11-23/24: 22 corridas claude -p, 3+3 vueltas de auditor, chat ~270k) [[ingenieria-inversa-clon-sabiduria-oculta-cz-2026-11-24]]
- **[OBSOLETO 2026-12-02: hoy los agentes traen Impultienda y Meta, medido en sesion de fondo] Subagentes NO tienen conectores de Impultienda/Meta** (crearon 0 anuncios, auditor dejo SIN VERIFICAR). Todo lo que lee o escribe en esas plataformas va por `claude -p "<tarea>" --allowedTools "mcp__claude_ai_Impultienda,mcp__claude_ai_Facebook_Ads,ToolSearch" < /dev/null > <RUTA ABSOLUTA> 2>&1`, con respuesta pedida en <=5 lineas. Auditores incluidos, desde la vuelta 1.
- **Meta en UNA corrida con checklist dentro**: nombre "PS - ads N ...", start_time manana 00:00 (despues no se edita, error 1487057), solo inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), Franco 2026-12-05), miniatura = cuadro a 0,1 s en alta (no la de 160 px), sin catalogo, UTM; autochequeo leyendo antes de meta-auditor.
- **Auditor: si el ORIGINAL tiene lo mismo (ej. texto legal de Whop en su idioma) = AVISO, nunca falla.**
- **Libro principal**: pedirlo en el primer mensaje. Carga: rclone copy a carpeta Drive + `rclone link` + firecrawl sin sesion + `cargar_entregable` **tipo ebook** (el principal es ebook_ia).
- **Meta objetivo**: <=8 corridas, 1 vuelta por auditor, chat <150k.

## Trampas medidas (clon PH 2026-11-24: 25+ turnos de /goal, chat 240k) [[ingenieria-inversa-clon-sabiduria-oculta-ph-2026-11-24]]
- **Precio de la landing con tokens {{price}}/{{original_price}}**, nunca numero fijo (India y PH mostraban $5.99 y cobraban 12.99). grep "\$[0-9]" en el HTML = 0.
- **Mobile (regla 74):** captura firecrawl mobile:true antes de "listo"; sin nowrap/<br> fijos en la promesa.
- **duplicar_tienda no copia tests A/B:** crearlos UNA vez tras duplicar; las B viejas no se tocan.
- **Precio: lo decide Claude.** Nunca preguntarle 1/2 a Franco.
- **Cierre en UNA pasada** (no de a una prueba): auditores en paralelo + listar_tests_ab + leer_html_postcompra desde 0 + md5 de ver_recursos + portadas por panel /personalizacion/ebooks + estado_pasarela + daily_budget.
- **PHP/moneda local como visitante:** firecrawl sale por EE.UU. en PH; no reintentar, se confirma con la 1ra venta.

## Trampas medidas (clon FR 2026-11-24: duplicar sin espacio, 4 vueltas de clon-auditor, 3 de meta-auditor) [[ingenieria-inversa-clon-sabiduria-oculta-fr-2026-11-24]]
- **duplicar_tienda "sin almacenamiento"** (la copia mide los PDF de TODA la cuenta): no frenar; crear_tienda + armar igual al original. Esperar este error hasta el plan Unlimited (2026-12-14).
- **Precios: del ORIGINAL VIVO, nunca de la tabla de otro clon:** copiar que items tienen precio fijo en su mercado (Italia: solo bumps) y dejar el resto convertir; grep de precios escritos en descripciones/HTML (ej. "9,90 €" heredado) = 0.
- **Sello para chequeo-lanzamiento:** lo escribe el hook al terminar un subagente auditor. Via medida que sella: `claude -p` cuyo prompt lanza Agent clon-auditor y meta-auditor (la sesion trae los conectores). Un `claude -p` "actua como auditor" no sella.
- **Activar y releer en el mismo paso:** tras publicar, correr `py -3 ~/herramientas/payload-meta.py vivo --campana <id>` en VERDE (lee Meta en vivo; la frase META-VERIF ya no cuenta como prueba, 2026-12-02).
- **meta-auditor barre solo los ids de esta creacion** (estado.md); borradores de otro chat = AVISO.

## Trampas medidas (clon JP 2026-11-24: 71 min de orden a ACTIVO, 11 claude -p, 1 vuelta de auditor) [[ingenieria-inversa-clon-sabiduria-oculta-jp-2026-11-24]]
- **Molde de orquestador:** `_staging/oferta-sabiduria-oculta-jp/worker-clon.txt` (9 pasos) lanzado con `claude -p ... --allowedTools "mcp__claude_ai_Impultienda,mcp__claude_ai_Facebook_Ads,mcp__firecrawl,ToolSearch,Bash,Read,Write,Edit,Glob,Grep,Agent"`; el chat principal solo lanza y lee el final.
- **Libro del mercado sin Franco:** `py -3 ~/herramientas/traducir-gemini.py <en> <salida> <idioma>` en el minuto 1, en paralelo (Gemini; Claude ultimo recurso). CJK: montar con `_staging/oferta-sabiduria-oculta-jp/ebook/montar_ja.py`.
- **duplicar_tienda "0 MB libres" con uso bajo:** soporte humano por WhatsApp, no borrar ni archivar.
- **Idiomas sin espacios (JA/ZH):** `<wbr>` en limites de frase de titulos; traducir textos superpuestos frase entera.
- **Mejoras IA de Meta al publicar dejan creativos huerfanos:** borrarlos en el mismo paso.
- **Todo prompt de trabajador dice su artefacto final y "no termines sin verificarlo"** (el de libros termino sin PDF).

## Cierre de Meta: copy completo y vigia (Franco, 2026-11-24, regla dura)
Copy literal con todos los emojis; 0 borradores y anuncios vivos = original; 
LANZAR EL VIGIA (ultimo paso de 'lanza X', 'clona X' y 'modela X', sin que Franco lo pida): al dejar la campana publicada y verificada, el orquestador lanza el agente `meta-vigia` EN SEGUNDO PLANO (Agent run_in_background, tambien dentro del trabajador hibrido) con id de campana, oferta, N de anuncios y copy origen; el vigia espera 15 min, mira y repite cada 15 min hasta todos activos/programados; rechazo = analiza y rehace solo: max 1 apelacion, despues REEMPLAZAR; un rechazado se borra SOLO despues de creado su reemplazo y la campana nunca queda con menos anuncios que la ficha (o la vieja contando rechazados; renovaciones 5) (Franco 2026-12-11, regla dura, [[feedback-rechazado-se-reemplaza-no-se-borra]]). No es una tarea programada por hora. Sin pedirle a Franco que espere. [[2026-11-24-tras-lanzar-agente-vigila-aprobacion-cada-15-min]]

## Trampas medidas (clon TW+HK 2026-11-24/25: activa en el dia, libro fue lo ultimo, chat 216k) [[ingenieria-inversa-clon-sabiduria-oculta-tw-2026-11-25]]
- **PASO 0 PRE-VUELO (antes del extractor):** (1) Meta llega al pais (China continental no: proponer TW+HK); (2) `impultienda_ver_plan`: espacio libre >= PDFs a duplicar (cuenta TODAS las tiendas); (3) libro principal: si Franco pide traducirlo gratis, arranca EN EL MINUTO 1 en segundo plano con `~/herramientas/traducir-gemini.py --modelo gemini-flash-lite-latest` (empaqueta paginas, rota claves); flash comunes = 429; (4) idioma sin espacios (zh/ja/th): molde `~/herramientas/libro-cjk` (insert_htmlbox + subset_fonts).
- **Nunca escribir un script nuevo sin grep en ~/herramientas** (TW escribio un traductor pagina por pagina: horas y cupo perdidos).
- **Lo que funciono, repetir:** 2 corridas claude -p (tienda+libros IA+portadas / Meta) + meta-vigia; imagenes editadas con PIL; landing con tokens.

## Trampas medidas (clon FI 2026-11-25: ~100 min, 13 claude -p, 0 rechazos Meta) [[ingenieria-inversa-clon-sabiduria-oculta-fi-2026-11-25]]
- **Worker jefe no cierra antes de su artefacto:** su prompt dice "no termines tu turno hasta escribir AUDITORES-<PAIS> y META-<PAIS>: ACTIVA en estado.md; nunca digas 'sigo despues'". Auditores (clon + meta) DENTRO del worker.
- **[OBSOLETO 2026-12-02: usar vigilar-trabajador.py]** **Chat principal:** espera con `until grep -q "<marca>" estado.md` (pgrep no existe en Git Bash) y avisa a Franco en 1 linea que los trabajadores son procesos aparte, no visibles en el panel.
- **Libros:** 1 llamada de prueba a Gemini; si 429, traducir con Claude (agentes por lotes) desde el minuto 1, no esperar.
- **Barrido previo al auditor:** grep `{{` en la landing publica (page.title literal).
- **8 B post-compra sueltas tras duplicar (sin borrado por panel ni conector):** AVISO, no CORREGIR; ya reportado a Impultienda 2026-11-25. No gastar Chrome en eso.
- **chequeo-lanzamiento en rojo en clones** (pide sellos de oferta nueva): el criterio es clon-auditor + meta-auditor APROBAR.

## Trampas medidas (clon DK 2026-11-25: 2 h 42, 19 claude -p, libro fue el cuello) [[ingenieria-inversa-clon-sabiduria-oculta-dk-2026-11-25]]
- **Varios clones a la vez = claves de Gemini repartidas** (o traducciones en fila): DK, FI, NO y SE juntas dieron ~8.000 errores 429 y el libro tardo 2,5 h.
- **No publicar Meta sin `LIBRO-PRINCIPAL-<PAIS>: OK` en estado.md** (grep antes de publicar). DK se publico antes del libro.
- **Trabajador de libros termina con el libro CARGADO** (rclone Drive publica + cargar_entregable tipo ebook modo link), no solo con el PDF.
- **Payload Meta con solo inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), Franco 2026-12-05) desde la creacion** (si no, meta-auditor CORREGIR y republicar).
- **Copiar los scripts del clon anterior** (subir_portadas con User-Agent, montar libro), nunca reescribirlos.
- **MobilePay/Swish/Vipps: no se pueden** (Stripe EE.UU. y Impul Pay no los dan). Nordicos = Stripe con Klarna. No re-investigar.
- **[OBSOLETO 2026-12-02: usar vigilar-trabajador.py]** **Chat principal:** esperar con un solo `until grep` en segundo plano, no Monitor re-armado cada 30 min.

## Trampas medidas (clon SE 2026-11-25: 86 min orden->ACTIVO, 5 vueltas clon-auditor, Gemini 429) [[ingenieria-inversa-clon-sabiduria-oculta-se-2026-11-25]]
- **Clones en paralelo comparten las 11 claves Gemini:** traducir-gemini.py ya rota modelos; si otro clon traduce, arrancar con --modelo distinto. Nunca lanzar traductores Claude sin mirar si el trabajador del clon ya traduce esos archivos (un dueno por tarea).
- **clon-auditor ya tiene listar_tests_ab:** un CORREGIR por "sin herramienta" no es falla.
- **Veredicto del auditor en veredicto-clon.md** (una ruta con "auditor" en el nombre rompe el sello del hook).
- **Copy: el traductor no saca marcas de pago por su cuenta;** si el pais no las tiene, aviso de 1 linea.
- **Imagenes de anuncios del original VIVO**, nunca de otro clon (SE salio con avatares.webp de FR).
- **Chat orquestador:** procesos solo PID con filtro; nunca volcar CommandLine completos.

- Libros IA de Impultienda: collage por panel, verificar el 1ro antes del lote [[2026-11-26-ebook-impultienda-collage-por-panel-y-verificar-el-primero]]

## Trampas medidas (clon BG 2026-11-28: 3 correcciones de Franco) [[ingenieria-inversa-clon-sabiduria-oculta-bg-2026-11-28]]
- **Prompt del worker = molde con SOLO pais/idioma/moneda/dominio cambiados.** BG salio a 14,90 porque el orquestador metio "D5 este" en el prompt; el original manda (precio incluido).
- **Cierre sin avisos:** diff `ver_postcompra` original vs clon rama por rama; rama trabada ("oferta creada debajo") = borrar en el panel y `conectar_oferta_postcompra`.
- **Checkout del pais:** firecrawl al link con `?country=XX` (+ proxy stealth); sin eso sale EE.UU./USD.
- **Todo AVISO del worker se prueba antes de pasarlo a Franco.**

## Trampas medidas (clon IL 2026-11-27: 1 sola corrida claude -p, APROBAR en 1 vuelta, activa en el dia) [[ingenieria-inversa-clon-sabiduria-oculta-il-2026-11-27]]
- **Molde vigente:** `_staging/oferta-sabiduria-oculta-il/worker-clon.txt` (1 worker hace todo, auditores dentro). Repetir.
- **Cambio de orden de Franco a mitad de camino:** no matar el worker (duplica tienda). Escribir `CAMBIO DE ORDEN ...` en estado.md Y corregir el orquestador en Meta directo mientras esta en borrador. El worker debe hacer `grep "CAMBIO DE ORDEN" estado.md` antes de crear el conjunto, auditar y activar (agregarlo al prompt).
- **Verificar todo sed** con grep del texto nuevo (un `^` fallo en silencio).
- **No leer borradores de Meta enteros desde el chat principal** (~40k tokens por 4 anuncios): usar lo de estado.md y actualizar directo.
- **Primero 1 pais, multipais solo si funciona** (Franco 2026-11-27). Idioma hebreo en Meta = locale 28; RU rechazado en multipais.
- **RTL (hebreo/arabe):** dir="rtl" lang, fuente Noto Sans Hebrew/Heebo, PIL con bidi; Gemini tradujo los libros sin 429.

## VEREDICTO FINAL A FRANCO (Franco, 2026-11-28, regla dura: clona, lanza y modela)
- El trabajador, al terminar TODAS las auditorias, escribe en estado.md UNA linea: `VEREDICTO-FINAL: LANZADA` (solo con 0 avisos resolubles; si no, NO LANZADA) o `VEREDICTO-FINAL: NO LANZADA | <errores en 1 linea c/u y quien corrige>`.
- El chat principal espera esa marca con `vigilar-trabajador.py <carpeta>` en segundo plano (retoma solo si el trabajador se cae) y le dice a Franco, literal: "Listo, oferta lanzada correctamente" + link; o "La oferta NO se lanzo, hay errores a corregir" + lista corta.
- Con errores: sin preguntar, el chat le manda la lista de errores a la MISMA sesion (`lanzar-trabajador.ps1 -Retomar`, con su memoria), que corrige con el agente que corresponde (tienda/videos/Meta), re-audita solo lo tocado y vuelve a escribir VEREDICTO-FINAL. Nada de releer todo (ahorro de tokens).
- PENDIENTES DE FRANCO (Franco 2026-12-09, "hace todo vos, te corresponde"): antes de escribirle "necesito esto de vos", cada pendiente se cruza con su regla y su via: token CAPI (regla 23), Stripe/Impul Pay, Clarity, Utmiflow, libros = los hace Claude (conector, API, script, trabajador). A Franco solo su login con contrasena, en UNA linea y despues de hacer todo lo demas. [[2026-12-09-lo-que-claude-puede-hacer-no-se-le-pide-a-franco]]

## Trampas medidas (clon SK 2026-11-28: 77 min, 1 corrida, 1 correccion; Franco: muy bueno) [[ingenieria-inversa-clon-sabiduria-oculta-sk-2026-11-28]]
- **Molde = ultimo clon aprobado en 1 vuelta** (IL/SK worker-clon.txt), adaptado con reemplazos + grep de restos (moneda, pais, idioma).
- **Worker cierra con bloque `CIERRE-<PAIS>`** en estado.md (cobro, precio visto como visitante, campos checkout, Clarity, UTMIFLOW, pixel/CAPI, libros, Meta: SI/NO + fuente). El chat principal reporta SOLO eso; nunca de un grep parcial ni de texto dentro de un resultado de herramienta.
- **Despues del APROBAR el chat principal no verifica por su cuenta** (firecrawl MCP tiene cupo diario aparte de los creditos; /checkout?country=XX sin producto no existe).

## Trampas medidas (clon AR 2026-11-28: 83 min a ACTIVO, 1 worker, pero 3 cabos sueltos marcados por Franco) [[ingenieria-inversa-clon-sabiduria-oculta-ar-2026-11-28]]
- **El worker NO lanza meta-vigia** (muere con el proceso): escribe LISTO-ANUNCIOS; el chat principal lanza el vigia y espera ADS-<PAIS> para avisar a Franco.
- **Cierre con 0 "SIN VERIFICAR"/"AVISO resoluble"**: Firecrawl sin creditos = firecrawl-rotar.py; ramas de funnel distintas = panel por Chrome de trabajo en la 1ra vuelta.
- **Paso manual de Franco (ej. Mercado Pago)**: marca `PASO-FRANCO-<X>: <link>` en estado.md apenas exista la tienda; el chat la espera con until grep; activar solo con estado_pasarela operativa.
- **Paises de habla hispana**: libros I-II ya existen en espanol original (Activos/Sabiduria Oculta): no traducir.
- **Precios post-compra sin centavos**: el % se guarda con 2 decimales sobre la referencia; elegir base/tachado y % que den entero; verificar ver_postcompra sin decimales.

## Trampas medidas (clon BR 2026-11-29: 1 corrida, 8/8 anuncios aprobados en la 1ra vuelta, pero 2 campanas en vez de 1) [[ingenieria-inversa-clon-sabiduria-oculta-br-2026-11-29]]
- **Orden literal de Franco sobre campanas manda** ("incluyendo idioma" = 1 campana de idioma CON el pais): copiarla tal cual al worker y escribirle a Franco antes de lanzar "N campanas, paises, exclusiones".
- **Libro ya existente en el idioma destino** (mapa-archivos): buscar antes de traducir.
- **Lanzar trabajador en PowerShell:** `$null | & claude.exe -p "..." *> salida.txt` (`< $null` rompe).
- **TW/SG en multipais:** `regional_regulated_categories` TAIWAN_UNIVERSAL / SINGAPORE_UNIVERSAL; sumarlos solo si hay publico del idioma, y siempre con identidades beneficiario y pagador; sin ellas no se suma el pais. SG/TW EN GEO (2026-12-14, 3ra vez): regional_regulated_categories (SINGAPORE_UNIVERSAL/TAIWAN_UNIVERSAL) + regional_regulation_identities con beneficiario y pagador (ids en herramientas/identidades-regionales.json); sin id verificado se saca el pais; meta_ads._pedir y hook-armado-meta.py lo frenan. [[2026-12-14-sg-tw-categoria-regional-exige-identidades]]
- **Clon en chat nuevo** o tras /compact: este arranco en 145k y cerro en >200k.

## Ingenieria inversa clon S/O espanol sin AR 2026-11-29 (4 fallas vistas por Franco, no por auditores)
- **Valores de Meta de la tabla, nunca de memoria:** grupos south_america, central_america, north_america, caribbean, europe; espanol = locales 7+23 (6 = ingles). "latam"/"northamerica" no existen y Meta los borra SIN error. Tabla: [[2026-11-29-meta-segmentacion-idioma-y-grupos-de-paises-verificar-en-vivo]].
- **Releer targeting vivo despues de crear Y despues de cada arreglo** (el 1er arreglo repitio "latam").
- **"Optimizar destino del sitio web" se apaga** al publicar, por API; si la API no lo trae, Claude in Chrome (SEGURIDAD META).
- **Markets:** pais sin mercado paga en USD (Default). Cada pais hispano y AR con su mercado y precio redondo local.
- meta-auditor compuerta 16 compara pedido vs vivo. Detalle: [[ingenieria-inversa-clon-so-espanol-sin-ar-2026-11-29]]

## Trampas medidas (clon HR 2026-11-30: RECORD 49 min a LANZADA, 1 corrida, 1 vuelta, 0 rechazos) [[ingenieria-inversa-clon-sabiduria-oculta-hr-2026-11-30]]
- **Molde vigente:** `_staging/oferta-sabiduria-oculta-hr/worker-clon.txt` (ya trae precio del original vivo, sin vigia en el worker, VEREDICTO-FINAL). Adaptar con sed + grep de restos.
- **Impul Pay elegido = comparar con Stripe por escrito** en cobro-<pais>.md antes de activar (HR quedo solo tarjeta sin comparar).
- **Libros IA: medir idioma de TODOS los PDF extra** (bajar por URL de entrega + pypdf) antes del auditor; el que no este en el idioma del mercado se regenera y se repone su portada (Franco 2026-12-02).
- **Libros principales en un claude -p aparte desde el minuto 1**: el worker jefe llego a 204k.

## Trampas medidas (clon KR 2026-11-30: 68 min a publicada, 1 corrida, Meta 4/4 en 15 min) [[ingenieria-inversa-clon-sabiduria-oculta-kr-2026-11-30]]
- **Moneda con formato local en landing y textos:** simbolo + separador del idioma ("₩253,400"), nunca el codigo ISO ("253.400 KRW"). Ponerlo en el worker; antes del auditor, grep del codigo ISO en la landing publica = 0. Le costo una vuelta al auditor.
- **Molde con sed:** en el mismo comando, grep -c de los restos (pais, idioma, fecha y moneda viejos) = 0 antes de lanzar.
- **Lanzar el worker:** `$null | & claude.exe -p ... *> log` con run_in_background del tool; Start-Process con texto concatenado falla.
- Molde CJK: `_staging/oferta-sabiduria-oculta-kr/worker-clon.txt` (el coreano lleva espacios: sin `<wbr>`).

## Trampas medidas (clon UA 2026-11-30: record ~60 min orden->LANZADA, 1 corrida, 0 rechazos) [[ingenieria-inversa-clon-sabiduria-oculta-ua-2026-11-30]]
- **Molde vigente:** `_staging/oferta-sabiduria-oculta-ua/worker-clon.txt`; molde de scripts por familia de idioma (cirilico = RS/BG, latino con diacriticos = CZ/SK, CJK = JP/TW).
- **Antes de `candado tomar`:** escribir `id: <slug>` en estado.md (si no, CARPETA EQUIVOCADA). Adaptar el molde con 1 script de reemplazos + grep de restos, no sed repetido.
- **Riesgos del pais en el prompt:** Meta permite el pais? la pasarela cobra sus tarjetas? Si no, NO LANZADA con motivo.
- **Antes del VEREDICTO-FINAL:** campos VISIBLES del checkout ?country=XX medidos (los ocultos engañan) y bonos de relleno de duplicar_tienda borrados por panel. Aviso resoluble = se resuelve, no se reporta.

## Trampas medidas (clon ARABE EG+MA+SA 2026-12-02: 1 h 50 a LANZADA, 1 trabajador, 4/4 anuncios en 30 min) [[ingenieria-inversa-clon-sabiduria-oculta-arabe-2026-12-02]]
- **PRE-VUELO: `impultienda_ver_plan` con tiendas usadas/limite.** Si no hay lugar: avisar a Franco en el minuto 1 (el compra; la compra por la sesion la niega el filtro de permisos) y seguir con traduccion/libros/videos/OCR.
- **Prompt armado en otro chat = contrastarlo con esta skill** (traia conversion por dominio, retirada 2026-11-23). Manda la regla vigente.
- **Retomar sesion ociosa:** SendMessage al nombre trab-... con notify_when_idle (lanzar-trabajador -Retomar responde "YA HAY UNA VIVA"). Antes, renombrar el VEREDICTO-FINAL viejo (vigilante ya solo lee lineas que empiezan con la marca).
- **Arabe/RTL multipais:** molde `_staging/oferta-sabiduria-oculta-arabe/` (montar_ar.py, Markets EGP/MAD/SAR fijos, Impul Pay unica; mada no existe en Stripe ni Whop).

## Trampas medidas (clon GB+CA 2026-12-02: RECORD 40 min a LANZADA, 0 destrabes, 1 vuelta) [[ingenieria-inversa-clon-sabiduria-oculta-gb-ca-2026-12-02]]
- **Molde vigente:** `_staging/oferta-sabiduria-oculta-gb-ca/pedido-trabajador.md` (modo hibrido).
- **Si ya hay un clon en el idioma destino, duplicar ESE clon** y traer del pedido solo los precios: cero traduccion de libros/videos.
- **Borradores en la cuenta:** Graph no los lista: contarlos en el panel "Revisar y publicar" con Claude in Chrome (SEGURIDAD META; nunca el Chrome de trabajo), descartar los propios u obsoletos y verificar el conteo; los de otra oferta en curso (DUENO.txt <72 h) se listan sin tocar (Franco 2026-12-02).


## Cierre obligatorio: ninguna campana en PAUSA sin dueno (Franco 2026-12-09)
Caso: Tablas Japon/Eslovaquia 08/12 quedaron en pausa (Chrome sin login de Impultienda), el chat cerro sin avisar y nadie las prendio. Si este trabajo termina con una campana armada sin prender:
a) Resolver el bloqueo por OTRA via antes de rendirse (reglas 48/75): conector MCP de Impultienda en vez de Chrome, Graph API con META_TOKEN en vez del conector, otro script/herramienta.
b) Si no se puede: anotarla en HOT.md (campana, cuenta, motivo, paso siguiente) y dejarlo en el resumen diario de Telegram (`py -3 ~/herramientas/telegram.py` encola; Franco 2026-12-10: solo URGENTE sale ya, mensaje simple: que campana, por que quedo en pausa, que hace Claude despues).
c) Nunca dar el trabajo por terminado con una campana en pausa sin dueno: el reporte final lista cada campana con estado ACTIVA / PROGRAMADA / EN PAUSA + motivo + donde quedo anotada.

- ANGULOS QUE VENDIERON + LIBRO SIN DESENFOQUE (Franco 2026-12-11): mirar que angulos/videos vendieron y cuales no en todos los mercados y cuentas; mas de los ganadores, cero de los perdedores. Libro y paginas nitidos en el video (aunque otro idioma); unico desenfoque = autor de la tapa final. [[regla-renovacion-creativos-ofertas-escaladas]]

- RECHAZADO NUNCA SE BORRA SIN REEMPLAZO (Franco 2026-12-11, regla dura): 1 apelacion (de dia, Claude in Chrome) y si vuelve a rechazar, REEMPLAZO nuevo (otro video del mismo angulo e idioma, o el de otro mercado de la misma oferta con voz/subtitulos del idioma); el rechazado se borra SOLO con el reemplazo ya creado. Al copiar/clonar/renovar se copian TODOS los anuncios de la ficha (los rechazados se reemplazan, no se omiten). Nunca una campana con menos anuncios de los que debe (ficha; vieja contando rechazados; renovaciones 5). El reemplazo NUNCA reusa el video/creativo rechazado (ni en otro mercado): cambia el contenido que Meta objeto (politica de dinero/salud: promesa, cifras, palabras) o usa otro creativo ya aprobado; se hace el mismo dia, no 'apelar manana'. Resuelto = reemplazo aprobado en vivo verificado; antes, 'en revision'. [[2026-12-11-rechazado-se-reemplaza-no-se-borra]] [[feedback-rechazado-se-reemplaza-no-se-borra]]
- RECHAZADO APAGADO NO SE TOCA (Franco 2026-12-14): solo se apela o reemplaza un rechazado PRENDIDO (anuncio, conjunto y campana ACTIVE); un rechazado apagado no se apela ni se reemplaza. Fuente: [[ficha-regla-anuncios-meta]]

- AGREGAR TODAS Y MONEDA UNICA (Franco, 2026-12-12): toda tienda de Impultienda (existentes y toda nueva, clon o modelada) lleva la fila 'Agregar todas' de order bumps PRENDIDA (si el conector no la trae: panel con manos.py en el Chrome de trabajo, regla 46). Congruencia total de moneda: principal, 5 bumps, upsells y downsells con precio FIJO en la moneda local de cada mercado (impultienda_precio_por_pais), para que el cliente pague todo en una sola moneda y nunca le cambie en la postcompra; se verifica con checkout real con IP del pais y captura mobile 360-414 px sin nada cortado antes de dar la tienda por lista. [[ficha-regla-postcompra]]

- PIXEL SIN ACCESO EN LA CUENTA (Franco 2026-12-14): antes de crear anuncios en cualquier cuenta, si Meta devuelve error 1815045 (cuenta sin acceso al pixel) se corre `py -3 ~/herramientas/compartir-pixel.py <pixel> <cuenta>` y se reintenta una vez (meta_ads.py lo hace solo); nunca se le pide a Franco compartir el pixel. [[ficha-regla-anuncios-meta]]
