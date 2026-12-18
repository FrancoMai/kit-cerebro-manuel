---
type: leccion
created: 2026-11-19
tags: [cerebro-ia]
status: propuesta
moc: moc-cerebro-ia
---
# Todo aprendizaje se guarda donde se PRODUCE la pieza y en el auditor

Senal: Franco pide "guarda/aprende/no repitas X" y el agente solo escribe memoria o auditor.
Causa raiz: se guarda donde se detecta (auditor/memoria), no donde se fabrica; el creador no lo lee, falla la 1ra vez y se rehace (tokens x2).

## Punto clave
Cada aprendizaje va en el agente/skill/hook que PRODUCE (constructor, creador, skill) Y en el auditor que verifica. Memoria sola no cuenta.

Accion (orden fijo, antes de decir "guardado"):
1. `grep -ril <palabra clave> .claude/agents ~/.claude/skills .claude/hooks`: listar donde produce y donde audita.
2. Escribir la regla en imperativo en el productor primero, luego en el auditor (como chequeo medible).
3. Verificar por grep que quedo en ambos y decirle a Franco las rutas exactas ("quedo en: A, B, C").
Si el productor ya la tiene: NOOP en ese lugar, mencionarlo.

Ejemplo verificado hoy: carrusel de landing automatico. Ya esta en `.claude/agents/landing-constructor.md` (linea 36), `landing-auditor.md` (6d), skills `maqueta-landing`, `desarme-completo`, `lanzar-oferta`, `meta-ads` e INDEX linea 85. Ese caso esta bien; el fallo es de proceso general.

## Linea de INDEX
- [cerebro-ia] Franco pide guardar/aprender una regla -> escribirla primero en el agente/skill/hook que PRODUCE la pieza y luego en el auditor; grep de ambos y decirle a Franco donde quedo; solo memoria = fallo. [[2026-11-19-aprendizaje-va-donde-se-produce-y-en-el-auditor]]

## Checklist (<=220)
2026-11-19 | aprendiz y todo agente | Al guardar una regla: escribirla en el agente/skill que PRODUCE la pieza y en el auditor, verificar con grep y decir a Franco las rutas. [[2026-11-19-aprendizaje-va-donde-se-produce-y-en-el-auditor]]

## Parche
Agente aprendiz, seccion "Que hacer", paso 2: agregar "la propuesta lista los archivos productor + auditor + skill donde se aplica (resultado de grep)". Recurrencia: ya existe en reglas-de-franco ("6 ubicaciones") y no se cumplio; si pasa de nuevo, es el 3er strike: hook que bloquee guardar sin productor.

Accion: UPDATE (refuerza regla "6 ubicaciones" de reglas-de-franco-para-agentes; nueva linea de INDEX)
