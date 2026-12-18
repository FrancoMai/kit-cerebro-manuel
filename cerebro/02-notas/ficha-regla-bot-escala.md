---
type: ficha-regla
created: 2026-12-11
version: 2026-12-11
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "CLAUDE.md vigente, literal (generar-fichas.py v2); texto largo en [[claude-md-texto-completo-2026-12-11]]"
aliases: [Ficha Bot, apagado, escala y renovacion]
---
# Ficha de reglas: Bot, apagado, escala y renovacion

## Punto clave
Reglas operativas de bot, apagado, escala y renovacion, LITERAL de CLAUDE.md; cada regla vive en UNA sola ficha. Manda lo vigente.
Cambiar una regla = CLAUDE.md + su ficha (propagar-regla.py). Historia y texto largo: [[claude-md-texto-completo-2026-12-11]].

## Reglas

### Vigentes (2026-10-31): leer esto primero
- LUCA (Franco, 2026-11-14): Luca se aplica tal cual ([[decisiones-oferta-franco-2026-11-14]] D30-D37, [[metodo-luca-llamadas-2026-11-13]]); D30+ manda sobre D1-D29. CPM bajo, Rumania n.1 [[cpm-paises-meta-donde-lanzar-2026-11-14]]. GANADORA (Franco 2026-12-14, manda) = un MERCADO (la campana/tienda de testeo de la oferta) con 8+ ventas Impultienda y ROAS real >=1,8; pesan mas las VENTAS que el ROAS; lo que pase en otros mercados no cambia nada (2026-12-09); SENAL retirada (Franco 2026-12-14). Test 15 USD/dia por campana; nunca analizar el dia en curso. Apagar/escalar: solo regla 45.
- RENOVACION EN OFERTA ESCALADA (Franco, 2026-12-08): escalada = activa en 5+ mercados. Mercado con 6+ dias y ROAS real desde el lanzamiento sobre break even (o 15+ ventas) = campana nueva 25 USD 1-1-5 con los 5 mejores anuncios de todas las cuentas traducidos; nunca repetir un anuncio en ese mercado. La vieja la decide el bot (45). [[regla-renovacion-creativos-ofertas-escaladas]]
- MODO 2 / ESCALA VERTICAL (Franco, 2026-12-11): solo con "escalemos vertical X" y si X esta validada y escalada (5+ mercados vendiendo); si no, recordarlo y no hacer nada. [[modo-2-escala-vertical]]
- Ventas (Franco 2026-11-19): la verdad es Impultienda. VENTAS REALES DEL BOT (Franco 2026-12-12, manda): el bot nunca deja de decidir por datos faltantes; siempre resuelve: gasto Meta por oferta y mercado + ventas Impultienda por tienda (total de la tienda), tienda<->campana por subdominio de la URL del anuncio (no depende del utm_campaign); Utmiflow y compras de Meta solo reparten entre campanas de la misma tienda y cruzan; ORDEN 12/12: Ventas = solo Impultienda (no falla); Meta = gasto y pista; incongruencia = reasignar con matematica a la campana correcta; nunca frenar (Meta nunca suma ventas; retirada la regla "Impultienda 0 y Meta >0 = ESPERAR"; reasignacion en ventas_conciliadas.reasignar con alias de nombres viejos); si una fuente falla, reintentar y usar otra via (MCP, API, panel con manos.py) hasta tener el numero; ROAS real = ventas Impultienda de la tienda / gasto Meta de sus campanas, cualquier dia y momento; con eso decide normal (regla 45). Atribucion 7d_click. Codigo: herramientas/ventas_conciliadas.py (emparejado nombre normalizado, prefijo unico, tienda por subdominio).
- Mismo anuncio no va dos veces en las escalas, salvo estrategia declarada.
- Gasto (2026-10-31): sin tope diario; Franco fija presupuesto; lanzar = "lanza X". Ejecuta luca_bot.py (regla 45).

