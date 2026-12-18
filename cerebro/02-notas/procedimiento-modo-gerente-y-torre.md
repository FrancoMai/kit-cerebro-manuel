---
type: procedimiento
created: 2026-12-09
tags: [cerebro-ia]
status: vigente
moc: moc-cerebro-ia
source: "yo, sesion 2026-12-09 (construccion pedida por Franco segun el diseno de 6 vueltas)"
aliases: ["Modo gerente y torre de control: como funciona y como se prueba"]
---

# Procedimiento: modo GERENTE y torre de control

## Punto clave
Un chat (el gerente) recibe las ordenes, lanza un trabajador de fondo por trabajo y queda libre. Un vigilante sin IA corre cada 5 minutos: retoma lo caido, frena duplicados, avisa por torre y Telegram y hace guardar en el cerebro lo que Franco dijo en cualquier chat. Todo se ve en UNA pagina: `_staging/torre/torre.html`. Se suma a lo que ya habia; los chats sueltos siguen andando igual. Diseno y por que: [[diseno-modo-gerente-unico-y-torre-de-control-2026-12-09]].

## Como lo usa Franco
1. Abre la torre con doble clic: `~\cerebro\_staging\torre\torre.html` (se actualiza sola cada 60 s; si el vigilante se cae, aparece un cartel rojo).
2. Le habla al chat gerente ("sos el gerente" o /gerente). Cada mensaje suyo ya le trae al gerente el resumen de la torre.
3. Lo que espera de el esta arriba de todo ("Espera de vos"). Lo demas se resuelve solo.

