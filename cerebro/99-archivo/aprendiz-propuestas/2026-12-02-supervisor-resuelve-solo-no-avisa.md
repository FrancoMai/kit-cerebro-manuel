# Propuesta aprendiz 2026-12-02: todo supervisor resuelve solo, nunca "aviso para que alguien mire"

Accion: ADD leccion + UPDATE checklist (recurrencia: 4ta vez de la causa "resolver solo"; ver 2026-11-09-resolver-solo..., commit 99e3694 = recurrencia 3). Por 3 strikes: linea de checklist, no agente nuevo.

## Senal de deteccion
Estas por disenar o tocar un vigilante, watchdog, bot, tarea programada o chequeo cuya salida ante falla es un aviso ("TRABADO: mirar logs", "revisar", "pendiente de Franco").

## Causa raiz
Se diseno la deteccion de la falla sin disenar la accion de recuperacion, asumiendo que un humano cierra el lazo.

## Leccion (04-lecciones/2026-12-02-supervisor-resuelve-solo-nunca-solo-avisa.md)
---
type: leccion
created: 2026-12-02
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "Franco, sesion 2026-12-02"
---
# Todo supervisor resuelve solo, nunca termina en un aviso

## Punto clave
Un mecanismo de supervision que solo avisa "trabado, mirar" deja el destrabe en Franco. Todo vigilante se disena con deteccion + accion de recuperacion automatica + tope con salida automatica.

Caso (ejemplo): vigilar-trabajador.py v1 solo avisaba TRABADO; v2 distingue CAIDA / QUIETA / TRABADA, retoma la misma sesion de fondo (claude --bg --resume) con su ultima pantalla y orden de cambiar de enfoque; tras 4 intentos sin avance, el chat dueno termina la tarea solo.

## Accion
1. Por cada estado de falla, escribir que hace el mecanismo solo (reintentar distinto, retomar, rodear).
2. Tope de intentos sin avance -> escalar a otro agente/chat del sistema, nunca a Franco.
3. El aviso es solo informe de lo que ya se resolvio.

## Linea de INDEX (area cerebro-ia)
- **Disenas un vigilante o bot que ante falla avisa** -> cada falla lleva recuperacion automatica y tope que pasa a otro agente, nunca a Franco. [[2026-12-02-supervisor-resuelve-solo-nunca-solo-avisa]]

## Linea de checklist (reglas-de-franco-para-agentes.md, Checklist aprendido)
- 2026-12-02 | automatizaciones | Todo vigilante o bot resuelve solo lo que detecta (retomar, otro enfoque, tope->otro agente); nunca "aviso para que alguien mire". [[2026-12-02-supervisor-resuelve-solo-nunca-solo-avisa]]

## Parche de agente/skill
Ninguno (el arreglo ya esta aplicado en herramientas/vigilar-trabajador.py v2).
