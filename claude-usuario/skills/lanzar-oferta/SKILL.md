---
name: lanzar-oferta
description: Lanza UNA oferta de punta a punta usando todo el cerebro (oferta, precio, landing, anuncios, cobro, revision y verificacion), con un orquestador y subagentes por etapa. Usar cuando Franco diga "lanza X", "lanzá X", "/lanzar-oferta X" o pase una oferta nueva con su presupuesto por campana. Franco solo da la oferta y el presupuesto; el resto lo lee del cerebro y lo ejecuta Claude. Jamas lanza sin esa orden explicita.
---

> Antes de producir, nombra las herramientas y tecnicas que usaria el mejor profesional de este rubro para esta pieza y usalas; no actues un personaje.
> Copy: 1) escribi la version base; 2) magnifica el argumento central x10; 3) escribi el contraargumento mas fuerte del cliente y respondelo en el texto; 4) segui el proceso de un copywriter profesional (investigacion de voz del cliente -> gancho -> prueba -> oferta), nunca 'mejoralo' a secas. Nombre y promesa de Franco siguen literales.
> REVISION ADVERSARIA + JUEZ (Franco 2026-12-11), antes de activar la campana (gastar plata): lanzar 3 agentes en paralelo (model sonnet, effort high), cada uno intentando demostrar que la pieza (promesa + landing + anuncios) esta mal: uno por oferta/promesa, uno por landing/checkout, uno por anuncios/compliance. Un agente juez decide que criticas son validas; las validas vuelven al constructor y el trabajador decide si las aplica. No reemplaza a los auditores existentes ni frena a Franco.


> VIGIA 15 MIN (Franco 2026-12-10, regla dura): todo trabajo que sube o cambia anuncios termina lanzando el agente `meta-vigia` en segundo plano: revisa cada 15 min hasta APROBADO/ACTIVE/programado; rechazado = 1 sola apelacion por anuncio, si vuelve a rechazar se cambia lo que dispara la politica hasta que pase. Red de seguridad: tarea Cerebro-Vigia-Rechazos (vigia-rechazos.py, cada 15 min, sin IA).

- M1 (Franco 2026-11-27, regla dura): si el pedido trae la palabra "M1" (cualquier mayuscula), leer SOLO [[regla-m1-libros-de-ventas]] (2 KB). Las 4 notas de libros (~54 KB) las lee UNA vez oferta-investigador y las destila en la seccion "## Base M1" de la ficha; el orquestador, los constructores, los auditores y el prompt de un trabajador NO las leen ni las nombran (2026-11-29: inflaban el contexto del orquestador, que se compactaba y perdia su carpeta). Todos siguen "Base M1"; registrar la oferta como grupo M1. Sin "M1": ignorar los libros y marcar grupo NORMAL.
- 3 BONOS EXACTOS (Franco, 2026-12-10, regla dura; metodo Luca D30+ manda sobre D8 "2 a 4"): toda oferta NUEVA o MODELADA lleva EXACTAMENTE 3 bonos gratis (ni 1, ni 2, ni 4, ni 5), cada uno con portada de libro, valor tachado + GRATIS, y 1 <img> por bono en el bloque 8. Modelar no copia la cantidad del competidor. Bono que sobra de duplicar_tienda se convierte en uno de los 3, nunca se borra dejando 2. Menos o mas de 3 = ROJO/BLOQUEAR (chequeo-lanzamiento.py compuertas). Clones: copian el original.

- ESTILO COMPETENCIA (Franco 2026-11-27, manda sobre lo viejo de este archivo en ofertas nuevas/modeladas): leer y cumplir la tabla de [[regla-estilo-competencia-videos-ebooks-que-cambia-y-que-no]]. Tanda de 3 = 1 CLASICO (molde Fegato IT que vendio) + 2 NUEVOS (F1-F4, libro >=70 %, TikTok solo gancho + 1-2 tomas, dato por pagina, CTA de curiosidad). Ebook PRINCIPAL en infografia realista; bonos/upsells collage de Impultienda; en anuncios solo la PORTADA de los bonos y los UPSELLS NUNCA; portada del libro desde el segundo 0 tambien en los 2 nuevos aunque el gancho sea TikTok (D31). Precios, cantidades y landing no cambian.

- CANDADO DE OFERTA (Franco 2026-11-29, regla dura; caso: el trabajador del bebe se compacto y armo la Biblia de otro chat): (1) al arrancar, `py -3 ~/herramientas/candado-oferta.py tomar _staging/oferta-<slug> --chat <ID> --link "<link de Franco>" --id <slug de la oferta o page id del competidor>`; OCUPADA o CARPETA EQUIVOCADA (la carpeta no menciona el id en modelo/brief/estado) = no trabajar ahi, avisar a Franco en 1 linea. (2) El prompt del trabajador lleva la carpeta FIJA y el link; PROHIBIDO leer o escribir otra carpeta oferta-* ni elegir carpeta por "la mas reciente". (3) Tras compactar o retomar: `verificar` antes de escribir; NO ES TUYA = volver a la carpeta del link de tu pedido original. (4) La carpeta se FIJA AL ARRANCAR (antes del nombre de la oferta: oferta-<pais>-<id del link o fecha-hora>) y NO se renombra ni se crea otra despues; prohibido en el prompt del trabajador 'crea/renombra _staging/oferta-<slug>'. (5) Tras compactar o si muere un trabajador: `candado-oferta.py mia` da TU carpeta; jamas deducirla por fecha, por ruta.txt de otro o por 'la que ya existe'. (6) Al crear la tienda: `candado-oferta.py tienda <carpeta> <store_id>` (el hook frena a otros chats en esa tienda). (7) Antes de retomar una oferta cortada: ListAgents; si otro chat la esta armando, no tocar. (8) Al lanzar: `candado-oferta.py liberar <carpeta>`. BLOQUEO AUTOMATICO v3 (hook-candado-oferta.py): carpeta o tienda de otro chat (DUENO.txt vivo <72 h) = escritura, lectura por Bash/Read y escritura en su tienda de Impultienda negadas. `tomar` sin --chat usa el id del chat; el trabajador se lanza con lanzar-trabajador.ps1 (ver MODO HIBRIDO), que lo anota como ayudante del candado; ya no se usa $env:CEREBRO_DUENO.
- MODO GERENTE (Franco 2026-12-09, se SUMA al modo hibrido): si este chat es el GERENTE (skill gerente), el trabajador se lanza con `py -3 ~/herramientas/gerente/gerente.py lanzar <carpeta> <carpeta>/pedido-trabajador.md` y NO se corre vigilar-trabajador.py: lo cuida la tarea Cerebro-Gerente-Vigilante y se ve en la torre. Chat suelto: sigue igual que abajo. El trabajador no toca CLAUDE.md, MEMORY, 04-lecciones, MOCs, HOT ni git (propone en _staging/aprendiz-propuestas) y avisa con `py -3 ~/herramientas/gerente/aviso.py`. [[procedimiento-modo-gerente-y-torre]]
- MODO HIBRIDO (Franco 2026-12-02, reemplaza toda receta vieja de `claude -p`): la oferta la arma UNA sesion de fondo por oferta, lanzada SOLO con `powershell -NoProfile -File ~\herramientas\lanzar-trabajador.ps1 -Carpeta <carpeta del candado> -Pedido <carpeta>\pedido-trabajador.md` (claude --bg: sesion completa, visible con `claude agents`, Franco la mira con `claude attach <id>`, se retoma con su memoria). El script la anota como AYUDANTE del candado (ella y sus agentes escriben sin chocar). Adentro: agentes en paralelo y en segundo plano permitidos, meta-vigia incluido (la sesion no muere al responder). Inmediatamente despues el chat duenio corre en segundo plano CON LA HERRAMIENTA PowerShell (desde Bash de fondo falla: py no existe, medido 2026-12-02) `py -3 ~\herramientas\vigilar-trabajador.py <carpeta>`: VEREDICTO-FINAL = avisar a Franco; DESTRABA SOLO, sin Franco: CAIDA = la retoma con su memoria; QUIETA (termino sin veredicto o espera algo) = la retoma con "segui, nadie te va a responder" y su ultima pantalla; TRABADA (45 min sin avance) = la frena y la retoma con su ultima pantalla y orden de cambiar de enfoque; 4 destrabes sin avance = MUERTO y el chat duenio termina la oferta el mismo desde estado.md. Bitacora: <carpeta>igilante.log. Prohibido `claude -p` para ofertas, flags de permisos (--dangerously-skip-permissions, --permission-mode) y worktrees. Varias ofertas a la vez = un trabajador por oferta, cada uno con su candado. Requiere en ~/.claude/settings.json `"worktree": {"bgIsolation": "none"}` (sin eso la sesion de fondo no puede escribir en el cerebro; el script sale 3 "SIN AJUSTE" y la oferta se arma en el chat duenio con agentes, como antes, sin pedirle nada a Franco).

