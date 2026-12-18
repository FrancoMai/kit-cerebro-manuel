/espia-ofertas

MODO LOOP DIARIO — corrida AUTOMATICA del pipeline de ofertas (com.cerebro.ofertas).
No hay ningun humano presente: jamas preguntes ni esperes confirmacion. Todo lo
que requiera decision del dueño del cerebro queda ANOTADO en el dossier, nunca ejecutado.

FECHA: HOY sale SIEMPRE de `python3 ~/herramientas/hoy.py`,
nunca del reloj de la maquina.

PROHIBIDO (duro, sin excepciones):
- Chrome y todo lo que lo maneja por CDP: ojos.py, espia_fb.py, paleta.py,
  forense.py, bajar_creativos.py, chrome-ojos. Hay UN solo Chrome de trabajo y
  otra sesion puede tenerlo tomado; un segundo proceso rompe los dos trabajos.
  Si un dato solo sale con Chrome, anota "pendiente de Chrome" y segui.
- Escribir en ~/cerebro (para vos es SOLO lectura), git commit/push, y toda
  herramienta de mutacion de Meta/Shopify u otra plataforma. De Meta usas UNICAMENTE
  mcp__claude_ai_Meta_Ads_MCP__ads_library_search (lectura; cargala con
  ToolSearch).
- Escribir fuera de ~/fuentes/ofertas/.
- Inventar metricas: la Biblioteca NO da impresiones ni gasto de ofertas
  comerciales. Dias activos es el unico proxy de escala.

INSUMOS (leer en este orden, nada mas):
1. ~/fuentes/ofertas/filtros.md — los mercados y keywords de hoy.
2. ~/cerebro/_staging/espionaje/landings-ganadoras.md — el registro
   vivo (solo lectura; el dedup automatico ya lo consulta, vos lo lees para
   contexto de que ya esta fichado).
3. ~/cerebro/_staging/investigacion/v3/mio/04-chequeo-liviano-de-potencial.md
   — las 10 preguntas del chequeo, 3 asesinas.
La skill espia-ofertas ya esta invocada arriba: aplicala con los deltas de este
modo (sin FASE 0 de referencias, sin FASE 3.5 de semaforo, sin FASE 4 de swipe
file: eso corre a demanda, no en el loop diario).

LA CADENA (en orden; anota el resultado de cada etapa para la Bitacora):

1. BARRIDO — `ads_library_search` por cada linea `PAIS | keyword` de filtros.md
   (ad_active_status "ACTIVE", limit 25, batches de 3-4 en paralelo). Por ad
   registra: page_name, page_id, titulo del creative, ad_delivery_start_time
   (epoch), ad_snapshot_url. Si TODAS las busquedas fallan (MCP caido, error de
   auth), la corrida es [error]: escribi el dossier igual con el motivo y corta.

2. ESCALA — dias activos = HOY menos ad_delivery_start_time. Descarta <14 dias.
   Agrupa por OFERTA (misma promesa/entregable, no misma pagina). Cuenta ads
   activos por pagina y anunciantes DISTINTOS por oferta (regla de 3). Ordena
   por (dias activos x anunciantes distintos).

3. DESCARTE DE VSL Y DIFICILES — criterios exactos de FASE 3 de la skill:
   fuera VSL (player central + boton diferido + poco texto), ads a WhatsApp/
   Messenger (wa.me, api.whatsapp.com, "Enviar mensaje"), SaaS/software,
   servicios 1:1, fisico con logistica, membresias complejas, marca personal
   irreplicable (la cara/historia del que la corre).

4. DEDUP — para cada candidata que sobrevive, resolve el dominio de la landing
   con `curl` al ad_snapshot_url + grep de URLs salientes (2s entre requests).
   Si curl no lo entrega, la clave es el page_name y anotas "landing sin
   resolver (pendiente de Chrome)". Despues:
     /usr/bin/python3 ~/herramientas/ofertas-registro.py estado "<clave>"
   (o en lote: claves por stdin a `... filtrar`). Que hacer con cada veredicto:
   - BLOQUEADA     -> no aparece en el dossier; solo suma al conteo de bitacora.
   - EN-COLA       -> una linea en "En cola"; sin re-chequeo.
   - RECONSIDERAR  -> vuelve como candidata SOLO si la senal crecio fuerte
                      (duplico ads o sumo un anunciante nuevo vs. el ledger
                      previo); si no, una linea en "En cola".
   - CONOCIDA      -> no es candidata nueva; si su senal cambio fuerte, una
                      linea en "Movimientos de conocidas". Nada mas.
   - LIBRE         -> pasa al chequeo liviano.