### Reglas duras
11. El criterio lo declaro yo, en la nota: leer el source: antes de decir "tu criterio"; lo mio va con source: "yo, sesion YYYY-MM-DD". Plata o campanas: confirmar (precios no).
12. Por defecto decidi y avanza en todo lo reversible. Preguntar solo si (a) plata fuera del presupuesto, marca, alcance o que se vende; (b) gasta creditos o es dificil de revertir; (c) objecion real, escrita al lado.
14. Nada que mueva plata sin orden explicita: ninguna skill prende campanas, cambia presupuestos ni compra dominios sola; excepciones: regla 25, pedido directo (28) y escalar/replicar por senal (D32-D38), con --confirmar.
29. Corte en break even (Franco, 2026-10-23): cuando apagar = regla 45; ganancia = venta real Impultienda x 0.948 (comision ~5.2%); ROAS de equilibrio ~1.06. Fijos aparte (Impultienda Unlimited 200 USD/mes desde 2026-12-14). [[claude-md-texto-movido-2026-11-19]]
45. Bot que ejecuta, todos los dias (Franco, 2026-11-21): luca_bot.py (01:00 AR, --vivo, TESTEOS GLOBAL, ESCALA Winners y ESCALA GLOBAL S/O, con el historial de CP CEREBRO/CP2 por nombre (solo lectura); parametros en luca-bot-plan.json), por campana y con ventas de Impultienda:
   - Apaga (D33): 48 h sin ventas y 40 USD gastados en total vivo, hoy incluido (menos de 40, sigue). 1 SOLA VENTA (Franco 2026-12-14): 48 h desde el primer USD (excepcion: arranque tarde por bug de Meta = cuenta desde el primer USD real o 'reinicios') y 50 USD con ROAS <=1,12 = perdedora, se apaga. Con 2+ ventas corre hasta 60 USD; recien ahi, con 4 dias cerrados y 40 USD en esos dias, se apaga si ROAS <=1,12.
   - Escala (Franco 2026-12-14, reemplaza el x2 a 48 h): con ROAS real de los ultimos 4 dias cerrados sostenido y 5+ ventas: 4-5,5 = 100 USD/dia; 5,5-6,5 = 250; 6,5+ = 400 (solo si sube). ROAS >=1,8 con 5+ ventas en 3 dias = +20%. ROAS 4d entre break even y 1,8 = nunca se sube. 2 dias entre subidas. Toda subida se anota en logs/subidas-presupuesto.md y se revisa a las 48 h con el ROAS solo de esas 48 h: menos de 2,1 = el presupuesto puesto va a la mitad (100->50, 250->125, 400->200). CADENA (Franco 2026-12-14): a las 48 h de cada subida, si el ROAS de esas 48 h se mantiene (>=90% del ROAS con que se subio) y es >=2,1, se vuelve a subir sin minimo de ventas: +20% si la subida fue +20%; x2 si fue de ROAS 4+; y asi cada 48 h hasta que el ROAS baje (ahi rigen las reglas normales).
   - CLAVAR (Franco 2026-12-14): ROAS de 4 dias entre 1,12 y 1,5 = presupuesto fijo 10 USD para siempre, nunca se sube ni se toca; se apaga en break even o perdida (sin proteccion 1,5); con 20+ ventas, BIDCAP.
   - BIDCAP (Franco 2026-12-14): SOLO campana con 20+ ventas que el bot iba a apagar por break even o menos; se arma con el anuncio que mas vendio. Ya armada (2026-11-30): los dias no cuentan para apagar; sin ventas se apaga a 30 USD; con ventas, igual que las normales; ROAS>4 en 4 dias = presupuesto x2, puja igual.
   - Protecciones (2026-12-09): dia con <1 USD de gasto no cuenta como cerrado; ROAS real desde el lanzamiento >=1,5 = no se apaga; apagada con 2+ ventas = aviso VALE REPLICAR en logs/ofertas-con-senal.md. CRUCE ROTO (Franco 2026-12-14): si Meta ve mas compras que las ventas Impultienda asignadas a la campana, NUNCA se apaga: REVISAR CRUCE + aviso, hasta cerrar el cruce (nombre viejo sin fecha, tienda).
   Dia sin subidas = "sin_subir_presupuesto": "YYYY-MM-DD" en luca-bot-plan.json. Respeta cambios manuales; solo baja presupuesto al CLAVAR; nunca borra ni prende. Reporte logs/bot-luca-ultimo.md: leerlo al abrir y conciliar con Impultienda. Solo reporte = quitar --vivo de escala-vuelta.ps1.