# Lanzar una oferta (orquestador + subagentes, con todo el cerebro)

> SOLO OFERTAS NUEVAS. Si Franco dice "clona", "duplica" o "replica" una oferta en otro mercado, NO es esta skill: usar `clonar-oferta` (regla 70; el original manda, copia literal traducida). No mezclar agentes ni reglas.

> BRIEF compartido (analista-anuncios, 2026-11-10): antes de crear o lanzar anuncios leer `02-notas/aprendizajes-creativos-meta-ads.md` (reglas medidas por anuncio: firme / tendencia / hipotesis) y el de la oferta si existe. Lo firme se aplica; lo hipotesis se prueba a proposito.

Modelo de Luca: un orquestador por oferta, subagentes por etapa, cada salida verificada por
artefacto antes de seguir. Esta skill NO reemplaza las skills del cerebro: las llama en orden y
las une. Si una etapa no tiene skill o nota, se para y lo dice; no improvisa.

## REGLA 65: REHACER = BORRAR LO ANTERIOR EN META (Franco, 2026-11-17, obligatoria)
Toda vez que se rehace o corrige un borrador/anuncio/conjunto/campana, lo reemplazado se borra en Meta en el mismo paso y meta-armador/meta-auditor verifican por conteo que la campana tenga EXACTAMENTE los anuncios de la ficha (hoy 3), sin duplicados ni borradores viejos. meta-auditor da CORREGIR si hay de mas. Nunca borrar activos con gasto/ventas sin orden de Franco. Ver CLAUDE.md regla 65.
BARRIDO DE CIERRE (Franco 2026-11-19): al publicar definitivamente lo que corresponde, meta-armador borra en Meta TODO lo que sobro de esa creacion (borradores obsoletos, intentos fallidos, duplicados, creativos huerfanos) y meta-auditor lo verifica listando la cuenta de la campana. La oferta no se da por lanzada con borradores sobrantes.

## PARAMETROS VIGENTES: UNA SOLA FICHA (Franco, 2026-11-17)
Cantidad de anuncios, presupuesto, cuenta y cuando se consulta a Franco salen SOLO de `02-notas/ficha-lanzamiento-vigente.md` (hoy 1-1-3 a 15 USD, por ahora). Si abajo o en un agente hay otra cifra (1-1-5, 25 USD), manda la ficha. Franco solo dice "lanza X": no se espera su veredicto de videos ni de nada; `video-auditor` es la compuerta. AUDITAR UNA SOLA VEZ: cada pieza aprobada se sella con `py -3 ~/herramientas/sellos.py sellar <oferta> <pieza> APROBAR <ruta|--ext huella>`; al cerrar `sellos.py verificar <oferta>` y se reaudita SOLO lo editado despues del sello. Prohibido decir "no revise X" de algo sellado.

## REGLAS DE EJECUCION Y TOKENS (Franco, 2026-11-11; se agoto el limite de 5 h con 35 agentes, 9 reintentos iguales)
- (2026-11-24, [[ingenieria-inversa-subir-aov-2026-11-24]]) Pedido en lote a un agente = UN prompt completo con su checklist (precios/checkout: [[checklist-aov-tiendas-activas]]). Prohibido corregir por SendMessage a un agente terminado salvo dato nuevo de Franco: relee todo su contexto (caso: 462k). Lista blanca de tiendas una vez, en archivo, leida por todos.
1. PARALELO: al abrir cada paso, lanzar en UNA sola tanda todo lo independiente (landing, ebook, imagenes, guiones). Se espera solo lo que depende: portada antes de todo; videos despues de PDF y landing.
1b. CONSTRUCTORES PESADOS (ebook, landing, postcompra, meta-armador): primer intento YA con prompt angosto (rutas + PROHIBIDO + autochequeo). Medido 2026-11-19: 9 de 9 especializados con prompt amplio cayeron y se rehicieron con general-purpose angosto.
2. Agente caido o 429: causa raiz y prompt angosto (lista de lectura + PROHIBIDO). Nunca relanzar el mismo prompt. Agentes constructores: general-purpose angostos si los especializados caen.
3. PROHIBIDO a todo agente TRABAJADOR: ver_landing, leer_html, listar_versiones_html, PDFs, PNG/JPG enteros, INDEX.md, abrir skills. Verificar con curl|grep o miniaturas. Los AUDITORES (landing-auditor, postcompra-auditor) SI usan esas herramientas de lectura porque es su trabajo, volcando la salida a archivo y leyendo con grep (nunca >5k chars al contexto).
4. Salida >5k chars no entra al contexto del orquestador: a archivo + grep. Reportes de agentes: 4-6 lineas.
5. El trabajador corre script de autochequeo (conteos, tiempos, cruces ingredientes-lista, bloques e imagenes, palabras prohibidas) ANTES de pedir auditor; el auditor juzga criterio, no cuenta.
6. Cuota: los subagentes tambien gastan el limite de 5 h; no auditar dos veces lo que no cambio.

## LECCIONES MUNECOS NAVIDAD CROCHET GR (modelada, 2026-12-11; [[ingenieria-inversa-lanzamiento-munecos-navidad-crochet-gr-2026-12-11]])
- Promesa con numero ("50 munecos") = el plan del ebook trae ESE numero de unidades completas ANTES de gastar APIMart (ebook-auditor-previo lo bloquea). Medido: salio con 4/50 y se rehizo al final.
- APIMart 402 con Franco diciendo "recargue" = el saldo entro a la CUENTA pero el TOKEN tiene cupo propio: pedirle subir el cupo del token (APIMart > Tokens) en la misma linea del aviso.
- Checkout: los campos se juzgan por captura movil, nunca por el markdown de firecrawl (muestra bloques ocultos: falso positivo del auditor).
- Tope de trabajadores = ilimitado (Franco 2026-12-11): nada queda EN COLA.

## LECCIONES NUMERELE INGERILOR RO (modelada, quiz, 2026-11-30; [[ingenieria-inversa-lanzamiento-numerele-ingerilor-ro-2026-11-30]])
1. No se dice LANZADA sin `chequeo-lanzamiento.py compuertas` y `payload-meta.py vivo --campana <id> (lee Meta en vivo; reemplaza a verificar con .json, 2026-12-02)` en verde: 4 fallas (IA destino, copy, B6, bonos) las vio Franco porque la regla estaba en notas y nadie media lo publicado.
2. Meta: mirar degrees_of_freedom_spec.creative_features.standard_enhancements (OPT_OUT), no solo advantage_plus_creative_enhancements.
3. Quiz: B6 con portada del principal y bonos con sus portadas de portada/extras, nunca emoji.
4. Auditor que contradice un cambio recien hecho = re-verificar sin cache (Firecrawl maxAge 0 o Chrome, viewport + captura en el mismo script) antes de rehacer.
5. Cada APROBAR se graba en sellos.json en el acto; nombre de producto sin "-X%" (lo pone el badge); rutas con $env:USERPROFILE; agentes sin rm y solo su carpeta.

## LECCIONES BIBLIA EN COMIC RO (modelada, 2026-11-29; [[ingenieria-inversa-lanzamiento-biblia-en-comic-ro-2026-11-29]])
1. Candado de oferta ANTES de todo; pedido del trabajador en `<carpeta>\pedido-trabajador.md` y lanzado con lanzar-trabajador.ps1 (MODO HIBRIDO).
2. Formato que nombra la oferta (comic, coloreo, recetario) manda sobre "infografia realista": se fija en la ficha antes de la portada mirando 5-10 paginas de la referencia.
3. Libro rehecho = mismo pedido rehace videos (solo paginas), anuncios (regla 65), carrusel, beneficios e imagen de oferta.
4. Imagen de oferta: fondo IA + portadas reales y precio con Pillow.
5. Texto en otro idioma a Franco: original + traduccion literal.