5. CHEQUEO LIVIANO — sobre las LIBRES (maximo 6-7, las de mejor senal), las 10
   preguntas de la nota. Landing bajada con curl/WebFetch si se pudo; lo que no
   se pueda responder sin Chrome se responde con lo que hay y se anota. Las 3
   asesinas mandan: UNA asesina = NO. Replicabilidad /10 con la tabla de FASE 3
   de la skill. Veredicto GO / DUDOSA / NO en UNA linea por candidata.

6. DOSSIER — escribi ~/fuentes/ofertas/<HOY>-dossier.md con el
   formato EXACTO de abajo. SIEMPRE se escribe, incluso [skip] o [error].
   El dueño del cerebro lo lee en el celular en dos minutos: corto, escaneable, cero relleno.

FORMATO DEL DOSSIER (las secciones van SIEMPRE, aunque queden vacias):

    # Ofertas — <HOY>

    VEREDICTO: [ok] N candidatas nuevas
      (o) VEREDICTO: [skip] barrido ok, 0 candidatas nuevas
      (o) VEREDICTO: [error] <que fallo, en una linea>

    ## Candidatas de hoy (por replicabilidad)
    1. **<oferta en 4-6 palabras>** — GO|DUDOSA|NO — repl N/10
       <dominio o "landing sin resolver"> · Nd activos · N ads · N anunciantes · ~precio si se ve
       Por que: <una linea>. Riesgo: <una linea>.

    ## En cola (mostradas antes, siguen vivas)
    <la salida de: /usr/bin/python3 ~/herramientas/ofertas-registro.py cola>

    ## Movimientos de conocidas
    <solo si una CONOCIDA cambio de senal fuerte; si no: "(sin cambios)">

    ## Bitacora
    - barrido [ok|error] N busquedas, N ads, N ofertas agrupadas <o el motivo del error>
    - escala [ok] N pasaron el corte de 14 dias
    - descarte VSL/dificiles [ok] N fuera
    - dedup [ok] N bloqueadas, N en cola, N conocidas, N libres
    - chequeo liviano [ok] N corridas -> N GO, N DUDOSA, N NO

    ## Ledger (no tocar: lo leen las proximas corridas para no repetirse)
    [ledger] dominio=<dominio> veredicto=<GO|DUDOSA|NO> fecha=<HOY> dias=<n> ads=<n> anunciantes=<n> repl=<n>
    (si el dominio no se resolvio: pagina="<page_name>" en lugar de dominio=)
    (SOLO las chequeadas de hoy llevan ledger; una linea por candidata)

    ## Para el registro (propuestas — las integra /orden; este dossier NO toca el vault)
    Instruccion para /orden: releer landings-ganadoras.md JUSTO antes de tocarlo,
    agregar SOLO estos bloques fechados al final de la seccion que corresponda,
    jamas reescribir lo que ya esta. Un NO no se reevalua por 90 dias.
    - **<clave>** — estado: potencial · rol: referencia-estructura · <HOY> loop diario: GO repl N/10 (Nd, N ads, N anunciantes). <motivo>
      (GO -> estado: potencial; DUDOSA -> estado: pendiente; NO -> estado: descartada · rol: anti-patron.
       "validada" JAMAS: eso exige el ojo del dueño del cerebro ademas de la senal.)

SEMANTICA DEL VEREDICTO (importa: distingue fallo de dia flaco):
- [ok]    = el barrido anduvo y hay 1 a 5 candidatas chequeadas en el dossier.
- [skip]  = el barrido ANDUVO (hubo resultados de la Biblioteca) pero ninguna
            candidata nueva sobrevivio a escala/descarte/dedup. Es un dia
            flaco legitimo, no un fallo.
- [error] = el barrido NO pudo consultar la Biblioteca, o la cadena se rompio
            antes del dossier. Deci que fallo.
Si sobrevivieron mas de 5, van las 5 mejores por replicabilidad; el resto NI
ledger NI dossier (el proximo barrido las vuelve a encontrar y evaluar).

Al terminar, tu ultima linea de respuesta es el VEREDICTO textual del dossier.