## Parametros vivos del bot (los lee ficha.py del json, no se copian)
- Dia sin subidas de presupuesto (luca-bot-plan.json): {{json:luca-bot-plan.json:sin_subir_presupuesto}}
- Ordenes manuales vigentes cargadas en el bot (cantidad): {{json:luca-bot-plan.json:ordenes|len}}

## Tambien aplican (viven en otra ficha)
- ver ficha-regla-clonar: AMPLIACION DE IDIOMA; SUGERIR ESCALA O REPLICA
- ver ficha-regla-pasarelas-cobro: RECLAMOS, CONTRACARGOS Y CLIENTES
- ver ficha-regla-oferta-precios: Ofertas nuevas desde 2026-10-29; 25. Claude es el CEO
- ver ficha-regla-anuncios-meta: 60. Cuentas y paginas (TESTEOS GLOBAL / ESCALA Winners / ESCALA GLOBAL S/O, Franco 2026-12-18)

## Notas de detalle
- [[decisiones-oferta-franco-2026-11-14]] [[metodo-luca-llamadas-2026-11-13]] [[cpm-paises-meta-donde-lanzar-2026-11-14]] [[regla-renovacion-creativos-ofertas-escaladas]] [[modo-2-escala-vertical]] [[claude-md-texto-movido-2026-11-19]]

## REPLICA AUTOMATICA (Franco 2026-12-14, manda)
Un MERCADO de la oferta (su tienda/campana de testeo) con 8+ ventas Impultienda y ROAS real >=1,8 (ingresos Impultienda de esa tienda / gasto Meta de sus campanas, por subdominio; pesan mas las ventas; no importa cuantos mercados ya tenga ni como fueron los otros) = el bot encola SOLO, sin preguntar, 5 clones (skill clonar-oferta via cola-ofertas, 15 USD, inicio 00:00 AR del dia siguiente, en ESCALA Winners act_<CUENTA_META>, fuera del tope 10 de TESTEOS GLOBAL; Franco 2026-12-18) en 5 mercados CON HISTORIAL de mercados-tabla.json (20+ ventas, ROAS Meta >=1,1, ordenados por ganancia, sin los ya usados; Japon 77 ventas > Polinesia 5) elegidos ademas por afinidad oferta-publico (cultura, idioma, interes), con los anuncios que mas vendieron segun Impultienda. S/O excluida. Una ola por oferta y mercado ganador. Script: herramientas/replica_auto.py (escala-vuelta.ps1 tras luca_bot); reporte logs/replica-auto-ultimo.md.

## NUNCA PISAR + EXPANSION DIARIA (Franco 2026-12-14, manda, todas las ofertas)
- Nunca se escala una oferta a un mercado donde ya corrio, se escalo o esta encolada (cualquier gasto, tienda u ola, por cualquier via). replica_auto.py lo chequea dos veces (al elegir y al encolar).
- EXPANSION: si al menos 1 de los mercados replicados funciona (3+ ventas Impultienda y ROAS real >=1,8), el bot sigue con 5 mercados nuevos por dia hasta cubrir todos, primero los mejores para esa oferta (lista de afinidad logs/replica-mercados-elegidos.json, despues historial 20+ ventas por ganancia, despues el resto). Olas en logs/replica-olas.json.
- Las replicas/escalas NO cuentan para el tope 10 de TESTEOS GLOBAL (solo ofertas nuevas): van siempre a ESCALA Winners act_<CUENTA_META> (S/O: ESCALA GLOBAL S/O) (cuenta-del-dia.py, carpetas oferta-replica-*; Franco 2026-12-18).