## LECCIONES ALMA GEMELA RO (quiz, 2026-11-28; [[ingenieria-inversa-lanzamiento-alma-gemela-ro-2026-11-28]])
1. ebook-auditor-previo (y portada-auditor previo) los lanza el ORQUESTADOR en el mismo turno que el constructor; nunca "si no respondo, genera igual".
2. Espia y etapa A en paralelo si la investigacion base ya trae quiz/bumps/upsells; guiones+clips (fase 1) en paralelo con la portada.
3. Videos: autochequeo pagina mostrada = idea de la frase (titulo real de la pagina); corte directo entre paginas, nunca overlay con x variable; OCR de clips en fase 1.
4. Ficha: portada con ruta relativa `ebook/portada.jpg`; landing-constructor deja landing/publicada.html; notas internas sin la palabra prohibida. Correr verificar-ficha.py antes del congruencia-auditor.
5. Stripe tienda nueva: Pagos > "Copiar de otra tienda"; reemplazar window.confirm antes de botones con confirmacion.

## LECCIONES MAPA OCULTO RO, MODELADA (2026-11-28; [[ingenieria-inversa-lanzamiento-mapa-oculto-cuerpo-ro-2026-11-28]])
1. Postcompra 2x1/3x1: precio fijo del mercado = 2 x precio final + 50% en la oferta (nunca 0% ni precio_original suelto: esconde el tachado). Precio exacto de oferta.md; verificar % != 0 con ver_postcompra. Va en el PRIMER prompt del postcompra-constructor.
2. Creador, primer prompt: clips de la edad del avatar y toda frase organo-emocion "segun la tradicion antigua"; autochequeo fotograma de CADA caja roja + LUFS -14 +-1 antes del auditor; voz Gemini fast/brisk.
3. Tras cada auditor: `ls _staging/_gates/ | grep <oferta>`; si no grabo, auditor corto nuevo. No sellar a mano.
4. Orquestador lanza ebook-auditor-previo y portada-auditor (los constructores no pueden).
5. Bonos: cargar su valor en el mercado del pais para el checkout. Textos fijos del checkout = ADVERTENCIA.

## LECCIONES TIPO DE APEGO RO, QUIZ (2026-11-27; [[ingenieria-inversa-lanzamiento-tipo-de-apego-ro-2026-11-27]])
1. Creador: SOLO preguntas, condicional o 3a persona sobre el espectador (nicho psicologia/relaciones = atributo personal en Meta). Grep antes del auditor. Costo de no hacerlo: 4 vueltas.
2. Jurado sobre GUION en la tanda del video-auditor previo; despues del render: jurado + congruencia y RECIEN video-auditor posterior.
3. Nadie cambia precios de oferta.md; 2x1/3x1 = precio exacto del upsell. Armador: titulo/descripcion literal de copy-anuncios.md, sin descuentos ni estrellas/5/5.
4. Reparto desde el arranque: landing-constructor (tienda venta) + agente QUIZ (skill quiz-landing: quiz + venta en la MISMA landing, nunca tienda quiz; Franco 2026-11-27) + agente PIXEL (CAPI en ambas tiendas; nunca en la misma tarea que UTMIFLOW) + ebook-constructor hace principal Y portadas U1-U4/D4 + paquetes Pillow en un lote.
5. Al crear tienda: eliminar productos que la tienda crea sola; productos.md con product_id y offer_id separados.
6. "No es diagnostico" = descargo prohibido. Promesa completa en titulo de anuncio y quiz.
7. Auditores: "Tu PRIMERA linea, exacta y sola: APROBAR <slug>".
8. Un chat por etapa grande (oferta+portada / tienda+libro+videos / Meta+cierre). Arreglos de 1-3 frases: el orquestador con python, no un agente.

## LECCIONES TEST APEGO RO (quiz, 2026-11-27; [[ingenieria-inversa-lanzamiento-test-apego-ansioso-ro-2026-11-27]])
1. oferta-investigador: calcula el AOV con tomas reales de S/O y rehace antes de entregar si <1,5x; ningun bump repite una semana del principal.
2. Al crear la tienda: listar_productos; todo bono que agrego la IA de Impultienda se vuelve bono real (libro collage + portada + bloque landing) en ese paso.
3. Quiz, pixel+CAPI, UTMIFLOW y token Clarity: UN general-purpose desde el inicio (landing-constructor no tiene esas tools).
4. Primer prompt landing: receta EXACTA del carrusel (car+trk, SEG=34) + leccion Tarot 6 copiada literal.
5. Postcompra: "-{discount}" sin % (el token trae %); downsell CON juego (regla 71).
6. Videos: autochequeo hoja de cuadros a 4 fps en cada cambio de pagina (paginas quietas) antes del auditor; render-ro.py trae deslizamiento SLX, no copiarlo.
7. Copy: toda cifra (preguntas, minutos, dias) se copia del quiz/landing PUBLICADOS; descripcion sin estrellas ni calificaciones en oferta nueva.
8. Cada prompt termina "reporte <=6 lineas; detalle a archivo". Un chat por etapa grande.

## LECCIONES TAROT RO (2026-11-26; [[ingenieria-inversa-lanzamiento-tarot-ro-2026-11-26]])
1. TODO prompt de auditor termina con: "Tu PRIMERA linea: APROBAR <slug> o CORREGIR <slug>; cita rutas/ids". Sin el slug el hook no graba el APROBAR (costo 5 relanzamientos). Correr chequeo-lanzamiento.py tras cada auditor.
2. El orquestador lanza los auditores; el trabajador nunca escribe APROBAR ni intenta auditarse.
3. Bumps/upsells/downsells: generar sus libros DESDE EL PANEL en Collage (menu > Generar con IA > Clasicos > Collage), reponer portada y verificar bajando el PDF (>=10 imagenes). El conector no trae estilo.
4. Ebook: imagenes JPEG q78 + PyMuPDF garbage=4 antes de entregar (<20 MB); paginas de lista/tabla llenas >=70%.
5. Videos: autochequeo antes del auditor = fuentes unicas por TANDA, esqueleto de paginas distinto por video, OCR de clips (handles, texto quemado), carteles debajo de portada achicada, apertura dividida en los 3, musica base -35 dBFS, cierre 3,5 s. Jurado = 10 agentes haiku a ciegas desde el inicio.
6. landing-constructor primer prompt: sin aviso de entrega inmediata (ocultar_ayuda_email=true), titulo de pestana y meta = promesa, valor de bonos igual en landing y checkout, 2x1/3x1 con precio_original = suma de partes.
7. Verificar Impultienda con API de Firecrawl (firecrawl-rotar.py --clave, maxAge 0), nunca curl; lo oculto se mide con captura movil.
8. Ficha: landing y anuncios_copy = solo rutas.

## TRAMO META SIN VUELTAS (Rodilla IT, 2026-11-22; [[ingenieria-inversa-lanzamiento-rodilla-it-2026-11-22]])

## LECCIONES IESLEA RO (2026-11-26; [[ingenieria-inversa-lanzamiento-iesle-craciun-ro-2026-11-26]])
1. Libros IA (collage) de bumps/bonos/postcompra los dispara el ORQUESTADOR apenas existen los productos, en paralelo; guardar URL de portada antes y reponerla despues (generar pisa portada). Portadas extra (2026-11-29): la portada del bono se genera como tapa (APIMart, regla 55), nunca se toma una pagina del libro collage.
2. Primer prompt del landing-constructor: disenar_checkout ocultar_ayuda_email=true, telefono y direccion off, grep "e-mail"/"PDF" en el HTML.
3. earshot de TODOS los videos antes del video-auditor; remezcla = re-earshot. Voz suave: base MV 0,035.
4. Prompt del postcompra-auditor: "upsell Y downsell llevan juego (regla 71)". Prompt de todo trabajador: "PROHIBIDO rm".
5. Firecrawl rotado en el pre-vuelo, no cuando falta.