## Torre v3: un chat de VS Code por tarea (Franco, 2026-12-10)
NO hay chat gerente orquestador: cada tarea = su propio chat de VS Code; la torre es el PANEL en vivo (127.0.0.1:8787).
- Registro automatico: `.claude/settings.json` del cerebro corre `gerente/hook-chats.py inicio|orden|fin` (SessionStart, UserPromptSubmit, Stop; ~0,1 s, sin red ni IA). Escribe `_staging/torre/chats.json` por session_id: titulo (1ra orden), objetos (oferta-*, tienda, campana, candado), ultima actividad, estado. Trabajadores de fondo no se anotan.
- Anti-pisarse: si otro chat vivo (<2 h) declaro el mismo objeto, el chat recibe "OJO: el chat X ya trabaja Y; no lo toques sin confirmar".
- Pendientes: al cerrar un turno que le pide algo a Franco, el hook Stop le pide al chat `py -3 ~\herramientas\gerente\pendiente.py alta --sid <id> --que .. --donde .. --franco .. --recomendacion ..` -> `pendientes-chats.json`. Se cierra solo con `pendiente.py cerrar --sid <id>` cuando el chat lo resuelve (nunca boton "ya lo hice"; nada se borra).
- Botones: "Ir al chat" = `vscode://anthropic.claude-code/open?session=<id>&prompt=<recomendacion>` (doc oficial: pre-llena, no envia; el session_id del hook es el mismo nombre del .jsonl que VS Code reanuda). La primera vez VS Code pregunta "Allow ... to open this URI?": tildar "Do not ask me again". "Hacelo vos" lanza trabajador. Se quitaron "Ya lo hice" y "Dale con tu recomendacion".
- Arriba: ganadoras de las ultimas 10, ganancia del mes vs 100k, ROAS real del mes, campanas activas (de ofertas.json, sin IA). Luego "Te necesitan", "Chats abiertos", el resto.
- Seccion "Claude" -> "Nueva tarea": caja con mic y capturas; "Abrir en VS Code" abre un chat nuevo con el texto precargado. Conversaciones viejas en solo lectura; la fila vieja la siguen terminando vigilante + resolutor (no apagarlos hasta fila 0).
- Refresco: tablero.py lo rearma el vigilante cada 5 min (cero tokens); la pagina recarga cada 60 s. Respaldos *.bak-2026-12-10d. Trabajo: _staging/torre-panel-v3-2026-12-10.
## Piezas y donde viven
Lo que se ejecuta vive en `~\herramientas\gerente\`; los datos, dentro del cerebro.
- `comun.py`: rutas, interruptor, limpieza de secretos, Telegram, quien es trabajador (sesion de una carpeta con candado) y quien es tarea de madrugada.
- `memoria-extraer.py`, `memoria-lotes.py`, `memoria-mapa.py`: memoria de todos los chats -> `_staging/memoria-chats/` (extraido/, indice.json, fichas.json, mapa.md). El vigilante la actualiza sola en cada vuelta (solo lo que cambio).
- `tablero.py`: arma `_staging/torre/tablero.json` y `tablero.js` (lo que muestra la torre). `--ver` da el resumen en texto.
- `vigilante.py` (tarea de Windows `Cerebro-Gerente-Vigilante`, cada 5 min y al iniciar sesion): detecta y arregla (ver abajo).
- `gerente.py`: `soy`, `estado`, `lanzar <carpeta> <pedido>`, `cola`, `tope <n>`, `siguiente`, `guardian`, `guardado`, `atendida`, `cerrar-dia`.
- `aviso.py <info|problema|espera-franco|terminado|para-gerente|resolver> "<texto>" --carpeta <c>`: lo usan los trabajadores para hablarle a la torre.
- `hook-registro-orden.py` (UserPromptSubmit): anota cada mensaje de Franco en `ordenes.jsonl`; al gerente le imprime el resumen de la torre.
- `hook-reglas-protegidas.py` (PreToolUse): un trabajador de fondo no toca CLAUDE.md, MEMORY, 04-lecciones, MOCs, HOT ni git (propone en `_staging/aprendiz-propuestas/`); los chats guardan reglas de a uno (candado de 3 minutos).
- `guardian-prompt.md`: procedimiento del guardian de guardado.
- Skill: `.claude/skills/gerente/SKILL.md`.
- Tocados con respaldo: `~/.claude/settings.json` (`.bak-2026-12-09-antes-gerente`) y `~/herramientas/lanzar-trabajador.ps1` (`.bak-2026-12-09-antes-gerente`, bloque SIN DUPLICADOS).

## Interruptor (`_staging/torre/interruptor.json`)
Cada pieza se prende sola: `registro`, `vigilante_avisa`, `vigilante_actua`, `bloqueo_trabajadores`, `sin_duplicados`, `cola`, `guardado_auto`, `telegram`. Clave opcional `"solo": "<texto>"`: el vigilante mira y actua unicamente en las carpetas que contengan ese texto (para pruebas).
ALCANCE (clave `"alcance"`, por defecto `"gerente"`): el vigilante solo ARREGLA (retoma, frena) los trabajos que lanzo `gerente.py lanzar` (lista en `lanzados.jsonl`). Los trabajadores que un chat suelto lanzo por su cuenta se ven en la torre, pero no se tocan ni disparan Telegram: los cuida su chat. `"todos"` = arregla todo (no usar mientras haya trabajos viejos a medias con ordenes delicadas).
VUELTA ATRAS: poner todo en false (o retirar el archivo) = todo se comporta como antes del 2026-12-09. Para sacar tambien los hooks: volver al respaldo de settings.json. La tarea se frena con `Disable-ScheduledTask Cerebro-Gerente-Vigilante`.

## Que detecta el vigilante y que hace
| Falla | Como la ve | Que hace solo |
|---|---|---|
| Trabajador caido | carpeta sin VEREDICTO-FINAL y sesion que no corre | la retoma con su memoria, a nombre del chat dueno del candado |
| Trabajador quieto | 8 min sin trabajar (o esperando un permiso) | lo frena y lo retoma con su ultima pantalla |
| Trabajador trabado | 45 min ocupado sin cambiar ningun archivo | lo retoma con la orden de cambiar de enfoque |
| 4 destrabes sin avance | contador por carpeta | alarma "muerto": pasa al gerente |
| Duplicado | 2 sesiones vivas con el mismo nombre | frena las sobrantes |
| Orden sin dueno | mensaje de Franco sin respuesta 15 min y chat cerrado o quieto | la pasa al gerente (para-gerente.json) |
| Trabajador tocando reglas | el hook lo frena y lo anota | alarma (una por trabajador) |
| Dos chats en la misma tienda | misma tienda en dos DUENO.txt | alarma |
| Campana en cuenta equivocada | act_ distinto de TESTEOS GLOBAL / ESCALA Winners / ESCALA GLOBAL S/O en estado.md (Franco 2026-12-18; CP CEREBRO y CP2 deshabilitadas) | alarma |
| Sin guardar | mensaje de Franco de 10+ min sin guardado posterior | lanza el guardian (cada 10 min como mucho); alarma si pasa de 2 h |
| Cola | mas trabajos que el tope (ilimitado desde 2026-12-11, Franco: tope 9999) | lanza el siguiente cuando hay lugar |
| Vigilante caido | tablero con mas de 15 min | cartel rojo en la torre |
Alarma nueva = Telegram una sola vez + torre. Cuando la condicion desaparece pasa a "El vigilante resolvio solo hoy". No actua sobre trabajos que un chat ya vigila con vigilar-trabajador.py.

## Guardado automatico (sexta vuelta)
El guardian es una sesion de fondo (`guardian-guardado`) que lee `_staging/torre/sin-guardar.json`, abre el mensaje COMPLETO de Franco, lo clasifica (regla, correccion, criterio, dato o nada) y lo guarda segun GUARDAR SIN ENGORDAR; anota cada mensaje con `gerente.py guardado` y commitea solo lo suyo (`guardado-auto: ...`). Informe: `_staging/torre/guardian-ultimo.md`. La torre lo muestra en "Aprendido hoy".

## Memoria de los chats: cuanto confiar
981 sesiones indexadas; 334 chats con ficha. Muestra de 10 fichas comparadas con su chat (2026-12-09): 0 infieles, 4 fieles, 6 fieles con detalles. Sirven para ubicarse y encontrar pendientes; una DECISION de Franco se cruza con CLAUDE.md o con el chat antes de aplicarla (7 de 20 decisiones tenian matices). Informe: `_staging/memoria-chats/auditoria-muestra-10.md`.

## Registro de pruebas (2026-12-09, todas provocadas a proposito)
| Prueba | Como se provoco | Resultado |
|---|---|---|
| Torre | abrir por doble clic; celular 390 px; frenar el vigilante | abre, se actualiza cada 20 s, sin desbordes, cartel rojo a los 15 min |
| Mensaje trabajador -> chat de VS Code | sesion de fondo con SendMessage | llega (verificado en vivo); respaldo: avisos.jsonl |
| Orden sin dueno | orden anotada y chat cerrado | alarma + Telegram, pasa al gerente, `atendida` la cierra |
| Dos chats en la misma tienda | 2 carpetas con la misma tienda | alarma + Telegram, se cierra al corregir |
| Cuenta equivocada | estado.md con otra act_ | alarma + Telegram |
| Trabajador tocando reglas | trabajador real escribiendo en 04-lecciones | frenado; dejo propuesta en aprendiz-propuestas; alarma |
| Caido | `claude stop` a un trabajador sin veredicto | retomado solo; termino con veredicto |
| Quieto | trabajador que termina su turno sin veredicto | frenado y retomado; termino |
| Trabado | trabajador ocupado sin escribir | retomado con "cambia de enfoque"; termino |
| Duplicado | segunda sesion con el mismo nombre | la sobrante frenada; `lanzar` responde YA HAY UNA VIVA |
| Cola y tope | tope 1 y dos pedidos | EN COLA; el vigilante lo lanzo solo al liberarse el lugar |
| Guardado automatico | 18 mensajes reales de Franco sin guardar en chats sueltos | 5 guardados (1 regla, 2 correcciones, 1 criterio, 1 dato) y 13 sin nada que guardar; commit local en 5 minutos |

Errores que las pruebas encontraron y quedaron corregidos:
- El vigilante retomaba sin identidad de dueno y el trabajador nuevo no quedaba anotado en el candado: ahora retoma a nombre del chat dueno.
- El bloqueo de reglas tomaba a las tareas de madrugada por trabajadores (las hubiera frenado al guardar): ahora solo cuenta la sesion de una carpeta con candado.
- En modo solo-aviso el contador de destrabes subia sin haber actuado: ahora cuenta solo si actuo.
- El texto cortado de un mensaje podia cambiarle el sentido: el guardian lee siempre el mensaje completo.

## Prueba real (fase 5, 2026-12-09)
Clon "Biblia Etiope de 88 libros" Rumania -> Brasil pedido SOLO por el circuito del gerente (candado -> pedido-trabajador.md -> `gerente.py lanzar`), carpeta `_staging/oferta-biblia-etiope-br`.
- Resultado: VEREDICTO-FINAL LANZADA en 2 h 10 min (21:05 -> 23:15). Tienda, Impul Pay, pixel con token, Clarity, Utmiflow, libro principal y 19 extras en portugues, 3 videos, campana en CP CEREBRO a 15 USD/dia con inicio 10/12 00:00. Verificado por artefacto aparte: landing vista como visitante de Brasil (R$ 104,90), payload-meta.py vivo en VERDE y vigia con los 3 anuncios ACTIVE.
- Calidad: los mismos auditores (clon-auditor y meta-auditor) dieron APROBAR en la vuelta 2 (1 correccion chica cada uno en la vuelta 1).
- Vigilante: no tuvo que intervenir (0 caidas, 0 quietos). El gerente no vigilo: solo miro el estado 5 veces.
- Tokens (medir-tokens.py, numero "peso"): trabajador 34,0 M. Clones anteriores comparables: 16-27 M. O sea, NO gasto menos: gasto mas (este clon fue mas pesado: tienda creada de cero porque duplicar fallo, libro de 7.486 paginas traducido, 19 libros extra). El chat gerente gasto 0,6 M contra 0,2-0,4 M de un chat dueno del modo viejo, porque este chat estaba muy cargado (un gerente liviano gasta menos).
- Conclusion honesta: el modo gerente dio orden, cero vigilancia manual, guardado automatico y un tiempo corto, pero el ahorro de tokens NO quedo demostrado: el gasto grande esta en el trabajador, y eso el gerente no lo cambia. Para bajarlo hay que mirar el trabajador (modelo y esfuerzo por tarea, menos texto de salida).
- Pendientes que dejo el trabajador (avisos, no frenan): contar borradores en el Administrador de dia (regla SEGURIDAD META), ver el precio en R$ de la postcompra como visitante, alargar el bump "Guia de leitura em 40 dias" (19 paginas contra ~60 del original), Drive lleno (el libro principal no tiene copia en Drive).

## Criterio de terminado de un trabajo pedido al gerente
VEREDICTO-FINAL en el estado.md de su carpeta, verificado por artefacto (regla 9), con los mismos auditores de siempre en APROBAR. Nada se le pasa a Franco como "listo" sin las 4 pasadas (regla 76).

## Mantenimiento
- Cambiar un umbral: constantes al tope de `vigilante.py` (QUIETO, TRABADO, MAX_DESTRABES) y `tablero.py`.
- Registro de lo que hizo el vigilante: `_staging/torre/vigilante.log.jsonl`. Telegram enviados: `telegram-enviados.jsonl`.
- Rehacer el mapa de temas: `memoria-lotes.py armar` -> fichas con subagentes -> `memoria-mapa.py juntar`.

## Torre v2 (2026-12-10): responder en el casillero, ofertas, ideas, prioridad

Pedido de Franco del 2026-12-10 ([[vision-franco-maquina-10-de-10-2026-12-10]]). Que cambio:

- **Como se abre:** acceso directo "Torre de control" en el escritorio (corre `herramientas/gerente/torre-abrir.pyw`: levanta `torre-servidor.py` en `http://127.0.0.1:8787` si no esta y abre la torre). El vigilante lo mantiene vivo en cada vuelta. Con doble clic en `torre.html` sigue abriendo, pero en modo solo lectura (sin casilleros).
- **Responder en el casillero:** cada "espera de vos", incongruencia, pendiente, idea, oferta y propuesta de mejora tiene su caja; ademas el boton "Escribirle a Claude" (orden o idea libre). Queda en `_staging/torre/respuestas.jsonl`. Al enviar, el servidor lanza AL INSTANTE una sesion propia por conversacion (`gerente.py resolutor` -> `torre-<hilo>`, en paralelo como los chats de VS Code, prompt `resolutor-prompt.md`; tope 8 para la fila vieja, lo nuevo de Franco arranca siempre; el vigilante es respaldo; Franco 2026-12-10). Cada sesion: guarda la decision en el cerebro, la ejecuta (lo chico directo; lo grande como trabajador con `gerente.py lanzar`) y anota el resultado con `gerente.py respuesta <id> <hecha|en-marcha|pregunta|no-pude> "<que paso>"`, que la torre muestra debajo. Una respuesta "tomada" 45+ min vuelve a la fila; 90+ min sin procesar = alarma. Pieza del interruptor: `respuestas_torre`. Cierra con /aprende y /orden completos. Casillero: dictado en vivo (mic a la derecha), capturas (Ctrl+V) y vocabulario que aprende (`_staging/torre/vocabulario.json`).
- **Seguridad del servidor:** solo escucha en 127.0.0.1; los envios exigen el encabezado `X-Torre` y origen local (probado: sin encabezado y con origen ajeno responde 403); solo sirve archivos de `_staging/torre`.
- **Ofertas:** `ofertas_datos.py` (sin IA, solo lectura de Meta + `logs/impul-ventas.json`) arma `ofertas.json`: por oferta y mercado gasto, ventas, ROAS real, tendencia, etapa (escalada = activa en 5+ mercados; testeando; apagada) y sugerencias por regla (renovar por desgaste, clonar la ganadora en mercados no usados, senal = 2 mercados mas). El vigilante lo refresca cada 3 h. Nombres raros de campana: `ofertas-alias.json`. Limite: solo ve CP CEREBRO y CP CEREBRO 2 (noviembre en la cuenta francia no esta); ventas reales de Impultienda desde 2026-12-02, antes las de Meta.
- **Ideas:** la torre lee la tabla de [[banco-de-ideas-de-ofertas]] (la nota es la fuente).
- **Prioridad de pendientes** (`tablero.py`, funcion `prioridad`): 1 frena ventas hoy, 2 hace ganar mas, 3 evita errores, 4 orden; se puede forzar por casillero en `prioridades.json`.
- **Mejoras:** incongruencias de la memoria + `mejoras.json` (propuestas con su dato).
- **Meta n.1 en pantalla:** acierto de las ultimas 10 ofertas probadas y ganancia del mes contra 100k.
- **Probado 2026-12-10:** respuesta de prueba escrita en la torre 08:00 -> resolutor lanzado solo por el vigilante (modelo viejo, reemplazado 2026-12-10 por una sesion por conversacion) -> "hecha" 08:02, visible en la torre. Vistas revisadas en 1440 px y 390 px (sin desborde).
- **Vuelta atras:** `"respuestas_torre": false` en `interruptor.json`; la torre anterior queda en `_staging/torre/_torre-v1-2026-12-09.html` y los scripts en `*.bak-2026-12-10`.

