---
type: nota
created: 2026-11-19
tags: [cerebro-ia]
status: activa
moc: "moc-cerebro-ia"
source: "yo, sesion 2026-11-19 (Franco: automatizaciones de madrugada)"
---

# Procedimiento: automatizaciones de madrugada (01:00-04:00 Argentina)

Franco duerme de madrugada: todo lo automatico trabaja entonces, para que al despertar no quede nada pendiente (regla 72).

## Punto clave
Toda tarea automatica de la PC corre entre las 01:00 y las 04:00 hora de Argentina, escalonada. Cuando Franco pida una tarea nueva que corra sola, Claude se lo recuerda en esa respuesta y la pone en esta franja.

## Horario vigente (2026-11-19, Programador de tareas de Windows)
| Hora | Tarea |
|---|---|
| 01:00 diaria | Cerebro-Auditor-Diario |
| 01:30 domingo | Cerebro-Jardin-Semanal |
| 02:00 diaria | Cerebro-Contracargos-Diario |
| 02:15 diaria | Cerebro-Markets-Auto (mercados de moneda local en tiendas activas; [[procedimiento-bot-markets-automatico]]) |
| 02:20 una vez (2026-12-12) | Cerebro-Fichas-Continuar (fichas-continuar.ps1: termina fase C del PLAN-FICHAS con respaldo, pruebas y reversion; encola resultado al Telegram 06:00) |
| 02:30 diaria | Cerebro-Atencion-Diaria (mails) |
| 02:40 diaria | Cerebro-Autoresolutor-Auditor (Franco 2026-12-14: gerente/autoresolutor-auditor-haiku.py, 1 llamada `--model haiku` sobre las respuestas automaticas de 24 h que el filtro c2 dejo pasar; suma frases nuevas a _staging/torre/autoresolutor-urg-extra.json, descarta las que frenarian casos sanos de prueba-urg; ~0,01 USD) |
| 03:00 diaria | Cerebro-Escala-Presupuesto (bot de escala, solo reporte) |
| 03:15 diaria | DESACTIVADA 2026-12-02 (Franco: Japon queda con Stripe) Cerebro-PayPay-Japon-Diario (urgente, Franco 2026-11-25: vigila PayPay en Japon y pasa la tienda a Impul Pay; ver regla-impulpay-o-stripe-por-pais) |
| 03:30 diaria | Cerebro-Analista-Anuncios (analiza el dia anterior cerrado) |
| 03:55 diaria | Cerebro-Respaldo (respaldo del cerebro a GitHub) |
| 04:00 diaria | Cerebro-Vigilante (revisa que las tareas hayan corrido y arregla) |
| 02:50 diaria | Cerebro-Aprendizaje-Diario (Franco 2026-12-12: aprendizaje-diario.ps1; junta sin IA propuestas del aprendiz, rechazos de auditores, informes analista/clarity/bot, tareas con error y correcciones del diario; si HAY lanza 1 trabajador: auditor-aprendizajes -> lo que PASA va como linea a su ficha con ficha-aplicar.py (tope 8 KB, version), set de evaluacion si toca lanzar/escalar, propagar-regla cerrar VERDE; falla con autorreparar.py, sin URGENTE) |
| lun 03:25 | Cerebro-Tablero-Mejora (Franco 2026-12-12: tablero-mejora.py sin IA -> 02-notas/tablero-mejora-cerebro.md: ganancia neta, AOV, % ganadoras de 10, costo del set, cambios de la semana) |
| 03:45 diaria | Cerebro-Congruencia-Diaria (Franco 2026-12-11: congruencia-nocturna.ps1; detector sin IA, si ROJO o memoria nueva lanza agente congruencia-cerebro) |
| 03:50 domingo | Cerebro-Contracargos-Semanal |
| 03:25 dia 1 del mes | Cerebro-Skill-Con-vs-Sin (Franco 2026-12-11: rutina-analisis.ps1 -Tipo skill-con-vs-sin; 2 skills por mes con vs sin sobre [[set-evaluacion-10-tareas]]; solo recomienda) |
| 03:35 domingo | Cerebro-Cuello-Botella (Franco 2026-12-11: rutina-analisis.ps1 -Tipo cuello, Sonnet; 02-notas/cuello-de-botella-FECHA.md + 3 lineas a la cola del resumen Telegram 06:00) |
| 03:35 lunes | Cerebro-Historico (Franco 2026-12-11: rutina-analisis.ps1 -Tipo historico, Sonnet; 02-notas/historico-aprendizajes-FECHA.md, fuente por numero) |
| 03:35 sabado | Cerebro-Aprendiz-Semanal (Franco 2026-12-11: rutina-analisis.ps1 -Tipo aprendiz; correcciones -> principios -> ocultos + % acierto de predicciones) |
| — | DESACTIVADA 2026-12-08 (Franco: no automatizar Vipps) Cerebro-Whop-Semanal (era lunes 03:50) |
| 14:00 diaria | Cerebro-Markets-Auto-Tarde (EXCEPCION a la regla 72 pedida por Franco 2026-11-27: segunda vuelta del bot de Markets) |

