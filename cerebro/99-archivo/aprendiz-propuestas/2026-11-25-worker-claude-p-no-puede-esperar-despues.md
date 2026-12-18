---
type: propuesta-aprendiz
created: 2026-11-25
tags: [cerebro-ia, productos-digitales]
status: pendiente-auditor
moc: pendiente
---
# Propuesta: un worker claude -p no puede "esperar despues"

Accion: ADD leccion + UPDATE skill clonar-oferta (seccion Trampas). Recurrencia: 2da vez (clon DK y clon FI, 2026-11-25). Una mas = checklist dentro del molde worker-clon.txt.

## Senal de deteccion
Un worker `claude -p` cierra diciendo "lo hago cuando este X" / "la linea final la escribo cuando termine" y su proceso ya termino.

## Causa raiz
Un `claude -p` muere al dar su respuesta final: no queda nadie para la espera prometida.

## Leccion propuesta (04-lecciones/2026-11-25-worker-claude-p-no-puede-esperar-despues.md)
---
type: leccion
created: 2026-11-25
tags: [cerebro-ia, productos-digitales]
status: activa
moc: moc-cerebro-ia
---
# Un worker claude -p no puede esperar despues

## Punto clave
Un `claude -p` termina al responder. Si su tarea depende de algo lento (cola de generar_ebook, libro principal, render),
la espera va DENTRO del worker como bucle Bash con sondeo y tope, o el orquestador lanza un worker nuevo cuando ve la
linea de listo (ej. LIBROS-DA: OK). Prohibido cerrar con "lo cargo cuando este".

## Accion
- Prompt de todo worker: "No termines con pasos futuros: espera con bucle Bash (sondeo cada 60 s, tope 40 min) o escribi PENDIENTE:<paso> en el log".
- Orquestador: si el log trae PENDIENTE: o falta la linea final, lanza un worker nuevo solo para ese paso.
- El worker jefe no cierra hasta escribir en estado.md AUDITORES-X y META-X: ACTIVA; los auditores (clon-auditor, meta-auditor) corren DENTRO del worker.
- El chat principal espera con bucle until-grep sobre estado.md, nunca pgrep (no existe en Git Bash).
- Al lanzar, una linea a Franco: los trabajadores corren aparte y no se ven en el panel de VS Code.
- Ejemplos: clon DK 2026-11-25 (worker de libros cerro sin cargar el entregable); clon FI 2026-11-25 (jefe cerro con "sigo yo", sin auditores; Franco penso que nada corria).

## Linea de INDEX (area cerebro-ia)
- Worker claude -p cierra con "lo hago cuando este X" -> espera en bucle Bash dentro del worker o worker nuevo del orquestador al ver LIBROS-DA: OK [[2026-11-25-worker-claude-p-no-puede-esperar-despues]]

## Linea de checklist (<=220)
- 2026-11-25 | orquestadores con claude -p | Worker no cierra antes de su linea final (espera en bucle Bash); chat espera con until-grep, no pgrep | [[2026-11-25-worker-claude-p-no-puede-esperar-despues]]

## Parche exacto
Skill clonar-oferta, SKILL.md, seccion "Trampas medidas (clon JP...)", agregar bullet tras linea 139 (Molde de orquestador):
- **Worker claude -p no espera despues:** muere al responder. Esperas (cola generar_ebook, libro principal) = bucle Bash con tope dentro del worker; si cierra con PENDIENTE: o sin linea final, el orquestador lanza otro worker para ese paso (clon DK 2026-11-25).
Mismo bullet en el molde worker-clon.txt (paso de libros): "no termines hasta ver el entregable cargado o escribir PENDIENTE:".
Molde worker-clon.txt, encabezado: "No termines tu turno hasta escribir AUDITORES-X y META-X: ACTIVA en estado.md; espera sub-workers con bucle sobre estado.md; nunca digas 'sigo despues'. Corre clon-auditor y meta-auditor vos."
SKILL.md, paso de lanzar el worker: "Espera con until grep -q 'META-X: ACTIVA' estado.md (no pgrep). Avisa a Franco en 1 linea que los procesos no se ven en el panel." 

APRENDIZAJE: un worker claude -p muere al responder: su prompt le prohibe cerrar antes de su artefacto final y el chat avisa que no se ve en el panel; un proceso que termina al responder no puede prometer pasos futuros; la espera va en bucle dentro o en un proceso nuevo disparado por senal.