## LECCIONES MANIFESTAZIONE IT (2026-11-25; [[ingenieria-inversa-lanzamiento-manifestacion-oculta-it-2026-11-25]])
1. Al recibir "lanza X": `grep -n "bump\|upsell\|downsell\|1-1-" CLAUDE.md` DEL DISCO y la ficha vigente. El CLAUDE.md cargado en el chat puede estar viejo (salio 3 bumps en vez de 5+4+4). Los numeros que van al prompt de cada agente salen del disco.
2. SendMessage SOLO para un agente que se CAYO a mitad. Corregir algo de un agente que TERMINO = Agent nuevo con prompt angosto (rutas + lista exacta de fallas + PROHIBIDO). Medido: videos 4 reanudaciones = ~450k; carrusel 3 = ~180k cada una; postcompra 2 = ~400k.
3. Landing: carrusel (6 paginas interiores del PDF real), recorte de portada (alfa 0 en esquinas, sin mancha, sin corte abajo, miniatura) y cierre van en el PRIMER prompt del landing-constructor, no en agentes aparte.
4. Videos: transcribir CADA frase de voz apenas se genera (faster-whisper local, array float32 16 kHz) y regenerar solo la frase mala; sellar video por video (`--ext` por archivo), nunca la carpeta, para que editar VIGENTES.json no rompa el sello.
5. meta-armador deja escritos el registro-pruebas-meta-ads (regla 19) y corre `py -3 ~/herramientas/payload-meta.py vivo --campana <id>` en VERDE (lee Meta en vivo; la frase META-VERIF ya no cuenta como prueba, 2026-12-02) en el mismo paso: si no, meta-auditor y chequeo-lanzamiento dan rojo una vuelta.
6. Libro: "breve pero epico": objeto de deseo (grimorio, sellos, doble pagina ilustrada), nunca revista ([[2026-11-25-ebook-objeto-de-deseo-no-revista]]).
1. ANTES de tocar Meta: `py -3 ~/herramientas/chequeo-lanzamiento.py <oferta>` y lanzar EN UNA TANDA los auditores que falten.
2. Conjunto y anuncios SOLO con payload-meta.py (via meta-armador o copiando sus JSON literal), aunque el pedido traiga los datos masticados. Nunca a mano: a mano salio LEARN_MORE, sin molde, sin destination_spec/tracking_specs y zona horaria errada.
3. Re-auditoria = Agent NUEVO del auditor (prompt angosto). Reanudar con SendMessage NO graba el APROBAR del hook y el chequeo queda rojo.

## Mapa de agentes y bucle de calidad (2026-11-08, pedido de Franco: autonomia total, todo auditado)
El orquestador es ESTA sesion (un subagente no puede llamar a otros). Cada etapa: trabajador -> auditor -> arreglo,
si no pasa, NUNCA se frena (Franco 2026-11-17: no existe el estado BLOQUEADO): se cambia de enfoque (nunca reintento igual, regla 54) y se sigue hasta APROBAR y lanzar, sin preguntar.

| Etapa | Trabajador (agente) | Auditor (solo lectura) |
|---|---|---|
| A Oferta | `oferta-investigador` | `congruencia-auditor` (promesa, precio, reglas) |
| B Landing y tienda | `landing-constructor` | `landing-auditor` |
| B2 Ebook | `ebook-constructor` (usa skill `ebook-apimart`) | `portada-auditor` (portada, previo y posterior) + `ebook-auditor-previo` antes de gastar, `ebook-auditor` despues |
| D Videos | `creador-creativos` (+ `buscador-anuncios-ganadores-ps` para referencias) | `jurado-anuncios` + `congruencia-auditor` |
| E Meta | `meta-armador` | `meta-auditor` (antes de activar y despues) |
| F Cierre | — | `sellos.py verificar` + `congruencia-auditor` SOLO sobre lo sin sello o editado despues del sello |
| Siempre | `aprendiz` ante cada CORREGIR/BLOQUEAR, correccion de Franco o resultado de prueba | — |

Paralelo permitido: B, B2 y D juntos (usan el mismo `oferta.md`); E espera a B aprobada y D aprobada.
Ahorro de tokens (regla 49): cada agente recibe SOLO la ruta de `oferta.md` y las salidas ya aprobadas, no el chat;
los auditores reciben datos ya leidos y devuelven una linea de veredicto + fallas; nada de pegar salidas largas.
Calidad: ningun auditor se saltea ni se reemplaza por "se ve bien"; los auditores leen con sus herramientas y `evidencia.md`; lo ilegible es ADVERTENCIA (no frena ni se aprueba a ciegas): el orquestador lee ESE dato del artefacto (Firecrawl, Chrome de trabajo, conector) antes de activar y lo anota en evidencia.md; una falla confirmada si frena.
Fuente unica: todo agente lee primero `02-notas/reglas-de-franco-para-agentes.md` (reglas de Franco + "Checklist aprendido"). Cada agente trae su "Carga obligatoria".

## SECUENCIA ESTRICTA Y GARANTIAS (2026-11-08): nada depende de que el orquestador se acuerde
Estado en disco: `_staging/<oferta>/estado.md` (una tabla: etapa | trabajador | auditor | veredicto | vuelta | fecha).
Se crea al recibir "lanza X" y se actualiza al cerrar CADA paso. Si el chat se compacta o se abre otro, se retoma
leyendo SOLO ese archivo (ahorra tokens y evita saltear pasos). Una etapa sin fila APROBAR en estado.md NO se da por hecha.

NOMBRE Y PROMESA DE FRANCO (2026-11-20, regla dura): ANTES de todo, al recibir "lanza X": (1) guardar la orden cruda en `_staging/<oferta>/brief-franco.md` (nombre = texto despues de "lanza X", y la promesa/contexto si la dio; sin promesa, promesa = nombre); (2) ficha: `nombre_franco` y `promesa_franco` literales + `nombre`/`promesa` = traduccion fiel al idioma del mercado. Nadie los acorta, optimiza ni inventa (ni numero ni plazo que Franco no dio). Los auditores comparan contra brief-franco.md; `verificar-ficha.py` lo exige. Solo Franco los cambia.
Excepcion (Franco 2026-11-29): promesa >60 car. = `nombre_corto` 3-7 palabras en tapa/producto/anuncios; promesa en subtitulo y H1. verificar-ficha.py exige nombre_corto si len(promesa)>60.

PRODUCTO PRIMERO + FICHA MAESTRA (Franco, 2026-11-09): al recibir "lanza X" se hace la investigacion COMPLETA de mercado
y se crea `_staging/<oferta>/ficha-maestra.md` desde `_plantillas/ficha-maestra.md` (promesa, nombre, plazo, precios, portada).
Landing, ebook, videos y anuncios COPIAN de la ficha, nunca reescriben. La portada con la promesa se hace ANTES que la
landing y los anuncios (paso 2), se aprueba y queda intocable: es la misma en landing, videos y anuncios.
Chequeo mecanico en cada cierre: `py -3 ~/herramientas/verificar-ficha.py <oferta>` debe decir `ficha ok`.

Orden fijo (no se saltea ni se reordena):
1. Pre-vuelo: `estado.md`, cuenta Meta usable, pasarela, `cobro-por-mercado`, CAPI (regla 23). Falta algo = Claude lo resuelve (conector, herramientas, Chrome de trabajo salvo Facebook/Meta: ahi API y si no, Claude in Chrome) y sigue.
2. A `oferta-investigador` (investigacion completa + ficha-maestra) -> `congruencia-auditor`.
2b. PRODUCTO: `ebook-constructor` hace SOLO la portada con la promesa exacta -> `portada-auditor` -> se escribe `portada:` en la ficha.
3. Con la portada aprobada, en paralelo: B `landing-constructor` -> `landing-auditor`; B2 resto del ebook (con sus dos auditores);
   D `creador-creativos` -> `video-auditor` + `jurado-anuncios`. Los tres leen la ficha.
