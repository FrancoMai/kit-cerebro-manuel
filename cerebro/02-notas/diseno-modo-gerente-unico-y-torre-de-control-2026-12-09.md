---
type: nota
created: 2026-12-09
tags: [cerebro-ia]
status: vigente
moc: moc-cerebro-ia
source: "yo, sesion 2026-12-09 (Franco pidio simplificar la operativa a un solo chat); docs oficiales de Anthropic citadas abajo"
---

# Diseno: modo GERENTE + torre de control (2026-12-09)

## Punto clave
El GERENTE es el centro: un chat que no construye: anota la orden, lanza un trabajador de fondo por trabajo y queda libre. La verdad vive en un TABLERO (archivo armado por script), no en la memoria de ningun chat. Un vigilante por script (sin IA) detecta fallas cada pocos minutos y avisa por torre, Telegram y gerente. Skills, agentes y auditores no cambian. CONVIVE con los chats sueltos: Franco puede seguir abriendo varios chats como hoy; todos se ven en la torre y el gerente los conoce (Franco 2026-12-09). Todo lo que Franco dice en cualquier chat se guarda solo en el cerebro (sexta vuelta).

## Por que (medido 2026-12-09 19:15, ListAgents)
- 15 chats interactivos abiertos (la mayoria quietos desde hace 1 dia) + 11 trabajadores de fondo; Tablas Fiestas UA corria DUPLICADO (2 sesiones).
- Cada chat era un "jefe" distinto: nadie con la foto completa; reglas pisadas entre chats.

## Piezas
1. GERENTE: un chat (VS Code, /rename gerente; Remote Control para el celular). Responde en segundos a cada orden: la registra, toma candado, lanza `lanzar-trabajador.ps1`, vuelve. Preguntas cortas las contesta el. Nunca lee transcripciones, HTML ni PDFs de trabajadores: solo el tablero.
2. REGISTRO DE ORDENES por hook (UserPromptSubmit global, en TODO chat interactivo: gerente y chats sueltos, con el nombre del chat; excluye trabajadores trab-* y tareas programadas, que no son Franco): todo mensaje de Franco queda en un archivo con hora; orden sin dueno a los 15 min = alarma.
3. TABLERO (tablero.json + vista): lo arma un script con estado.md de cada oferta, `claude agents --json`, candados, logs del bot y tareas programadas. Una linea por trabajo: pedido literal, quien, paso, que falta, espera de Franco, minutos sin avance.
4. VIGILANTE UNICO (tarea de Windows cada 5-10 min, script sin IA, cero tokens): caida, quieta, trabada, duplicada, orden sin dueno, dos trabajadores en la misma tienda/carpeta, campana en cuenta equivocada, trabajador tocando reglas. Retoma o frena solo (logica de vigilar-trabajador.py) y avisa.
5. AVISOS en 3 vias: torre (rojo), Telegram inmediato, mensaje al gerente que resuelve solo (regla 75). Solo lo que Claude no sabe resolver va a Franco (molde regla 66) y queda en la columna "ESPERA DE VOS".
6. REGLAS SIN PISARSE: los TRABAJADORES de fondo (trab-*) no tocan CLAUDE.md, MEMORY, 04-lecciones, MOCs ni git (hook PreToolUse los niega; proponen en _staging/aprendiz-propuestas). Los chats donde habla Franco (gerente o sueltos) SI pueden guardar reglas, de a uno por vez (candado de escritura sobre esos archivos) y cada cambio queda en el registro; el detector de incongruencias compara lo que dijo Franco en cada chat y avisa si dos se contradicen.
7. SIN DUPLICADOS: lanzar-trabajador.ps1 frena si ya hay una sesion viva con ese nombre, tambien al lanzar nuevo (hoy solo lo mira al retomar).
8. COLA: tope de trabajadores simultaneos (arrancar 6, ver medicion abajo; ajustar midiendo); el resto espera en el tablero y el vigilante lanza el siguiente. Meta: creacion de a un mercado por cuenta (regla 54).
9. TORRE DE CONTROL: pagina local que se refresca sola (lee tablero.json, cero tokens). Columnas: Recibidas / Trabajando / Espera de vos / Problemas / Terminado hoy; arriba bot Luca, tareas automaticas y alarmas.
10. GERENTE LIVIANO: reportes de trabajadores de 2 lineas + ruta; al llenarse, /clear o compactar sin perdida (todo esta en tablero y HOT). Parte cada manana.
11. CERTIFICACION: cada tipo de falla se provoca a proposito una vez y se verifica que llega la alarma (regla 75). Cierre diario: ninguna linea sin terminado verificado (regla 9) o proximo paso con dueno.

