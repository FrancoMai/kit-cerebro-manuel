# Propuesta 2026-12-04 | ACCION: ADD
Senal: trabajador de clon cierra turno con "espero al agente de Meta / apelo de dia" sin VEREDICTO-FINAL; el subagente Meta se corta por "ESPERA hasta N horas".
Causa raiz: se mando esperar horas dentro de un subagente y el orquestador cerro turno con un paso pendiente en vez de declarar veredicto.

---
type: leccion
created: 2026-12-04
tags: [meta-ads, ofertas]
status: activa
moc: pendiente
---
# Clon: sin esperas largas en subagentes y nunca cerrar sin VEREDICTO-FINAL
## Punto clave
Un subagente no sostiene esperas de horas. El orquestador lanza el agente de Meta SOLO con todas las marcas listas. Si queda un paso solo de dia (apelacion por Claude in Chrome), escribe `VEREDICTO-FINAL: NO LANZADA - <motivo exacto>` y no se queda quieto.
## Accion
1. Prohibido "ESPERA hasta N horas"/sleep largo en prompts de subagente (prompt-MT).
2. Antes de cerrar turno: estado.md con VEREDICTO-FINAL, o seguir trabajando.
3. armar.py no pone attribution_spec con VIEW_THROUGH ni ENGAGED_VIDEO_VIEW (Meta no deja editarla).
Caso: clon S/O Estonia, 2 anuncios DISAPPROVED por falso positivo de servicios financieros.

INDEX: clon-cierre-sin-veredicto | trabajador clon quieto o subagente cortado por esperas | lanzar Meta solo con marcas listas, paso de dia = VEREDICTO-FINAL NO LANZADA | [[2026-12-04-clon-orquestador-no-se-queda-quieto]]
CHECKLIST: 2026-12-04 | clonar-oferta | No pongas esperas largas en subagentes; sin marcas listas no lances Meta; cierra siempre con VEREDICTO-FINAL, NO LANZADA si falta un paso de dia. [[2026-12-04-clon-orquestador-no-se-queda-quieto]]

## Moldes a cambiar (propagar-regla.py buscar VEREDICTO-FINAL / VIEW_THROUGH: 6 moldes, 0 con VIEW_THROUGH)
- .claude/skills/clonar-oferta/SKILL.md ~l.204 y l.255: agregar "Nunca cierres turno sin VEREDICTO-FINAL; paso solo de dia (apelacion Chrome) = NO LANZADA con ese motivo. Sin esperas largas en subagentes; agente Meta solo con todas las marcas".
- .claude/skills/modelar-oferta/SKILL.md l.69 y lanzar-oferta/SKILL.md l.331: misma linea.
- herramientas/vigilar-trabajador.py l.84: sumar al mensaje "no cierres turno sin VEREDICTO-FINAL".
- _staging/oferta-sabiduria-oculta-hr/worker-clon.txt (molde): quitar esperas largas al Meta hijo.
- .claude/agents/meta-armador.md: "sin esperas de horas; si faltan marcas, devolve".
- armar.py (meta_ads.py): quitar attribution_spec VIEW_THROUGH/ENGAGED_VIDEO_VIEW; grep sin resultados en moldes, patron viejo: ninguno.
- reglas-de-franco-para-agentes.md: agregar la linea CHECKLIST.