4. Cierre de piezas: `sellos.py verificar <oferta>`; `congruencia-auditor` solo cruza lo sin sello o editado despues (ya auditado y no tocado = no se reabre, se cita el sello).
5. E `meta-armador` en PAUSA -> `meta-auditor`. Ante CUALQUIER edicion posterior hay que volver a auditar.
6. Activar SOLO con la orden de Franco en su mensaje. 7. `meta-auditor` de nuevo ya activa + verificacion final (punto 7).
8. `aprendiz` siempre: despues de cada CORREGIR/BLOQUEAR, de cada correccion de Franco y al cerrar con lo que salio bien/mal.
8b. LAZO AUTOMATICO (Franco 2026-11-17, regla 67): auditor dice CORREGIR o BLOQUEAR => el orquestador, EN EL MISMO TURNO, vuelve a llamar al trabajador de la etapa anterior (armador, constructor, creador) con la lista exacta del auditor, el trabajador corrige (si ya fallo igual, cambia de enfoque), y se re-audita. Se repite hasta APROBAR. Prohibido cerrar en "bloqueado", esperar a Franco o pedirle que revise. Solo se le pide a Franco lo que es de su cuenta (login) o su decision.
8c. CANDADO (Franco 2026-11-17): ANTES de activar correr `py -3 ~/herramientas/chequeo-lanzamiento.py <oferta>`. Rojo = el hook niega ads_activate_entity aunque Franco haya dicho "lanza": se vuelve a la etapa que falta (regla 67), se corrige y se repite hasta verde. Nunca pedirle OK a Franco para saltarlo. El meta-armador anota el id de campana en estado.md al crearla. Medicion: `chequeo-lanzamiento.py metricas`.
9. Cierre: una linea LANZADA/PARCIAL, `estado.md` final, lista unica "esperando a Franco" (voz en polaco, gusto, compra de prueba).

Lo que GARANTIZA el sistema (hooks del harness, `herramientas/hook-garantias-agentes.py`; no dependen de la memoria):
- Correccion de Franco ("esta mal", "te dije", "otra vez"...) -> marca pendiente + aviso; el turno NO cierra hasta que se llame a `aprendiz`.
- Activar en Meta (`ads_activate_entity` o status ACTIVE) se BLOQUEA sin: orden de Franco (12 h) + APROBAR de `meta-auditor` (6 h)
  + `landing-auditor` y `congruencia-auditor` (7 dias). El APROBAR lo guarda el hook al terminar cada auditor
  (su primera linea es el veredicto). Cualquier crear/editar en Meta invalida el APROBAR del `meta-auditor`.
- Franco puede saltar los auditores diciendo "sin auditor" en su mensaje.
Lo que NO garantiza un hook (se cumple con esta secuencia y `estado.md`): el orden de las etapas B/B2/D y que cada trabajador
pase por su auditor antes de seguir. Si se detecta un paso salteado: se vuelve atras y se escribe via `aprendiz`.
Aprendizaje (obligatorio): CUALQUIER correccion, queja o rechazo de Franco sobre algo que hizo un agente (aunque sea de pasada) -> el orquestador llama a `aprendiz` EN ESE TURNO, antes de seguir; aprendiz agrega la linea al Checklist aprendido y la leccion. Tambien tras cada oferta y cada CORREGIR/BLOQUEAR de un auditor. Error repetido 3 veces = causa raiz + checklist dentro del agente que falla.
Costo bajo: auditores devuelven 1 linea + fallas; trabajadores reciben rutas, no texto; imagenes solo en miniatura; sin releer lo ya aprobado.
Subida a Impultienda: el conector `impultienda_*` (regla 46); Chrome de trabajo solo si el conector no cubre el paso.
Limite honesto: el sistema reduce errores y los atrapa antes; no los garantiza en cero. Lo que no puede auditar un agente
(escuchar la voz en polaco, el gusto de Franco) queda marcado "esperando a Franco" en una sola lista.

## COMPUERTA PRE-ACTIVACION PUNTA A PUNTA (Franco, 2026-11-14, regla dura)
Sin TODO esto verificado en vivo no se activa: exactamente 5 order bump pre-compra en el checkout + 4 upsells + 4 downsells (regla 58, D52; corregido en auditoria 2026-12-02); upsells/downsells en HTML con juego publicados + A/B activo; landing con carrusel del libro y checklist de 20; audio polaco/idioma de cada video ESCUCHADO (transcripcion vs guion); ganchos de TikTok virales filtrados por likes con fuente; portada del libro en la MITAD de la pantalla desde 0,0 s; `sellos.py verificar` sin piezas EDITADAS ni sin sello (lo auditado y no tocado NO se reabre: se cita el sello; solo se abre en vivo lo nunca auditado o editado despues). Prompt a auditores: pasarles la lista de piezas a mirar y los sellos vigentes.

## CIERRE: PROHIBIDO PARCIAL CON ORDEN DE LANZAR (Franco, 2026-11-12; leccion 2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente)

0. NUNCA PARAR (Franco 2026-11-20): el turno nunca termina con pasos pendientes. Al cerrar cada paso lee estado.md y arranca el siguiente; con agentes en segundo plano haz otro paso independiente; tras compactar, primera accion = leer estado.md y seguir sin pausa. Token CAPI y todo dato sacable: sacalo solo (panel por Chrome de trabajo), nunca se lo pidas a Franco. [[2026-11-20-lanzar-nunca-terminar-turno-con-pasos-pendientes]]
1. Con "lanza X" el turno termina SOLO en LANZADA. Conector caido o cuota agotada = rodear (otra via) o reanudar apenas vuelva; nunca cerrar frenado. PARCIAL con fallas arreglables = seguir el bucle trabajador -> auditor -> arreglo (sin tope de vueltas; cada vuelta con enfoque distinto), sin reportar antes.
1b. BLOQUEANTE (Franco 2026-11-14; cantidad segun la ficha vigente, hoy 1-1-3, 2026-11-17): anuncios segun la ficha, pasarela del pais activa (regla-impulpay-o-stripe-por-pais), landing-auditor sin fallas confirmadas. "Sin auditor" solo lo dice Franco; Claude no lo ofrece ni lo necesita (los auditores tienen herramientas). Si falta algo, se resuelve; no se cierra.
2. Videos: guion + tabla frase-clip -> `video-auditor` PREVIO + `jurado-anuncios` sobre el guion -> recien despues render. Clips filtrados por tema del producto; 30-40 s medido en el guion; earshot corrido en TODOS antes del auditor posterior.
3. Pre-vuelo de plataforma antes de la etapa B: tipo de landing (plantilla o HTML propio: edicion con guardar_html), textos fijos de la plataforma (modal downsell, avisos del checkout) y que herramienta los edita; lo no editable se desactiva al inicio.
   3b. (II Lettura Fluida 2026-11-22) Pre-vuelo de saldo y permisos: `GET https://api.apimart.ai/v1/user/balance` con la clave del script de imagenes (402 = sin saldo: avisar a Franco EN ESE MOMENTO en una linea y seguir con lo que no usa imagenes; el ebook principal por IA de Impultienda es solo puente, se rehace). Probar tambien que el subagente tenga permiso de `impultienda_guardar_html`/`guardar_html_postcompra`; si se niega, lo publica el orquestador directo, sin reintentar el subagente.
4. Herramienta nueva del conector: ToolSearch select:<nombre> primero (schema), no probar a ciegas.
5. Si la cuota de agentes cae, seguir con lo que no la gasta (ffmpeg, scripts, conector) y reanudar con SendMessage.

## EVIDENCIA, AUDITORES Y CUOTA (Franco, 2026-11-17: calidad + menos tokens + velocidad)
- Antes de CADA auditor corre `py -3 ~/herramientas/evidencia-oferta.py <oferta> <urls>` (deja `_staging/<oferta>/evidencia.md`). Los auditores tienen Impultienda de lectura, Firecrawl scrape y Bash: leen solos checkout, bumps, portada y precio con proxy de pais. Respaldo: Chrome de trabajo (abrir-oculto.ps1, cerrar al terminar).
- Veredicto: solo una FALLA CONFIRMADA frena. Lo que no se pudo leer = ADVERTENCIA anotada (el hook no la trata como bloqueo) Y el orquestador lo lee del artefacto antes de activar. Nada pide OK a Franco; el unico "sin auditor" es suyo.
- Anuncios: SIEMPRE simples (video_data), nunca flexibles/dinamicos (`asset_feed_spec`); lo prohiben meta-armador, meta-auditor y hook-armado-meta.
- Cuota de 5 h: auditores y armador en `model: sonnet`; pasar RUTAS a los agentes, no texto; tandas paralelas de lo independiente; cero reintentos iguales; auditar una sola vez (sellos); reanudar un agente caido con SendMessage, no con uno nuevo.
- Graph API directa: no se usa (app en modo desarrollo, error 1885183). La via oficial es borrador por conector + `ads_activate_entity`.