## Modelo y potencia, respaldo de las cuentas y fila de pendientes (2026-12-10, 08:30)

- **Modelo y potencia a eleccion de Franco:** arriba a la derecha de la torre ("Claude usa ...") se elige con que modelo (Fable, Opus, Sonnet, Haiku) y que potencia (baja a maxima) se hace lo que Franco manda desde la torre; en Sistema, el modelo de los trabajadores de ofertas. Queda en `_staging/torre/preferencias.json`. Cada respuesta guarda su modelo; `gerente.py resolutor` arma `respuestas-lote.json` (las 6 mas viejas con el mismo modelo y potencia) y lanza la sesion con `--model` y `--effort`; `gerente.py lanzar ... --modelo X --esfuerzo Y` y `lanzar-trabajador.ps1 -Modelo -Esfuerzo` lo pasan al trabajador. Antes los trabajadores no indicaban modelo y heredaban Fable (medido: clon de Brasil 34 M).
- **Pausa:** boton "Pausar" arriba (apaga la pieza `respuestas_torre`): Claude no toma nada nuevo de la fila hasta "Reanudar".
- **Respaldo de las cuentas publicitarias** (por que, Franco 2026-12-10: "si el dia de manana nos bajan todo el negocio, que igual sepas todo y tengas todo aunque no puedas acceder a nada"; lo que Meta ya no muestra se busca primero en el cerebro): `herramientas/gerente/respaldo_cp.py` (sin IA, solo lectura) copia a `_adjuntos/respaldo-cp/<cuenta>/` campanas, conjuntos con segmentacion, anuncios, creativos (textos, links, url_tags), pixeles, numeros por anuncio y por dia, numeros por pais y el registro de cambios de francia, CP CEREBRO y CP CEREBRO 2. El vigilante lo lanza una vez por dia despues de las 02:45; lo que Meta ya no devuelve se conserva marcado `ya_no_esta_desde`; 36 h sin copia = alarma. Primera copia completa: 2026-12-10. Falta: copia de Impultienda (tiendas, productos, landings) que necesita el conector.
- **Cuenta francia:** esta dada de baja pero se lee por su id (el listado de cuentas no la muestra): sumada a `ofertas_datos.py` como apagada. Con ella: 34 ofertas, 218 campanas, acierto historico 3 de 26.
- **Fila del 2026-12-10 (orden de Franco: resolver todo lo que no lo necesita, gastando poco):** 59 respuestas puestas por el gerente: 25 incongruencias y 1 mejora con Sonnet, 30 pendientes y el trabajador trabado con Opus; 3 cerradas en el momento. Se procesan de a 6, una sesion por vez.

