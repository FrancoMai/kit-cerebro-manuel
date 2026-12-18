---
type: nota
created: 2026-12-11
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "5 videos de YouTube (Boris Cherny, Felix Rieseberg/Anthropic, Claudio Conde) + doc oficial code.claude.com/docs/en/memory y /sub-agents; decisiones de Franco 2026-12-11"
---
# Mejoras al cerebro sacadas de 5 videos sobre Claude (2026-12-11)

## Punto clave
CLAUDE.md compactado sin perder nada (42 KB -> 29 KB, texto literal en [[claude-md-texto-completo-2026-12-11]]); constructores en Opus bajo y auditores en Sonnet alto; 4 rutinas nuevas, set fijo de 10 tareas, aprendiz en 3 pasos con prediccion de correcciones, revision adversaria con juez y canario de chat saturado.

## Que se aplico (Franco, 2026-12-11)
- CLAUDE.md: mismas reglas y numeros, tono normal; doc oficial: <200 lineas, aviso a los 40.000 caracteres, contradicciones = Claude elige al azar; @imports no bajan costo.
- Una regla, un lugar: texto completo en una nota fuente; cada molde lleva su linea operativa completa (umbrales incluidos) + enlace; propagar a los moldes sigue obligatorio (las skills ejecutaban lo viejo: por eso existe).
- Esfuerzo: constructores opus low (probado por Franco); auditores y analistas sonnet high; triage y comentarios haiku medium; meta-vigia sonnet medium (toca plata). Tabla: _staging/videos-optimizar-cerebro-2026-12-11/modelos-agentes.md. Medir con [[set-evaluacion-10-tareas]].
- Canario: cada mensaje final termina con "· cerebro"; si falta, chat saturado.
- Entrevistar primero cuando el pedido es grande o ambiguo; si es claro, ejecutar.
- Fuente por cada numero mostrado a Franco.
- Revision adversaria + juez en lanzar-oferta, modelar-oferta e investiga-oferta, antes de gastar o dar VERDE.
- Linea "herramientas y tecnicas del mejor profesional" + paso de copy de escritor en constructores y skills que crean (no en clon-*: copia literal).
- Rutinas (franja madrugada): Cerebro-Cuello-Botella dom 03:35, Cerebro-Historico lun 03:35, Cerebro-Aprendiz-Semanal sab 03:35 (3 pasos + predicciones), Cerebro-Skill-Con-vs-Sin dia 1 03:25. Jardin: lupa a lo de +30 dias (solo reporta).

## Que NO se aplico
- Preguntas si/no en vez de la regla 76 (va contra la autonomia). Memoria de ChatGPT/Gemini. Molde de pedido largo.
- API por lotes: no conviene; las tareas corren con la suscripcion (`claude -p` / lanzar-trabajador, sin API key) y Batch cobra por token, tarda hasta 24 h por pedido y no corre los scripts locales entre turnos (doc oficial platform.claude.com batch-processing).
- Preparar manana: NO (Franco 2026-12-11: va contra la vision de que Claude haga todo solo, en loop, sin que Franco diga que hacer).

## Riesgos abiertos
- 9 skills del kit en ~/.claude/skills (fuera de git) tienen lineas nuevas: respaldadas en _respaldo-lineas-kit/ y `reponer-lineas-kit.py reponer` las repone tras /actualizar.
- Las 10 entradas del set de evaluacion las armo Claude con datos reales; primera corrida de cada rutina sin ver todavia.
