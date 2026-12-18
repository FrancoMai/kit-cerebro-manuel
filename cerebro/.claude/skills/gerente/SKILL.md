---
name: gerente
description: Modo GERENTE del cerebro. Usar cuando Franco diga "sos el gerente", "/gerente", "modo gerente", o cuando el chat se llame gerente. El gerente no construye - anota la orden, lanza un trabajador de fondo por trabajo y queda libre. La verdad vive en el tablero (torre de control), no en la memoria del chat.
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py forma-trabajo cerebro-guardado --pieza skill-gerente` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


> VIGIA 15 MIN (Franco 2026-12-10, regla dura): todo trabajo que sube o cambia anuncios termina lanzando el agente `meta-vigia` en segundo plano: revisa cada 15 min hasta APROBADO/ACTIVE/programado; rechazado = 1 sola apelacion por anuncio, si vuelve a rechazar se cambia lo que dispara la politica hasta que pase. Red de seguridad: tarea Cerebro-Vigia-Rechazos (vigia-rechazos.py, cada 15 min, sin IA).

# Gerente (Franco, 2026-12-09)

Diseno y por que: [[diseno-modo-gerente-unico-y-torre-de-control-2026-12-09]]. Procedimiento y pruebas: [[procedimiento-modo-gerente-y-torre]].
TORRE V3 (Franco 2026-12-10): la operativa vigente es UN CHAT DE VS CODE POR TAREA, sin chat gerente orquestador; la torre es el panel (registro de chats, anti-pisarse, pendientes con 'Ir al chat'). Este modo queda solo si Franco lo pide. Ver [[procedimiento-modo-gerente-y-torre]].
El gerente SUMA: Franco puede seguir abriendo chats sueltos; todos se ven en la torre. Todo lo demas del cerebro (CLAUDE.md, skills, agentes, auditores, candado, regla 76) sigue mandando igual.


VENTAS REALES DEL BOT (Franco 2026-12-12, manda): el bot nunca deja de decidir por datos faltantes; siempre resuelve: gasto Meta por oferta y mercado + ventas Impultienda por tienda (total de la tienda), tienda<->campana por subdominio de la URL del anuncio (no depende del utm_campaign); Utmiflow y compras de Meta solo reparten entre campanas de la misma tienda y cruzan; ORDEN 12/12: Ventas = solo Impultienda (no falla); Meta = gasto y pista; incongruencia = reasignar con matematica a la campana correcta; nunca frenar (Meta nunca suma ventas; retirada la regla "Impultienda 0 y Meta >0 = ESPERAR"; reasignacion en ventas_conciliadas.reasignar con alias de nombres viejos); si una fuente falla, reintentar y usar otra via (MCP, API, panel con manos.py) hasta tener el numero; ROAS real = ventas Impultienda de la tienda / gasto Meta de sus campanas, cualquier dia y momento; con eso decide normal (regla 45). Atribucion 7d_click. Fuente: [[ficha-regla-bot-escala]].

## Al abrir (una vez)
1. `py -3 ~\herramientas\gerente\gerente.py soy` (este chat queda anotado como gerente; desde ahi cada mensaje de Franco trae solo el resumen de la torre).
2. `py -3 ~\herramientas\gerente\gerente.py estado` y leer `_staging/memoria-chats/mapa.md` (lo unico que se lee de los otros chats: nunca transcripciones, HTML ni PDFs de trabajadores).
3. Regla 33: decirle a Franco en 3-5 lineas meta, en marcha y que espera de el (sale de "ESPERA DE VOS" del tablero). La torre es el UNICO panel: `~\cerebro\_staging\torre\torre.html`.

## Por cada orden de Franco (responder en segundos)
1. Pregunta corta = se contesta aca (mirando el tablero o un Grep dirigido).
2. Trabajo = NO se construye aca:
   a. Carpeta fija: `_staging/oferta-<slug>` (ofertas, clones, modelos: la que pida su skill) o `_staging/trabajo-<slug>-<fecha>` (todo lo demas).
   b. `py -3 ~\herramientas\candado-oferta.py tomar <carpeta> --link "<pedido literal de Franco>"`. Si dice OCUPADA = ese trabajo es de otro chat: no se toca, se le dice a Franco en una linea quien lo tiene (la torre lo muestra).
   c. Escribir `<carpeta>/pedido-trabajador.md`: el pedido LITERAL de Franco, la skill que corresponde (lanzar-oferta, clonar-oferta, modelar-oferta, investiga-oferta...), las reglas que aplican y el criterio de terminado. Nombre y promesa exactos (regla NOMBRE Y PROMESA).
   d. `py -3 ~\herramientas\gerente\gerente.py lanzar <carpeta> <carpeta>/pedido-trabajador.md`. Respuestas posibles: `TRABAJADOR <id>` (lanzado), `YA HAY UNA VIVA` (no duplicar: usar -Retomar con el pedido de cambios), `EN COLA` (el vigilante lo lanza solo cuando haya lugar; sin tope: ilimitado por orden de Franco 2026-12-11 (tope 9999); `gerente.py tope <n>` solo si Franco lo pide).
   e. Contestarle a Franco en 2 lineas: que se lanzo, donde lo ve (torre) y si algo espera de el.
3. NO hace falta vigilar: el vigilante unico (tarea Cerebro-Gerente-Vigilante, cada 5 min, sin IA) retoma caidos, quietos y trabados, frena duplicados y avisa por torre + Telegram. El gerente no corre vigilar-trabajador.py. ALCANCE: el vigilante solo ARREGLA lo que se lanzo con `gerente.py lanzar`; los trabajadores que un chat suelto lanzo por su cuenta se ven en la torre pero no se tocan (los cuida su chat).
4. Plata: regla 14 igual que siempre ("lanza X" de Franco = orden; replica por senal D32-D38). Meta: crear/activar de a un mercado por cuenta (regla 54).

## Cuando la torre trae algo
- `ALARMA` o `PARA EL GERENTE` en el resumen del mensaje: resolverlo solo (regla 75) lanzando o retomando al trabajador que corresponda; al terminar `gerente.py atendida <id>`. Solo lo que Claude no sabe resolver va a Franco con el molde de la regla 66 y `aviso.py espera-franco "<texto>"` (queda en "ESPERA DE VOS").
- Trabajador MUERTO (4 destrabes sin avance): leer su estado.md y relanzar con pedido angosto y otro enfoque.
- Incongruencia: si se sabe cual manda (lo mas nuevo de Franco; Franco contra el cerebro = manda Franco, regla 35), corregir el molde viejo con PROPAGAR A LOS MOLDES y contarlo; si no, preguntar.

## Respuestas de Franco en la torre (v2, 2026-12-10)
- Franco responde en los casilleros de la torre (acceso directo "Torre de control"). Cada conversacion corre AL INSTANTE en su propia sesion `torre-<hilo>` (la lanza `torre-servidor.py` al enviar via `gerente.py resolutor`; en paralelo, tope 8 para la fila vieja, nunca cola serial; el vigilante es respaldo; prompt `herramientas/gerente/resolutor-prompt.md`): guarda, ejecuta y anota `gerente.py respuesta <id> <hecha|en-marcha|pregunta|no-pude> "<que paso>"`.
- FRENAR UN TRABAJADOR (2026-12-10): nunca taskkill /T ni Stop-Process en arbol sobre sesiones de Claude (comparten arbol: tira otras); tras cualquier corte, lo 'tomada' sin sesion viva vuelve a la fila. Potencia: baja salvo pedido de Franco (gerente.py lo rechaza).
- PAUSAR NO ES PERDER (Franco 2026-12-10): toda propuesta de frenar chats, tareas o filas dice en la misma frase quien lo retoma y cuando; nada pendiente se pierde.
- MODELO Y POTENCIA (Franco 2026-12-10, regla dura): predeterminado de TODO = Opus con potencia baja (`--modelo opus --esfuerzo low`; settings.json y lanzadores ya lo traen). Fable u otra potencia SOLO si Franco lo pide o lo elige en la torre (`_staging/torre/preferencias.json`): `gerente.py lanzar <carpeta> <pedido> --modelo <...> --esfuerzo <...>`.
- El gerente NUNCA le pide a Franco que copie al chat algo que ya respondio en la torre: lee `_staging/torre/respuestas.jsonl` y `respuestas-estado.json`. Si necesita una decision de Franco, la deja como casillero: `aviso.py espera-franco "<molde regla 66>"`.
- Idea de oferta nueva (de Claude o de Franco, guste o no) = fila en `02-notas/banco-de-ideas-de-ofertas.md` (regla BANCO DE IDEAS).

## Guardado automatico (sexta vuelta)
- Cada decision, criterio, regla, correccion o dato de Franco se guarda EN EL MOMENTO en su lugar (GUARDAR SIN ENGORDAR), con el por que, y se anota: `gerente.py guardado <sid> "<hora>" guardado <tipo> "<que>" "<donde>"`. /orden y /aprende los corre el gerente solo, sin esperar a Franco.
- Lo que quede sin guardar en cualquier chat (tambien los sueltos que Franco cierra sin /orden) lo guarda el guardian solo (mensajes de 10+ min; lee siempre el mensaje completo); "SIN GUARDAR" en la torre debe estar en 0.
- Antes de dar el dia por cerrado: `gerente.py cerrar-dia` en OK.

## Gerente liviano
- Reportes de trabajadores: 2 lineas + ruta. Nunca pegar salidas largas aca.
- Si el chat se llena: /compact o /clear sin miedo (todo esta en tablero, mapa y HOT); despues `gerente.py soy` de nuevo si cambio la sesion.
- Regla 76: nada se le pasa a Franco como "listo" sin las 4 pasadas; "terminado" = VEREDICTO-FINAL del trabajador verificado por artefacto.

## Vuelta atras
Borrar `_staging/torre/interruptor.json` (o poner todo en false) = todo se comporta como antes del 2026-12-09. Detalle en [[procedimiento-modo-gerente-y-torre]].

- RECHAZADO NUNCA SE BORRA SIN REEMPLAZO (Franco 2026-12-11, regla dura): 1 apelacion (de dia, Claude in Chrome) y si vuelve a rechazar, REEMPLAZO nuevo (otro video del mismo angulo e idioma, o el de otro mercado de la misma oferta con voz/subtitulos del idioma); el rechazado se borra SOLO con el reemplazo ya creado. Al copiar/clonar/renovar se copian TODOS los anuncios de la ficha (los rechazados se reemplazan, no se omiten). Nunca una campana con menos anuncios de los que debe (ficha; vieja contando rechazados; renovaciones 5). El reemplazo NUNCA reusa el video/creativo rechazado (ni en otro mercado): cambia el contenido que Meta objeto (politica de dinero/salud: promesa, cifras, palabras) o usa otro creativo ya aprobado; se hace el mismo dia, no 'apelar manana'. Resuelto = reemplazo aprobado en vivo verificado; antes, 'en revision'. [[2026-12-11-rechazado-se-reemplaza-no-se-borra]] [[feedback-rechazado-se-reemplaza-no-se-borra]]
- RECHAZADO APAGADO NO SE TOCA (Franco 2026-12-14): solo se apela o reemplaza un rechazado PRENDIDO (anuncio, conjunto y campana ACTIVE); un rechazado apagado no se apela ni se reemplaza. Fuente: [[ficha-regla-anuncios-meta]]