## Opus bajo por defecto y respaldo de Impultienda (2026-12-10, 08:45)

- **Predeterminado de todo = Opus con potencia baja (Franco, regla dura):** `~/.claude/settings.json` con `model: opus` y `env.CLAUDE_CODE_EFFORT_LEVEL: low` (vale para chats nuevos y tareas de madrugada; copia anterior en `settings.json.bak-2026-12-10-modelo`); `lanzar-trabajador.ps1`, `gerente.py` (resolutor y guardian) y la torre arrancan en opus/low. Fable solo si Franco lo elige (selector de la torre, o `/model fable` en un chat). Agentes (Franco, torre 2026-12-10): los 12 que estaban en Sonnet (auditores, clon-*, meta-armador, meta-vigia) pasan a `model: opus` + `effort: low`: un error de auditor cuesta plata real y Opus bajo gasta parecido; solo auditor-cerebro sigue en Haiku (conteo mecanico).
- **Sesiones colgadas:** 7 trabajadores viejos figuraban "bloqueados" pero ya tenian veredicto final; se frenaron (ocupaban lugar del tope de 6). Ninguno estaba gastando.
- **Respaldo de Impultienda:** `respaldo_impul.py` (sin IA) saca las tiendas de los links de los anuncios y de las carpetas de ofertas, baja la landing publica y la guarda en `_adjuntos/respaldo-impultienda/<tienda>/landing.html.gz`; version nueva solo si cambio (hasta 4 viejas). Corre pegado al respaldo de las cuentas. Lo no publico: ver abajo `respaldo_impul_conector.py`.
- **Respaldo de Impultienda por conector** (hecho 2026-12-10, torre r-5c5dac9799): `herramientas/gerente/respaldo_impul_conector.py` copia lo NO publico (productos, markets, embudos, checkout, postcompra con su HTML, recursos) a `_adjuntos/respaldo-impultienda/conector/<subdominio>/*.json.gz`, solo si cambio. Metodo de `impul_ventas_v2.py`: Opus bajo SOLO llama herramientas de lectura y el programa lee el resultado crudo (y los resultados grandes que Claude Code deja en archivo).
- Elige: tiendas con gasto en Meta en 14 dias (sale de `_adjuntos/respaldo-cp`, porque `ofertas.json` no trae la tienda) + las nunca copiadas, tope 12 por corrida, de a 6 por sesion; reintenta 1 vez. Estado en `conector/indice.json` y `conector/ultimo.json`.
- Lo lanza el vigilante los domingos desde 03:50 AR (si se perdio, el lunes). Probado 2026-12-10 con 2 tiendas (CZ carpeta y Biblia Etiope BR): 15 archivos cada una, 0,04 MB. Prueba a mano: `--solo sub1,sub2`.
- **Lugar en disco:** el respaldo de las cuentas se guarda comprimido (`.json.gz`); los archivos se pisan, no se acumulan por dia.