## Pedidos de Franco del 2026-12-09 (segunda vuelta, mandan)
- MEMORIA DE TODOS LOS CHATS: antes de usar el modo nuevo, el gerente ya sabe todo lo que paso en cada chat desde el inicio y lo que pasa en cada chat abierto. Fuente: ~/.claude/projects/c--Users-franc-cerebro/*.jsonl (911 sesiones, 8,2 GB; texto util estimado por muestra de 60: ~23 MB mensajes de usuario incl. prompts/hooks + ~5 MB respuestas). Como: (1) script sin IA extrae solo texto de Franco y respuestas finales, descarta herramientas y avisos de hooks; (2) lectura inicial una vez con subagentes (Sonnet 5.5, brief claro) = ficha por sesion: tema, decisiones de Franco, en que quedo, pendientes; (3) se consolida POR TEMA (oferta/area) en un mapa chico que es lo unico que lee el gerente; (4) despues, cada pocos minutos, solo las lineas nuevas de cada chat (incremental, barato).
- INCONGRUENCIAS: cada decision de Franco extraida se cruza contra CLAUDE.md, las otras decisiones y lo que esta corriendo (Opus 5.5 / Fable 5.2). Choque = tarjeta roja en la torre + aviso; si Claude sabe cual manda, lo resuelve y lo cuenta; si no, pregunta a Franco (regla 66).
- TODO VISUAL: Franco no pregunta "como va X": la torre lo muestra (tarjeta por tema con barra de pasos, color, minutos sin avance, que espera de el). Secciones fijas: Espera de vos / Trabajando / Problemas e incongruencias / Pendientes viejos / Terminado hoy / Chats abiertos (leido si-no, en que quedo, "se puede cerrar").
- VER LO QUE FRANCO NO VE: la torre y el parte muestran pendientes olvidados, cosas que se pisan, ofertas sin dueno, trabajos que se repiten, reglas que chocan.
- AUTONOMIA Y LOOPS: objetivo final = loops que corren solos y aprenden (aprendiz + auditor-aprendizajes + lecciones ya existen); la torre muestra que aprendio cada loop y que fallo.
- MODELOS (doc oficial https://platform.claude.com/docs/en/models/overview , consultada 2026-12-09): construir el sistema = Fable 5.2 (demanding reasoning, long-horizon agentic work); gerente diario = Opus 5.5 (recomendado para la mayoria del trabajo); lectura masiva de chats = Sonnet 5.5; vigilante y torre = script sin IA.
- ESFUERZO (doc oficial https://platform.claude.com/docs/en/build-with-claude/effort , consultada 2026-12-09): Fable 5.2 en `/effort high` ("empezar con high"; xhigh solo con mejora medida; max casi nunca); gerente Opus 5.5 en medium (su default; subir a high si se queda corto); Sonnet 5.5 lector de chats en medium. No cambiar el esfuerzo a mitad de chat (puede invalidar la cache). Comando: https://code.claude.com/docs/en/commands
- Tope inicial 6 trabajadores a la vez (medido 2026-12-09: 36 procesos claude = 6,1 GB RAM; libres 5,8 de 31,4 GB; 16 nucleos).

## Tercera revision (2026-12-09 19:55): lo que faltaba para construir sin romper nada
### Que NO se rompe (todo se SUMA; el modo viejo sigue andando hasta que el nuevo este probado)
- Se reusan tal cual: candado-oferta.py + hook-candado-oferta.py (DUENO.txt, ayudante), lanzar-trabajador.ps1, vigilar-trabajador.py, trabajador-settings.json (bgIsolation none), estado.md con VEREDICTO-FINAL, turnos.py (un solo Chrome 9333, regla 69), telegram.py, luca_bot y las tareas de madrugada (regla 72), skills, agentes y auditores. El vigilante unico ENVUELVE la logica de vigilar-trabajador.py, no la reescribe.
- Hooks globales viven en ~/.claude/settings.json (hoy: SessionStart, UserPromptSubmit, PreToolUse, Stop, SubagentStop; CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=50). Antes de tocarlo: copia .bak con fecha; probar que los hooks viejos siguen andando.
- Cada pieza nueva con interruptor (ej. archivo GERENTE-ACTIVO): sin el, todo se comporta como hoy. Plan de vuelta atras escrito antes de prender.
- Regla 54: crear/activar en Meta de a un mercado por cuenta = el gerente lo respeta en la cola.
### Reglas de CLAUDE.md que cambian (Franco ya dijo que si; aplicar con PROPAGAR A LOS MOLDES + 1 linea en claude-md-texto-movido)
- CANDADO / MODO HIBRIDO: el "chat dueno" es el chat que recibio la orden (gerente o suelto); el candado sigue igual y la torre muestra quien es dueno de cada cosa. El gerente nunca toma una oferta con candado de otro chat.
- Regla 33 ("en todos los chats"): sigue valiendo en todos; el gerente la concentra; panel-ceo.md y el artifact 'Panel de Franco' NO pueden quedar como segundo panel: la torre es el UNICO lugar; los otros se alimentan de ella o se retiran (con OK de Franco, regla 5).
- Regla 72: el vigilante cada 5-10 min corre todo el dia (excepcion aprobada por Franco 2026-12-09: "claro").
- Regla 50: el gerente no se cambia por tema; se limpia/compacta sin perdida porque el estado vive en archivos.
### Memoria de chats: alcance exacto y cuidados
- Fuentes: ~/.claude/projects/C--Users-franc-cerebro (911), C--Users-franc-OneDrive-Documentos-Claude (34), C--Users-franc (11), C--Users-franc-cerebro--staging-oferta-* (~20). Medir antes; leer solo .jsonl de primer nivel + subagentes solo si hace falta.
- Regla 6 (cero secretos): el extractor BORRA tokens, claves, contrasenas, cookies y URLs con token antes de escribir nada. Privacidad de terceros: sin nombres, mails ni telefonos de clientes en las fichas.
- Regla 3: el historial es crudo e inviolable: solo se LEE; las fichas se escriben aparte.
- Donde: dentro de ~\cerebro (regla 36) y dentro del mapa (regla 4): fichas de trabajo en _staging/memoria-chats/; lo que vale (decisiones vigentes por tema) se destila a una nota en 02-notas. Torre y tablero: proponer ruta dentro del mapa antes de crear.
- Chat abierto con trabajo vivo: no se cierra hasta que su ficha diga "en que quedo" y lo pendiente este en la torre. Frenar sesiones de fondo = OK; nunca borrar historial (regla 2).
### Avisos y comunicacion
- Mensaje de trabajador al gerente por SendMessage SIN VERIFICAR en VS Code: probarlo primero; respaldo obligatorio = archivo de avisos que el vigilante lee y la torre muestra (nada depende solo del mensaje).
- Sesiones de fondo: las frena el supervisor tras ~1 h esperando y mueren al reiniciar la PC (doc agent-view) = el vigilante las retoma; al prender la PC, tarea que arranca el vigilante.
- Alarma urgente = telegram.py al instante; el parte 06:00 sigue igual.
### Criterio de TERMINADO por fase (Anthropic: definir "hecho" y probarlo como lo haria el usuario)
1. Memoria: 100% de sesiones con ficha; muestra de 10 fichas comparada a mano con su chat; lista de pendientes e incongruencias entregada a Franco.
2. Torre: se abre con doble clic, se actualiza sola, se ve bien en pantalla chica, refleja un cambio real en menos de 1 ciclo.
3. Vigilante y bloqueos: cada falla provocada a proposito (trabajador caido, quieto, trabado, duplicado, orden sin dueno, trabajador editando CLAUDE.md, dos en la misma tienda) aparece en la torre + Telegram y se resuelve sola; registro de la prueba en la nota.
4. Prueba real: una oferta de punta a punta pedida SOLO al gerente, con calidad igual o mejor (mismos auditores APROBAR) y menos tokens que hoy (medir).
5. Recien ahi: interruptor prendido y reglas de CLAUDE.md actualizadas. Cerrar chats viejos NO es requisito: la torre sugiere cuales se pueden cerrar y Franco decide.

## Cuarta vuelta (2026-12-09 20:10): uso en la practica, regla 76 y nube
### Como lo usa Franco
- PC: VS Code, una pestana de chat fija llamada "gerente" (/rename gerente) + la torre abierta al lado (pestana o navegador). Franco PUEDE abrir otros chats cuando quiera, como hoy: el gerente y la torre los ven igual.
- Celular: la app de Claude via Remote Control llega a ESA misma sesion (requiere PC prendida, doc https://code.claude.com/docs/en/remote-control) + Telegram para alarmas. El chat comun de claude.ai NO sirve: no tiene los archivos ni las herramientas del cerebro.
### Regla 76 aplica al gerente y a cada trabajador
- RESPUESTA COMPLETA A LA PRIMERA (CLAUDE.md 76, hook-completitud.py en Stop). El gerente no le pasa a Franco nada que no haya pasado las 4 pasadas.
### Nube: SOLO REFERENCIA A FUTURO (Franco 2026-12-09: no es prioridad; NO construir nada para la nube ahora)
Investigado en doc oficial 2026-12-09:
- Nube de Anthropic (claude.ai/code): VM Linux Ubuntu; los conectores de claude.ai (Impultienda, Facebook Ads, Drive) SI funcionan ahi; corre varias sesiones en paralelo; se maneja desde la app del celular. Pide repo en GitHub; secretos de API como "network secrets". https://code.claude.com/docs/en/claude-code-on-the-web , https://code.claude.com/docs/en/cloud-environments , https://code.claude.com/docs/en/mcp
- Rutinas en la nube: minimo cada 1 hora, sin archivos de la PC. https://code.claude.com/docs/en/routines
- NO corre en la nube de Anthropic hoy: PowerShell y tareas programadas de Windows (25 tareas Cerebro-*), ~/herramientas fuera del repo (14.338 archivos, 1,75 GB), Chrome 9333 con sesiones iniciadas (Impultienda panel, Gmail), Claude in Chrome (necesita el Chrome local). Medido en la PC 2026-12-09: el cerebro NO tiene remoto git "origin".
- Servidor propio siempre prendido: la doc oficial lo contempla solo como Remote Control en "tu propia maquina siempre prendida"; entornos self-hosted = beta solo Team/Enterprise. https://code.claude.com/docs/en/self-hosted-environments
- RIESGO META (regla SEGURIDAD META): una maquina en un datacenter cambia la IP desde donde se opera Meta/Impultienda/Gmail; medirlo antes de mover nada.
- Unica guia hoy, sin trabajo extra: si da igual, script nuevo en Python antes que PowerShell. Nada mas (GitHub, mudanza) hasta que Franco lo pida.

## Quinta vuelta (2026-12-09 20:20): convivencia con chats sueltos (Franco: "no quiero que uno excluya al otro")
- El gerente SUMA, no reemplaza. Franco elige: hablarle todo al gerente, o abrir un chat suelto para un tema puntual. Ambos funcionan; el gerente tiene que rendir mejor.
- Como se evita que se pisen: (1) la torre lista TODOS los chats abiertos (interactivos y de fondo: `claude agents --json` los trae, verificado con ListAgents 2026-12-09) con su tema y en que quedo; (2) la memoria de chats lee tambien los chats sueltos en vivo (incremental); (3) el candado de oferta frena a dos chats sobre la misma oferta o tienda (ya existe); (4) el detector de incongruencias compara decisiones entre chats; (5) un chat suelto puede decir "pasale esto al gerente" y el trabajo pasa a la torre con su dueno.
- Un chat suelto NO necesita hacer nada especial: los hooks son globales.

## Sexta vuelta (2026-12-09 20:30): TODO se guarda en el cerebro, sin depender de Franco (Franco: "fundamental")
Objetivo: el cerebro se vuelve cada vez mas inteligente y Claude resuelve solo; nada queda solo en la memoria temporal de un chat.
1. GUARDADO AUTOMATICO POR ORDEN: cada mensaje de Franco (gerente o chat suelto) que traiga una decision, criterio, regla, correccion, dato del negocio o aprendizaje se guarda en el lugar que le toca segun GUARDAR SIN ENGORDAR (CLAUDE.md): diario siempre; regla -> CLAUDE.md (nucleo) + nota de detalle + propagar-regla; error o correccion -> aprendiz + leccion (regla 7, /aprende); procedimiento -> su skill o agente; criterio de Franco -> nota con source "yo, sesion fecha" (regla 11). El gerente corre /orden y /aprende el mismo, sin esperar que Franco se acuerde (el "unico habito manual" del SessionStart deja de ser manual).
2. EL RAZONAMIENTO DE FRANCO SE APRENDE: cada vez que Franco decide o corrige, se guarda el POR QUE y el patron (que funciona, que no, por donde ir), no solo el que; con el tiempo el gerente decide igual que Franco y le pregunta menos (objetivo: autonomia total, regla 25 y OBJETIVO PRIORITARIO).
3. DETECTOR "SIN GUARDAR": la memoria de chats (lectura incremental) compara lo que Franco dijo en CADA chat contra lo guardado en el cerebro (diario, notas, CLAUDE.md, lecciones). Decision dicha y no guardada a los 30 min = tarjeta en la torre ("SIN GUARDAR") + el gerente la guarda solo. Tambien cubre chats sueltos que Franco cierra sin /orden.
4. CIERRE DIARIO: ningun dia termina con algo dicho por Franco sin guardar ni con cambios sin commit (git local; regla 1: solo Claude commitea, via /orden, /aprende o /jardin).
5. La torre muestra "APRENDIDO HOY" (lecciones, criterios y reglas nuevas, con enlace) y "SIN GUARDAR" (debe estar en 0).
6. Respeta las reglas de escritura: texto crudo inviolable (regla 3), grep antes de escribir (ADD/UPDATE/NOOP), topes de CLAUDE.md, MEMORY e INDEX (compactar antes de sumar; INDEX hoy en 39,9 de 40 KB), cero secretos (regla 6), todo dentro de la carpeta del cerebro (regla 36).
Criterio de terminado: prueba a proposito = decir una decision nueva en un chat suelto y cerrarlo sin /orden; en menos de 30 min aparece guardada en el lugar correcto y en "APRENDIDO HOY", con commit; si no, alarma.

## Opciones descartadas (con fuente)
- Un chat con subagentes para todo: si el chat se cierra mueren sus agentes; el contexto se ensucia ("context rot") https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Agent teams: experimental, /resume no recupera companeros, sin agentes de fondo, ~7x tokens https://code.claude.com/docs/en/agent-teams , https://code.claude.com/docs/en/costs
- Rutinas en la nube: sin archivos locales https://code.claude.com/docs/en/routines
- Workflows: utiles mas adelante para trabajos fijos (clonar en N mercados); se frenan si se cierra la sesion https://code.claude.com/docs/en/workflows

## Base oficial
- La verdad en archivos, trabajadores devuelven referencias livianas; multiagente ~15x tokens https://www.anthropic.com/engineering/multi-agent-research-system
- Archivo de progreso + retomar desde el ultimo punto https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Lo que debe pasar siempre va en hook, no en el prompt; revisor separado https://code.claude.com/docs/en/best-practices
- Sesiones de fondo: `claude --bg`, `claude agents`; las que quedan esperando sin atender ~1 h las frena el supervisor; mueren al reiniciar la PC https://code.claude.com/docs/en/agent-view
- Mensajes entre sesiones (ListAgents/SendMessage; Windows desde v2.1.234, instalada 2.1.341) https://code.claude.com/docs/en/cross-session-messaging

## Pendiente
- HECHO 2026-12-09: el SendMessage de un trabajador de fondo SI llega a un chat de VS Code (verificado en vivo); igual queda el respaldo por archivo (avisos.jsonl).
- HECHO 2026-12-09: piezas construidas y 12 fallas provocadas a proposito. Como quedo, rutas, interruptor, vuelta atras y registro de pruebas: [[procedimiento-modo-gerente-y-torre]].