## MODO MODELAR (Franco, 2026-11-20; skill modelar-oferta)
Si el pedido dice "MODO MODELAR", existe `_staging/<oferta>/modelo.md` (lo escribe `modelo-espia`). Todo el proceso es igual;
cada trabajador lo lee ANTES de su etapa y lo usa asi:
| Etapa | Que toma del modelo |
| A oferta-investigador | avatar, angulo, mecanismo, bonos y logica de precio como punto de partida; la investigacion y voz-cliente CONFIRMAN o corrigen (no se salta). Nombre/promesa: los de Franco; si no dio, los de modelo.md con el formato de modelar-oferta |
| B landing-constructor | orden de argumentos y objeciones dentro de NUESTROS 8 bloques; nunca su estructura ni texto |
| B2 ebook / portada | temas que promete el competidor; diseno 100% nuestro |
| D creador-creativos | ganchos top del modelo = fuente de regla 57/59b (reescritos, uno distinto por anuncio) |
| postcompra / pricing | idea de upsells del competidor, dentro de reglas 58 y 71 |
Prohibido copiar texto, imagenes, marca o nombre del competidor. Auditores y chequeo-lanzamiento.py: sin cambios.

## 0. Lectura obligatoria (CLAUDE.md, protocolo de lectura; no leer carpetas enteras)
1. `HOT.md` (estado vivo, cuentas, bloqueos).
2. `03-mocs/moc-productos-digitales.md`, `moc-meta-ads.md`, `moc-cerebro-ia.md`: los mapas por area.
3. `04-lecciones/INDEX.md`: SOLO las senales de las areas que se usan (ofertas, productos-digitales,
   meta-ads, finanzas, cerebro-ia). Abrir la leccion completa solo si su senal matchea la etapa.
4. Reglas que mandan (si hay conflicto, gana la mas nueva): `decisiones-oferta-franco-2026-10-29`
   (D1-D29, solo ofertas nuevas), `decisiones-landings-franco-2026-10-31` (landings), CLAUDE.md
   seccion "Vigentes" y reglas 14, 16, 17, 18, 19, 20, 23, 34, 41, 43, 44, 46.
5. Criterio de origen (no manda sobre lo anterior): `metodo-mentor-luca-resumen`.

## 1. Entrada (solo de Franco)
- Oferta + nicho + pais/idioma + presupuesto por campana. Sin eso: una linea pidiendo lo que falta.
- Precios: D5 de Luca, los fija Claude sin OK y se registran en el diario.
- Todo lo demas (promesa, precio, landing, copy, anuncios, UTM, pixel, cuenta) lo decide Claude.

## 2. Pre-vuelo (artefacto, sin gastar)
- Impultienda: `impultienda_listar_tiendas` → tienda de la oferta activa. Una tienda por oferta y por pais.
- Cuenta Meta: `ads_get_ad_accounts` → ACTIVE, `is_queryable`, `has_payment_method`. Usar solo cuentas
  sanas del mapa de cuentas de HOT.md. Nunca DISABLED ni UNSETTLED.
- Pixel con token CAPI (regla 23): `ads_get_dataset_stats` con SERVER_ONLY.
- Mercado nuevo: `cobro-por-mercado` ANTES de hablar de anuncios (regla 16) y `lanzar-producto-pais`
  con `diagnostico-lanzamiento.py` (checklist maestro).
- Si algo falla: NO parar (Franco 2026-11-17). Causa raiz, otra via (conector, herramienta, Chrome de trabajo salvo Meta: API o Claude in Chrome), anotar el paso en `estado.md` y seguir hasta LANZADA. Solo se le dice a Franco lo que exige SU cuenta (login) en una linea.

## 3. Oferta (subagente A, secuencial)
> PROMESA, MAGIC Y STACK (Franco 2026-12-11, regla dura, oferta nueva/modelada; [[decisiones-franco-videos-impultienda-y-ofertas-2026-12-11]] D8-D10): promesa = "logra <resultado medible> en <tiempo> mediante <metodo con nombre propio>" + subpromesa ("accederas a ... para que empieces en los proximos <tiempo>"); vender el despues, simple, palabras del avatar. Sin nombre de Franco: nombre corto MAGIC (Magnetico, Avatar, Goal, Intervalo, Contenedor). Cada bono mata UNA objecion real nombrada (cero relleno) y el stack vale 4-10x el precio. Mandan: nombre/promesa de Franco si los dio y 3 bonos exactos (regla 56).
`investigar-mercado` → `voz-cliente` (banco de citas, 30 o mas) → `oferta-completa` (promesa,
mecanismo, bonus) → `pricing` (front, 5 order bump pre-compra, 4 upsells + 4 downsells, precio por mercado en moneda local).
Chequeos de cerebro: `criterio-seleccion-ofertas-nuevas`, `protocolo-denuncia-copias` si hay copia.
Salida: nombre y promesa LITERALES de Franco (igual en H1, portada y anuncio, D7; sin inventar numero ni plazo), avatar, precio, 5 order bump pre-compra y 4 upsells + 4 downsells (regla 58, D52: siempre 5+4+4).
Precios: lo decide Claude (regla 25); se anota en 01-diario.

## 4. Produccion en paralelo (subagentes B, C, D con la salida de 3)
- B. Landing: `maqueta-landing` → `circuito-landing-impultienda` (montar-landing-shopify archivada 2026-12-03: no se usa Shopify).
  Reglas: `decisiones-landings-franco-2026-10-31` (tienda por oferta y pais, moneda local, estructura
  fija, sin multi-idioma), `procedimiento-identidad-visual-landing`, `referencias-landings-ganadoras`
  (8 landings ganadoras como modelo, no se copian a ciegas), `landings-contadores-y-urgencia-regla-de-franco`.
  Compuerta: `evaluar-landing` (ENTREGABLE / NO ENTREGABLE).
- C. Imagenes: `apimart-generacion-de-imagenes` (portada y piezas). Tope APIMart 8 USD por oferta, lo decide Claude sin pedir OK.
- D. Anuncios creativos: `creativos` o `metodo-6c` / `ugc-dopamina` si es video con persona; piezas
  4x5 y 9x16; `transcreacion-landings-y-anuncios-por-idioma` si cambia el idioma.

## 5. Anuncios (subagente E, con la URL de la landing viva)
Armar anuncios = [[payload-dorado-anuncio-meta]] (orden fijo, un paso, lista unica de 15 items sobre lo PUBLICADO; hora = zona de la cuenta, no AR; falla = reenviar creativo completo). Correr chequeo-lanzamiento.py antes de activar. Si esto choca con la linea de abajo, manda la nota.
`meta-ads` con la capa de Franco 2026-10-29: 1 campana, 1 conjunto, N anuncios segun la ficha vigente (hoy 3; antes 5: 3 problema-solucion +
2 prospeccion), Advantage+ en campana y conjunto, sin catalogo (regla 17), identidad = pagina de
Facebook con creative inline DE CERO `object_story_spec` (post-id prohibido, 2026-12-10) + `url_tags` (regla 20, UTM), atribucion 7d_click,
presupuesto = el de Franco, `reglas-armado-campanas-meta` y `medios-de-pago-locales-por-pais`.
Verificar cada anuncio con `ads_get_creatives` (url_tags, pixel, estado). Registrar en
`registro-pruebas-meta-ads` con hipotesis y fecha de revision (regla 19).

## 6. Revision independiente (subagente F)
`compliance-checker` + `evaluar-landing` + hook de criterio. Cualquier falla vuelve a la etapa que la produjo.
Ningun [ROJO] se publica. Contadores o testimonios inventados = NO ENTREGABLE (regla 44, decisiones 10-31).