## Conversaciones con Claude y enlace al cerebro (2026-12-10, 09:15)
- Pedido de Franco (2026-12-10): la torre siempre enlazada a la carpeta cerebro y a Obsidian, y una seccion donde ver que paso con cada mensaje que le escribe a Claude.
- Seccion "Claude" de la torre: cada mensaje abre su conversacion (lista a la izquierda, burbujas a la derecha, estado En fila / Trabajando / En marcha / Hecho / Te pregunta / No se pudo). Se puede seguir la misma conversacion: el mensaje nuevo lleva `hilo` y el resolutor recibe `hilo_previo` (solo ese hilo, para ahorrar tokens). Tambien aparecen las respuestas dadas en casilleros.
- Enlace sin IA: `torre-servidor.py` escribe cada mensaje de Franco en `01-diario/<hoy>.md` al instante ("(Franco, torre de control, r-...)") y `gerente.py respuesta` escribe el resultado ("(Claude, torre de control, r-...)"). `tablero.py` (enlace_cerebro) verifica que cada mensaje del dia este en el diario y lo repone solo si falta; la torre lo muestra en verde o rojo. Datos largos tipo clave se tachan (regla 6).
- Los mensajes que Franco escribe en la torre nunca esperan en fila: arrancan siempre al instante en su sesion, aunque haya 8 trabajando (2026-12-10).
- Probado 2026-12-10: mensaje de prueba r-dd4d14e4ce llego al diario, se vio en la torre y, borrada la linea a proposito, el tablero la repuso.


## Propuesta hibrida VS Code + torre (Franco, 2026-12-10)
- DECIDIDO (Franco, 2026-12-10 11:38): un chat por tarea en VS Code + torre como panel; pendientes breves con todo el contexto (donde quedo, que hace Franco), boton "Ir al chat" con la recomendacion pre-escrita, actualizacion automatica (~15 min o menos costosa). Recortar el arranque solo sin perder calidad.
- Franco: trabajar en VS Code (mas potente y visible) y la torre como panel, actualizada por cada chat; antes de cualquier tarea, chequear que otro chat no este en lo mismo (ofertas, landings, campanas). Propuesta de Claude: un chat gerente en VS Code que reparte lo grande a trabajadores, registro comun anti-pisado por hook (hoy solo existe el candado de ofertas) y torre = panel. Detalle en el diario 2026-12-10.
