---
type: propuesta-aprendiz
created: 2026-11-25
tags: [cerebro-ia, meta-ads]
status: propuesta
moc: moc-cerebro-ia
---
# Propuesta: auditores dentro de claude -p no van en segundo plano

Accion: ADD (grep BG_WAIT / run_in_background en INDEX y lecciones = 0 matches). Recurrencia: 1ra vez.

Senal: worker `claude -p` lanza auditores como Agent en segundo plano y el log dice "Background tasks still running 10m... stopping them"; auditor sin veredicto.
Causa raiz: en modo `claude -p` las tareas en segundo plano se matan a los 10 min tras el ultimo turno, y el worker las lanzo asi.

## Leccion propuesta: 04-lecciones/2026-11-25-claude-p-auditores-en-primer-plano.md
---
type: leccion
created: 2026-11-25
tags: [cerebro-ia, meta-ads]
status: activa
moc: moc-cerebro-ia
---
# En claude -p los auditores van en primer plano

## Punto clave
En un worker `claude -p`, todo Agent que tiene que devolver veredicto (auditores) va con run_in_background=false,
o el worker exporta CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0. Si no, Claude Code los corta a los 10 min y no hay veredicto.
Y la fila de registro-pruebas-meta-ads se escribe al crear el borrador, no despues: meta-auditor la exige.

Accion: antes de lanzar auditores desde claude -p, primer plano. Al crear borrador Meta, fila del registro en el mismo paso.
Ejemplo: clon Dinamarca 2026-11-25, clon-auditor muerto a los 10 min, hubo que relanzar.

## Linea de INDEX (cerebro-ia)
- Worker claude -p con auditores en segundo plano / "Background tasks still running 10m" -> run_in_background=false o CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 [[2026-11-25-claude-p-auditores-en-primer-plano]]

## Linea de checklist (<=220)
- 2026-11-25 orquestadores/clonar-oferta: en claude -p lanzar auditores con run_in_background=false; fila de registro-pruebas al crear el borrador. [[2026-11-25-claude-p-auditores-en-primer-plano]]

## Parche
- meta-armador, linea 47: "Registrar la prueba en registro-pruebas-meta-ads EN EL MISMO PASO en que se crea el borrador, antes de llamar a meta-auditor".
- skill clonar-oferta, seccion de auditoria: "Si corre en claude -p: auditores con run_in_background=false (o exportar CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0)".