Fuera de la regla: Cerebro-Whop-Horaria (desactivada) y Cerebro-Whop-Verificacion-Unica (ya corrio, sin proxima fecha). Si se reactiva alguna, va en la franja.

## Como se agrega o mueve una tarea
1. Elegir una hora libre de la tabla (separar 30 min; las que usan el Chrome de trabajo no se pisan, regla 69).
2. Crear o mover con `Set-ScheduledTask -TaskName <n> -Trigger (New-ScheduledTaskTrigger -Daily -At HH:MM)`. PROGRAMA DE LA ACCION (2026-12-10): `powershell.exe -File <x>.ps1`, `cmd.exe /c <x>.cmd` o la ruta completa del lanzador (`%LOCALAPPDATA%\Programs\Python\Launcher\py.exe`); nunca `py`, `py.exe` ni `python` pelados: el Programador solo busca en el PATH del sistema (codigo 2147942402, sin registro). Vale igual para las tareas de una sola vez. Red de seguridad: `herramientas/tareas-ejecutable.py` (vigilante del gerente cada 5 min y 04:00) les pone la ruta a las que todavia no corrieron.
3. Dejar activos "despertar la PC" (`WakeToRun`) y "correr si se perdio la hora" (`StartWhenAvailable`): si la PC duerme a esa hora, igual corre.
   Y en False `StopIfGoingOnBatteries` y `DisallowStartIfOnBatteries` (2026-12-07: con True Windows corta la tarea al pasar a bateria, codigo 2147943467).
4. Verificar: (a) `Get-ScheduledTaskInfo` con `NextRunTime` en la franja; (b) PROBADA POR EL PROGRAMADOR (2026-12-10): `Start-ScheduledTask` con el argumento de simulacro, `LastTaskResult` 0 y su registro escrito, y recien ahi el argumento real (script sin simulacro: una tarea gemela de prueba con el mismo programa). Estado Listo o correr el script a mano no prueban nada (regla 9). Actualizar esta tabla.
5. Recordarle a Franco que esa tarea va a esa hora (por si se olvida).
6. Tarea de una sola vez que activa o cambia una campana (2026-12-10): anotarla en estado.md de la oferta. Quien duplique, reemplace o pause esa campana busca `Get-ScheduledTask Cerebro-*<oferta>*` y la desactiva o actualiza en el mismo paso.
7. CONTROL AUTOMATICO DE TODO CAMBIO DE ANUNCIOS (Franco, 2026-12-11): todo script que cambia anuncios (activar nuevo + DELETED viejo, a las 00:00 o cuando sea) termina llamando `herramientas/control-cambio-anuncios.py <pares.json>` con `sys.executable` (lista o dict de {nuevo, viejo, mercado}). El control verifica por API nuevo ACTIVE y viejo DELETED, arregla lo que puede (espera la cuota de Meta), deja los DISAPPROVED a vigia-rechazos y avisa por Telegram --urgente lo que no queda. `--simulacro` = solo lee. Conectados 2026-12-11: mercados/cambio_00h.py, sinblur/cambio_sinblur.py (renovacion S/O), oferta-sabiduria-oculta-ee/meta/cambio_00h_ee.py, oferta-tablas-fiestas-ua-2026-12-08/meta/cambio_subs_00h.py. Script nuevo de cambio sin esa llamada = no esta terminado.