## 7. Verificacion por artefacto (reglas 9 y 41); recien aca se reporta
- URL de la landing abierta: titulo, precio y boton correctos; checkout en moneda local.
- Producto Impultienda activo. Campana y anuncios ACTIVE con presupuesto de Franco, url_tags y pixel.
- UTMIFLOW (Franco, 2026-11-24, OBLIGATORIO, TODA tienda): conectar UTMIFLOW y cargar la comision 5,2% con `node ~/herramientas/chrome-trabajo/utmiflow-conectar.js <subdominio>` (token en la variable de entorno UTMIFLOW_TOKEN, nunca en markdown; Chrome de trabajo, regla 69) y verificar con impultienda_campanas_utm: meta_ads.disponible=true, cuenta de su campana (TESTEOS GLOBAL / ESCALA Winners / ESCALA GLOBAL S/O). Sin eso la tienda no se da por lista. [[procedimiento-conectar-utmiflow-tienda-impultienda]]
- Una linea: `LANZADA <oferta> | landing <url> | campana <id> | presupuesto <USD/dia> | cuenta <nombre>`.
  Si algo quedo afuera: `PARCIAL <oferta> | falta <paso exacto>`.
- Se anota en `01-diario` y en `03-mocs/panel-ceo.md`.

## 8. Escala y apagado (sin tope diario; Franco fija el presupuesto)
- VIGENTE (D32-D34, D38; manda sobre D14/D15/D19): test = presupuesto de la ficha vigente (hoy 15 USD por campana); 2 dias enteros sin tocar; ventas y costo por venta antes que ROAS; nunca el dia en curso; APAGAR/ESCALAR: manda SOLO la regla 45 = encabezado de luca_bot.py (Franco 2026-11-26: ROAS 4d sostenido con 5+ ventas: 4-5,5 = 100 USD, 5,5-6,5 = 250, 6,5+ = 400 (Franco 2026-12-14); ROAS>=1,8 con 5+ ventas = +20%; 48 h despues ROAS<2,1 = mitad; ROAS>=2 con 5+ ventas en 3 dias = +20%; 2 dias entre subidas; apagar sin ventas a 48 h y 40 USD); senal de replica -> misma oferta traducida a otro mercado (D38). Detalle en [[decisiones-oferta-franco-2026-11-14]].
- APAGADO (Franco, 2026-11-14, D33 final): se apaga SI O SI a las 48 h de prendida si no hay ganancia; NO hay corte por perdida de ~15 USD ni apagado temprano D15 (derogados). Despues: si en los ultimos 3 dias cerrados NO hay ganancia, se apaga; si hay, se deja. ROAS estable >=2 en 4 dias -> se lleva a otros mercados y se escala 20% cada 4 dias, todo solo (OK dado). (escala: regla 45 / luca_bot.py).
- BIDCAP solo con 20+ ventas cuando el bot la iba a apagar por break even (regla 45, Franco 2026-12-14); ROAS 1,12-1,5 = CLAVADA a 10 USD.
- Regla 29 (break even) queda como medida de GANANCIA para la decision de los 3 dias cerrados (ROAS ~1,12 = equilibrio), no como corte temprano en la primera semana.
- Ventas se miden en Shopify/Impultienda, no en Meta (regla 30). Conciliacion diaria.
- LUCA (Franco, 2026-11-14, D30-D37, ver [[decisiones-oferta-franco-2026-11-14]]): MERCADO de lanzamiento = CPM bajo, Rumania n.1 (Franco 2026-11-26, reemplaza Italia: CPM real IT 31 USD vs 6 del benchmark; ganadora = un MERCADO con 8+ ventas Impultienda y ROAS real >=1,8, pesan mas las ventas (Franco 2026-12-14, ficha-regla-bot-escala); [[por-que-sabiduria-oculta-vende-barato-vs-ofertas-nuevas-2026-11-26]]) ([[cpm-paises-meta-donde-lanzar-2026-11-14]]); test 15 USD/dia por campana, 1-1-3 (CLAUDE.md), decision a los 2 dias enteros SIN tocar; mirar ventas y costo por venta del principal antes que ROAS; NUNCA analizar el dia en curso; APAGAR/ESCALAR: manda SOLO la regla 45 = encabezado de luca_bot.py (Franco 2026-11-26: ROAS>4 = x2 sin minimo de ventas; ROAS>=2 con 5+ ventas en 3 dias = +20%; 2 dias entre subidas; apagar sin ventas a 48 h y 40 USD); cumplida la senal, replicar (clonar-oferta) en la MISMA cuenta, mercados por ROAS historico de las 3 cuentas (Franco 2026-12-08; D38). Video: portada desde 0,0 s (D31).
- Cada cambio: `01-diario`, y si es prueba, `registro-pruebas-meta-ads`. Cada aprendizaje: `/aprende`.

## 9. Navegador de trabajo (si hace falta)
Una sola ventana del Chrome de trabajo (puerto 9333) con pestañas adentro; nunca dos ventanas ni
el Playwright aparte (no tiene la sesion de Shopify). Al terminar, cerrar SOLO las pestanas propias; nunca la ventana ni chrome.exe (regla 43).

## 10. Lotes
Maximo 5 ofertas en paralelo por corrida; una orquestacion por oferta. Cada oferta sale LANZADA o
PARCIAL con su linea. Ninguna queda a medias sin registrar.

## Checklist UI obligatorio (2026-11-17, leccion 2026-11-17-meta-anuncios-simples-nunca-flexibles)
- Antes de crear: ads_get_ig_accounts debe listar el IG de la pagina; si no, avisar que falta asignarlo a la cuenta.
- Cada anuncio: se crea con el JSON de `py -3 ~/herramientas/payload-meta.py` (mejoras IA en el anuncio: advantage_plus_creative_defaults OFF + features inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), 2026-12-05); creative inline con link y url_tags; SIN degrees_of_freedom_spec; start_time T00:00:00).
- Despues de cada ads_create_ad o update: `py -3 ~/herramientas/verificar-borrador-meta.py <ad_ids>` debe dar OK en todos Pasar siempre `--link-api AD=URL` por anuncio con el link leido de ads_get_creatives (el link en pantalla no se lee fiable, 2026-11-28). Al terminar, cerrar SOLO las pestanas propias del Chrome de trabajo (regla 43). (RETIRADO 2026-12-03, SEGURIDAD META: verificar con `py -3 ~/herramientas/payload-meta.py vivo --campana <id>` por API).

## MEJORAS DE INGENIERIA INVERSA (bebe IT, 2026-11-20) [[ingenieria-inversa-lanzamiento-sueno-bebe-it-2026-11-20]]
1. Un chat por etapa grande (oferta+portada / landing+postcompra / ebook / videos / Meta); cada chat arranca leyendo SOLO estado.md + ficha.
2. Fila de estado.md en el MISMO paso que cierra cada etapa (no de memoria).
3. Pre-vuelo prueba el conector Meta (ads_get_ad_accounts) y se repite antes de armar; 1 error "Tool definitions have changed" = pedir /mcp Reconnect enseguida, sin reintentos.
4. Descripcion (titulo + 2 lineas en el idioma) de cada bono/upsell en la ficha ANTES de impultienda_generar_ebook: la IA usa solo titulo+descripcion.
5. Agentes en segundo plano dejan su resumen de 4-6 lineas en _staging/<oferta>/; nunca leer el .output crudo.
6. Scripts de auditoria reutilizables van a ~/herramientas, no a _staging.
## MEJORAS DE INGENIERIA INVERSA (cortisol IT, 2026-11-21)
1. D Videos arranca SOLO con ebook APROBAR (paginas finales); mientras tanto el creador prepara guiones, ganchos y clips. [[2026-11-21-ebook-autochequeo-antes-del-auditor]]
2. Sellos por archivo (cada mp4), nunca por carpeta; copys y notas en otra carpeta. [[2026-11-21-sello-por-archivo-no-por-carpeta]]
3. Pixel: 0 eventos SERVER antes de trafico es normal; alcanza con token cargado y verificado en tracking (o 1 PageView de prueba).
4. Meta: payload completo en archivo antes de crear (pixel, 2 mejoras IA, copy >=700 chars, url_tags, sin catalogo), validado en seco; despues releer el id REAL devuelto. Borrador sin publicar = discard_draft_changes con token.
5. Esperas por evento: agentes en segundo plano avisan al terminar; no sondear con ScheduleWakeup; max 1 chequeo cada 10 min.
6. Descargas: `curl -L -o <ruta>` y verificar tamano > 0; nunca a stdout.

