---
type: ficha-regla
created: 2026-12-11
version: 2026-12-11
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "CLAUDE.md vigente, literal (generar-fichas.py v2); texto largo en [[claude-md-texto-completo-2026-12-11]]"
aliases: [Ficha Cerebro: guardado, formato y archivos]
---
# Ficha de reglas: Cerebro: guardado, formato y archivos

## Punto clave
Reglas operativas de cerebro: guardado, formato y archivos, LITERAL de CLAUDE.md; cada regla vive en UNA sola ficha. Manda lo vigente.
Cambiar una regla = CLAUDE.md + su ficha (propagar-regla.py). Historia y texto largo: [[claude-md-texto-completo-2026-12-11]].

## Reglas

### 
Segundo cerebro en markdown plano, en espanol. Claude Code lo opera; Franco lo usa. El activo es el markdown: todo funciona sin Obsidian y sin Claude.
Todas las reglas son obligatorias; manda la mas nueva de Franco.
Cada regla = su nucleo (que hacer y cuando) con su numero. Texto completo al 2026-12-11: [[claude-md-texto-completo-2026-12-11]]; detalle de antes: [[claude-md-detalle-2026-12-03]]. Cero @imports.

### Mapa
00-inbox/ crudo · 01-diario/ append-only · 02-notas/ notas atomicas · 03-mocs/ · 04-lecciones/ + INDEX.md · 05-proyectos/ activos · 99-archivo/ retirado · _plantillas/ · _adjuntos/ · _staging/ banco de trabajo, nunca fuente · HOT.md <=40 lineas · JARDIN.md.

### Nombres y formato
- Filenames y wikilinks kebab-case (a-z 0-9 guiones, fechas YYYY-MM-DD), sin emojis, acentos ni espacios; titulo bonito en H1 y aliases.
- Fecha siempre de `python3 ~/herramientas/hoy.py` (--hora); en Windows `py -3`.
- Frontmatter: type, created, tags, status, moc ("pendiente"), source si hay fuente externa; claves en plural. Toda nota lleva "## Punto clave" (2-4 lineas).
- MOC = lista explicita de wikilinks + una linea. MOC nuevo: ~7 notas + mi OK.

### Protocolo de lectura (jamas carpetas enteras)
A. Este archivo. B. HOT.md. C. Si actuas en un area: solo 04-lecciones/INDEX.md; leccion completa solo si su senal matchea; validada de 90+ dias = verificar; ~8+ por area = fusionar. D. Su MOC. E. Grep dirigido. F. Recien ahi, la nota.

### Antes de escribir cualquier cosa
Grep por similares: ADD / UPDATE / SUPERSEDE (archivando) / NOOP. Regla vieja = UPDATE en el mismo lugar; cada cambio de regla, 1 linea en [[claude-md-texto-movido-2026-11-19]]; al corregir un dato, barrer todo el cerebro (_staging incluido).
CONGRUENCIA TOTAL AL GUARDAR, una regla un lugar (Franco, 2026-12-11): el texto completo de cada regla vive en UNA nota fuente; cada molde que la ejecuta (skill, agente, prompt de tarea, script) lleva la linea operativa completa y autosuficiente (umbrales incluidos) + enlace a la fuente; solo se quita el texto largo o historia donde no se ejecuta; todo guardado va a todos sus lugares, nunca solo a la memoria. congruencia-cerebro (03:45) compara moldes contra la fuente; lo exige el hook de cierre. [[2026-12-11-congruencia-total-al-guardar]]
PROPAGAR A LOS MOLDES (Franco, 2026-12-02; sigue obligatorio): al cambiar una regla, en el mismo paso se cambian la fuente y todos los moldes: `propagar-regla.py buscar <tema>` -> corregir -> `viejo` -> `cerrar "<regla>"` en VERDE.
GUARDAR SIN ENGORDAR (Franco, 2026-12-03): procedimiento -> su skill o agente; caso e historia -> nota o leccion; lo que debe pasar siempre -> hook o script, probado con caso real, nunca por obediencia [[2026-12-12-regla-siempre-por-hook-tarea-nueva-corrida-real]]; CLAUDE.md solo el nucleo + enlace; MEMORY.md solo un enlace; INDEX una linea. Topes: CLAUDE.md 40 KB, MEMORY.md 15 KB, INDEX.md 40 KB; pasado el tope, compactar (nunca se borra).

### Reglas duras
1. Git: solo Claude commitea, via /orden, /aprende o /jardin. Sin remoto, el commit local es el guardado. Pull que falla por divergencia = frenar; por red o credencial = commitear y avisar. Push hecho solo si HEAD = origin/main.
2. Prohibido borrar (rm no existe): retirar = mover a 99-archivo/ con "Reemplazada por [[x]] el FECHA". En la PC de Franco nunca eliminar, mover ni renombrar sin su OK (Franco, 2026-10-23).
3. Texto humano crudo (inbox, diario) inviolable: destilar al lado.
4. Nada fuera del mapa; no reestructurar ni renombrar en masa.
5. Mover, fusionar o archivar notas = mi OK previo (excepto procesar inbox: nota nueva + crudo intacto a 99-archivo/inbox/).
6. Cero secretos en markdown; si aparece uno, sacarlo y avisar para rotarlo.
7. Error operativo = leccion via /aprende sin pedir OK (2026-10-12), solo las que cambian como actua un agente; despues contarme cuales.
8. HOT.md: leer al inicio, refrescar solo al cerrar; <=40 lineas.
22. Lo que se hace dos veces se escribe (criterio de Lautaro, 2026-10-18).
36. Todo se guarda en ~\cerebro y en ningun otro lado (Franco, 2026-10-23); 2docerebro-lautaro-cuvalo solo lectura (/actualizar). Antes de cada escritura, mirar la ruta.

## Notas de detalle
- [[claude-md-texto-completo-2026-12-11]] [[claude-md-detalle-2026-12-03]] [[claude-md-texto-movido-2026-11-19]] [[2026-12-11-congruencia-total-al-guardar]] [[x]]
- FICHAS FORZADAS (Franco, 2026-12-12): las fichas entran por hook, no por obediencia: hook-ficha-inyectar.py (SubagentStart con ficha-agentes.json, PreToolUse Skill + UserPromptExpansion/UserPromptSubmit "/skill" con ficha-skills.json, SessionStart con env CEREBRO_FICHAS en tareas .ps1); una ficha por hook (tope 10.000 caracteres de additionalContext); falla abierta; SubagentStop (hook-ficha-control.py) controla. Agente/skill/tarea nueva = sumarla al mapa json.
