---
type: propuesta-aprendiz
created: 2026-11-11
tags: [cerebro-ia]
status: propuesta
moc: moc-cerebro-ia
---

# Propuesta: contador de pendientes y Paso 0 sin Bash

## Senal de deteccion
- sintesis-cerebro.py contaba los diarios de 01-diario como capturas pendientes: falso positivo permanente.
- validar-agentes.py marcaba roto a auditor-aprendizajes por falta de Paso 0, aunque el agente no tiene Bash.
- Correccion de Franco (2026-11-11): texto recibido cortado ("Uno, ese de que no esta la carpeta o faltan co..."). No alcanza para saber que carpeta falta. No se inventa el caso: Franco debe confirmar cual carpeta.

## Causa raiz
Un contador o validador que no se ata a la definicion del vault (00-inbox = capturas crudas) y un agente sin Bash que el validador exige cumplir igual que a los que lo tienen.

## Leccion (para 04-lecciones, si sale PASA)
---
type: leccion
created: 2026-11-11
tags: [cerebro-ia]
status: validada
moc: moc-cerebro-ia
---
# Contador de pendientes solo sobre la fuente que define el vault

## Punto clave
Antes de actuar sobre un "pendiente" o una alarma de un script de sintesis o validador, verifica que cuenta la carpeta que CLAUDE.md define para ese concepto. Captura cruda = 00-inbox. 01-diario es inbox del dia, no pendiente. Un agente sin Bash cumple el Paso 0 con sus Grep a INDEX y reglas, no con el script.

## Accion
1. Ante una alarma de sintesis-cerebro.py, lista la carpeta que cuenta el script y comparala con la definicion de CLAUDE.md antes de destilar nada.
2. Si la alarma es falsa, corrige el script (ya hecho: cuenta solo 00-inbox) y no crees notas ni commits por ella.
3. Agentes sin Bash: su Paso 0 es Grep a 04-lecciones/INDEX.md y 02-notas/reglas-de-franco-para-agentes.md. Validar-agentes.py debe aceptar esa linea (ya agregada en auditor-aprendizajes).

## Linea de INDEX (si ADD)
- **Estas por actuar sobre un pendiente de sintesis-cerebro o un "roto" de validar-agentes** → [Contador o validador marca pendientes o agentes rotos] contrasta contra la definicion de CLAUDE.md antes de actuar; sin Bash el Paso 0 son Grep. [[2026-11-11-contador-pendientes-y-paso0-sin-bash]]

## Linea de checklist (si aplica, agente: cerebro-ia / sintesis)
- 2026-11-11 | sintesis-cerebro y validar-agentes | Antes de destilar un pendiente, contar solo la carpeta que define CLAUDE.md; agente sin Bash cumple Paso 0 con Grep. [[2026-11-11-contador-pendientes-y-paso0-sin-bash]] (220 caracteres aprox.)

## Parche exacto
- ~/herramientas/sintesis-cerebro.py, linea 30: ya cambiado a `glob.glob(B + '/00-inbox/*.md')`. Sin mas parche.
- .claude/agents/auditor-aprendizajes.md, seccion "Paso 0", linea 11: ya agregada. Sin mas parche.

## Accion
ADD (recurrencia: 1 vez en esta sesion; el caso de la carpeta faltante queda pendiente de confirmar con Franco). Si Franco confirma que la carpeta faltante es otra causa, se abre propuesta aparte.

APRENDIZAJE: un contador o validador solo vale si cuenta la carpeta que el vault define para ese concepto; un agente sin Bash cumple el Paso 0 con Grep, no con el script.