## MODO RELANZAR (Franco 2026-11-24; [[ingenieria-inversa-relanzamiento-fegato-it-2026-11-24]])
Para "volve a lanzar X / mejorala" de una oferta que ya corrio. Landing y libro NO se tocan salvo orden.
1. Diagnostico (3 llamadas, sin agentes): Meta por anuncio (maximum) + Impultienda listar_ventas + listar_productos. Ticket real / front = ratio (minimo 1,5x, CLAUDE.md).
2. Orquestador escribe antes de lanzar agentes: brief-franco.md (si falta, con la orden del dia) y precio vivo leido (no confiar en el que recuerda Franco).
3. En paralelo, un agente por pieza: postcompra-constructor (ticket) + UN creador-creativos POR VIDEO (no uno para todos).
4. Prompt de cada trabajador y auditor lleva: autorizaciones de Franco vigentes (ej. reuso de clips), "auditor hijo en primer plano, no cerrar con hijos vivos", "nunca rm", "jurado/congruencia/auditor despues del ULTIMO render (comparar mtime)", "autochequeo gancho palabra=plano y paginas 2-7 s antes del auditor", "reporte final <=10 lineas".
5. Un solo dueno por auditoria: el orquestador no lanza duplicados.
6. Meta: misma campana si hay ganador (ganador intacto, perdedores DELETED, nuevos en el mismo conjunto); start_time no se edita. meta-auditor lo lanza el orquestador.
7. Cierre: todo SIN VERIFICAR lo cierra el orquestador en el mismo turno (configurar_tracking sin datos; firecrawl mobile+location; ads_get_ad_entities). Recien ahi se le habla a Franco.
8. Notificaciones interinas de agentes: no contestar largo.

## Cierre de Meta: copy completo y vigia (Franco, 2026-11-24, regla dura)
Copy de anuncios literal con todos los emojis y detalles. Al publicar, 0 borradores y anuncios vivos = ficha; luego LANZAR EL VIGIA (ultimo paso de 'lanza X', 'clona X' y 'modela X', sin que Franco lo pida): al dejar la campana publicada y verificada, el orquestador lanza el agente `meta-vigia` EN SEGUNDO PLANO (Agent run_in_background; tambien dentro del trabajador hibrido) con id de campana, oferta, N de anuncios y copy origen; el vigia espera 15 min, mira y repite cada 15 min hasta todos activos/programados; rechazo = analiza y rehace solo. No es una tarea programada por hora. Nunca pedirle a Franco que espere la aprobacion. [[2026-11-24-tras-lanzar-agente-vigila-aprobacion-cada-15-min]]

- SUGERIR REPLICA (Franco, 2026-11-26): antes de proponer mercados, listar donde la oferta ya corre o corrio (3 cuentas nuevas + historial de CP CEREBRO/CP2); solo mercados nuevos. Oferta nueva en testeo = los 5 mercados de mejor rendimiento historico. Ver [[feedback-sugerir-escala-mirando-oferta-y-mercados]].

- Libros IA de Impultienda: collage por panel, verificar el 1ro antes del lote [[2026-11-26-ebook-impultienda-collage-por-panel-y-verificar-el-primero]]

## VEREDICTO FINAL A FRANCO (Franco, 2026-11-28, regla dura: clona, lanza y modela)
- El trabajador, al terminar TODAS las auditorias, escribe en estado.md UNA linea: `VEREDICTO-FINAL: LANZADA` (solo con 0 avisos resolubles; si no, NO LANZADA) o `VEREDICTO-FINAL: NO LANZADA | <errores en 1 linea c/u y quien corrige>`.
- El chat principal espera esa marca con `vigilar-trabajador.py <carpeta>` en segundo plano (retoma solo si el trabajador se cae) y le dice a Franco, literal: "Listo, oferta lanzada correctamente" + link; o "La oferta NO se lanzo, hay errores a corregir" + lista corta.
- Con errores: sin preguntar, el chat le manda la lista de errores a la MISMA sesion (`lanzar-trabajador.ps1 -Retomar`, con su memoria), que corrige con el agente que corresponde (tienda/videos/Meta), re-audita solo lo tocado y vuelve a escribir VEREDICTO-FINAL. Nada de releer todo (ahorro de tokens).
- PENDIENTES DE FRANCO (Franco 2026-12-09, "hace todo vos, te corresponde"): antes de escribirle "necesito esto de vos", cada pendiente se cruza con su regla y su via: token CAPI (regla 23), Stripe/Impul Pay, Clarity, Utmiflow, libros = los hace Claude (conector, API, script, trabajador). A Franco solo su login con contrasena, en UNA linea y despues de hacer todo lo demas. [[2026-12-09-lo-que-claude-puede-hacer-no-se-le-pide-a-franco]]

## CIERRE: NINGUNA CAMPANA EN PAUSA SIN DUENO (Franco, 2026-12-09, regla dura; caso Tablas JP/SK 08/12)
- Si al terminar una campana queda EN PAUSA por un bloqueo (login, tienda en MEJORAR, auditor): (a) resolverlo por otra via (conector MCP de Impultienda en vez de Chrome, Graph API, otro script); (b) si no se puede, anotarla en HOT.md y mandar Telegram (telegram.py) ESE dia con el motivo; (c) VEREDICTO-FINAL nunca LANZADA con una campana en pausa. El bot Luca avisa cada madrugada las campanas armadas en pausa sin gasto.

- RECHAZADO NUNCA SE BORRA SIN REEMPLAZO (Franco 2026-12-11, regla dura): 1 apelacion (de dia, Claude in Chrome) y si vuelve a rechazar, REEMPLAZO nuevo (otro video del mismo angulo e idioma, o el de otro mercado de la misma oferta con voz/subtitulos del idioma); el rechazado se borra SOLO con el reemplazo ya creado. Al copiar/clonar/renovar se copian TODOS los anuncios de la ficha (los rechazados se reemplazan, no se omiten). Nunca una campana con menos anuncios de los que debe (ficha; vieja contando rechazados; renovaciones 5). El reemplazo NUNCA reusa el video/creativo rechazado (ni en otro mercado): cambia el contenido que Meta objeto (politica de dinero/salud: promesa, cifras, palabras) o usa otro creativo ya aprobado; se hace el mismo dia, no 'apelar manana'. Resuelto = reemplazo aprobado en vivo verificado; antes, 'en revision'. [[2026-12-11-rechazado-se-reemplaza-no-se-borra]] [[feedback-rechazado-se-reemplaza-no-se-borra]]

- AGREGAR TODAS Y MONEDA UNICA (Franco, 2026-12-12): toda tienda de Impultienda (existentes y toda nueva, clon o modelada) lleva la fila 'Agregar todas' de order bumps PRENDIDA (si el conector no la trae: panel con manos.py en el Chrome de trabajo, regla 46). Congruencia total de moneda: principal, 5 bumps, upsells y downsells con precio FIJO en la moneda local de cada mercado (impultienda_precio_por_pais), para que el cliente pague todo en una sola moneda y nunca le cambie en la postcompra; se verifica con checkout real con IP del pais y captura mobile 360-414 px sin nada cortado antes de dar la tienda por lista. [[ficha-regla-postcompra]]

- PIXEL SIN ACCESO EN LA CUENTA (Franco 2026-12-14): antes de crear anuncios en cualquier cuenta, si Meta devuelve error 1815045 (cuenta sin acceso al pixel) se corre `py -3 ~/herramientas/compartir-pixel.py <pixel> <cuenta>` y se reintenta una vez (meta_ads.py lo hace solo); nunca se le pide a Franco compartir el pixel. [[ficha-regla-anuncios-meta]]

- INVESTIGAR A FONDO TODA IDEA (Franco 2026-12-18): antes de armar, investigar el problema del avatar en foros, Reddit, YouTube, TikTok y Biblioteca (tema y vecinos) hasta saber que vende y el angulo ganador, con fuente; ROJO no frena si Franco la quiere: oferta NUEVA con investigar-mercado + voz-cliente. [[ficha-regla-investigacion]]