## Limite conocido
Si la PC esta apagada del todo (no dormida), las tareas corren al encenderse (StartWhenAvailable), no a la hora fija.
LOGIN DE CLAUDE (Franco, torre 2026-12-10): vence el 2027-01-02; si vence, el bot, Telegram y el respaldo dejan de correr. Tarea Cerebro-Recordatorio-Login-Claude (28/12/2026 06:00, herramientas/recordatorio-login-claude.cmd) le manda a Franco por Telegram el paso: `! claude setup-token`. Despues de renovar, anotar la fecha nueva aca.

- 2026-12-08 | Cerebro-Renovacion-Diaria 01:50 AR: herramientas/renovacion-diaria.ps1 lanza un trabajador que detecta y arma renovaciones de ofertas escaladas. [[regla-renovacion-creativos-ofertas-escaladas]]

## Horario vigente (copiado textual de CLAUDE.md regla 72, 2026-12-11)
Escala/bot + Auditor 01:00 (escala-vuelta.ps1 ademas: chequeo de creditos Firecrawl, `firecrawl-rotar.py --alerta 300` = URGENTE por Telegram si el total de las 9 cuentas baja de 300; Franco 2026-12-12, sin tarea nueva) · Jardin dom 01:30 · Ampliacion+BIDCAP 01:45 · Renovacion 01:50 · Contracargos 02:00 · Markets 02:15 · Atencion 02:30 · Autoresolutor-Auditor 02:40 (2026-12-14) · Respaldo-CP 02:45 · Aprendizaje-Diario 02:50 (2026-12-12) (copia diaria, comprimida y sin IA, de las 3 cuentas de Meta y de las landings de Impultienda a _adjuntos/respaldo-cp y respaldo-impultienda; Franco 2026-12-10) · Upsells-AB 03:00 · PayPay-JP 03:15 · Pasarelas-Seguimiento 03:20 · Skill-Con-vs-Sin dia1 / Tablero-Mejora lun 03:25 · Analista 03:30 · Cuello dom / Historico lun / Aprendiz sab 03:35 · Clarity 03:40 · Congruencia 03:45 · semanales 03:50 (Stripe-Salud mie, Franco 2026-12-11) · Respaldo-GitHub 03:55 · Vigilante 04:00. Fuera de franja: Telegram 06:00, Markets 14:00, Atencion 14:30 (Franco 2026-11-30); Cerebro-Gerente-Vigilante cada 5 min sin IA (Franco 2026-12-09).

- **Cerebro-Reintentos** (cada 15 min, sin IA, Franco 2026-12-14): `reintentar.py correr` reintenta toda tarea Cerebro-* que fallo hoy (codigo, errores reales del registro o bot de Luca con "FRENO de Meta") cada 2 h, o apenas Meta libera el enfriamiento; al salir bien se para. Tambien rearma la foto de campanas de la torre si tiene +2 h. Estado: `py -3 ~/herramientas/reintentar.py estado`; registro logs/reintentos.log. EXCEPCION (reparador 2026-12-17): el bot que mueve plata (Cerebro-Escala-Presupuesto) con la cuenta de Meta deshabilitada (error 200/2490592) no se reintenta; corre en su horario.

- **Cerebro-Cazador-Ofertas** (01:20 diaria, Franco 2026-12-14): herramientas/cazador-ofertas.ps1 -> cazador_ofertas.py aprender (sin IA, mismo agrupado que la torre) + 1 trabajador Opus bajo (cazador-pedido.md: constructores en paralelo por pata a/b/c + auditor Sonnet alto) que corre `cazador_ofertas.py fusionar` (PORTERO por script: escala 30+ dias o 2+ vendedores con fecha del mas viejo, landing vista, comprador con plata, fuente por variante; puntaje = probabilidad de ganadora calibrada N=77) -> _staging/torre/ideas.json + banco. Despues la .ps1 espera el VEREDICTO-FINAL (tope 240 min), corre `verificar` (min_busquedas 60 en cazador-config.json) y `medir` (cantidad, % VERDE, minutos, tokens -> _staging/torre/cazador/metricas.jsonl); incompleta = 1 relanzamiento. [[aprendizaje-cazador-ofertas]]
