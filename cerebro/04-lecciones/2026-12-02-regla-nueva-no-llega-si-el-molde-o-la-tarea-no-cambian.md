---
type: leccion
created: 2026-12-02
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-12-02
moc: moc-cerebro-ia
---

# Una regla guardada no llega si el molde que se ejecuta no cambia (y las tareas reciben el texto cortado)

## Punto clave
Lo que se ejecuta no es CLAUDE.md: es el molde (skill, agente, prompt de tarea, ficha vigente, memoria). Si ahi sigue la regla vieja, el error vuelve aunque este "guardado". Ademas, PowerShell 5.1 corta el texto de `claude -p $prompt` en la primera comilla: las tareas programadas corrieron dias con instrucciones a medias.

## Qué pasó
Auditoria 2026-12-02 (/auditoria): lanzar-oferta decia "exactamente 3 order bump" (regla 58 dice 5+4+4); la ficha vigente y el payload dorado decian cuenta "francia" (muerta 2026-12-01); ampliacion de idioma y BIDCAP arrancaban campanas a 00:00 Paris y solo sabian usar el conector, que no entra a CP CEREBRO (is_ads_mcp_enabled=false, verificado en vivo); atencion, Markets y BIDCAP recibieron el texto cortado 18 veces desde 2026-11-26 (hoy atencion termino preguntando "que queres que haga" sin contestar mails); el parche del hook de garantias se propuso 7 veces y nadie lo aplico; Clarity restaba los robots dos veces (visitas negativas).

## Por qué pasó
1. Cambiar una regla = editar CLAUDE.md y a veces la nota, sin barrer moldes, prompts de tareas ni memoria. 2. El detector reglas-descartadas.py tenia 4 patrones y no miraba prompts de tareas, skills del cerebro ni memoria. 3. El aprendiz deja "Parche exacto (no aplicado)" y ninguna tarea ni chat tiene la obligacion de aplicarlo. 4. Las tareas pasaban el prompt como argumento.

## Cómo evitar
- Tarea programada: SIEMPRE mensaje corto sin comillas que apunta al archivo ("Ejecucion desatendida... Lee el archivo X y cumpli"); nunca `-p $prompt`. El detector lo frena (patron prompt-por-argumento).
- Cada regla que cambia: sumar su version vieja como patron en reglas-descartadas.py en el mismo paso, y correrlo.
- Propuesta del aprendiz con "Parche exacto" de herramienta: se aplica y prueba en el mismo chat; si no, /auditoria la aplica. Status `aplicada-AAAA-MM-DD`.
- Correr /auditoria cada semana.

## Señal de detección
Estas por cambiar una regla, crear/editar una tarea programada o un log dice "llego cortado", "nunca se aplico" o termina con una pregunta.
