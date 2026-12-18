---
type: propuesta-aprendiz
created: 2026-12-02
accion: UPDATE
status: aplicada-2026-12-02
recurrencia: 3 (regla guardada que no llega al molde que se ejecuta: 2026-11-30 regla-sin-script, 2026-12-02 regla-nueva-no-llega, hoy)
---
# Propuesta: mejoras IA de Meta blindadas en TODO camino de creacion + verificacion en vivo

## Senal de deteccion
Vas a crear/corregir anuncios por Graph API (meta_ads.py, trabajador, prompt de tarea) o vas a dar por verificada una campana con una frase en estado.md.

## Causa raiz
La proteccion contra mejoras IA vivia en un solo camino (hook del conector MCP) y en un chequeo manual cuya prueba era una frase escrita, no Meta leido en vivo.

## Leccion (UPDATE de 04-lecciones/2026-12-02-meta-multianunciante-ausente-es-prendido.md; agregar al final de "## Que hacer")
- Caso 2026-12-02: 6 anuncios nuevos en CP CEREBRO (2 ofertas RO) creados por Graph API salieron sin format_transformation_spec = Secuencia y Lo mas destacado PRENDIDOS; el hook solo cuidaba el conector MCP.
- Toda proteccion de Meta va en el punto por donde pasa TODO POST de creativo (blindaje_meta.py dentro de meta_ads._pedir), nunca en un solo camino.
- Prueba valida = `py -3 ~/herramientas/payload-meta.py vivo --campana <id>` en VERDE. Una frase en estado.md (META-VERIF) no prueba nada.

## Linea de INDEX (UPDATE de la linea 167, reemplazarla)
- [meta-ads] **Creas anuncio Meta (MCP o API)** -> multi_ads y format_transformation OPT_OUT; prueba = payload-meta.py vivo [[2026-12-02-meta-multianunciante-ausente-es-prendido]]

## Linea de checklist (<=220)
2026-12-02 | meta-armador, meta-auditor | Dar por verificado un anuncio SOLO con payload-meta.py vivo --campana <id> en VERDE; frase en estado.md no vale. [[2026-12-02-meta-multianunciante-ausente-es-prendido]]

## Moldes a cambiar (todavia dicen otra cosa; resultado de propagar-regla.py buscar)
1. `.claude/agents/meta-armador.md` linea 90: pide `payload-meta.py verificar <json>` y escribir "META-VERIF: ..." en estado.md -> reemplazar ese "Autochequeo: ..." por: "Autochequeo: `py -3 ~/herramientas/payload-meta.py vivo --campana <id>` en VERDE y anotar 'campana <id>' en estado.md (la frase META-VERIF ya no cuenta, 2026-12-02)."
2. `.claude/agents/meta-auditor.md` linea 63: flujo ads_get_creatives -> .json -> `verificar` (fields sin format_transformation_spec ni contextual_multi_ads) -> reemplazar por `payload-meta.py vivo --campana <id>`.
3. Misma frase "Verificar con payload-meta.py verificar pidiendo fields advantage_plus_creative_enhancements,degrees_of_freedom_spec,contextual_multi_ads" en: meta-armador l.95, meta-auditor l.91, meta-vigia l.37, 02-notas/payload-dorado-anuncio-meta.md l.109 -> cambiar por "Verificar con `payload-meta.py vivo --campana <id>` (lee tambien format_transformation_spec)".
4. `~/.claude/skills/lanzar-oferta/SKILL.md` linea 41: "`payload-meta.py verificar` en verde" -> "`payload-meta.py vivo --campana <id>` en verde".
5. `herramientas/payload-meta.py` linea 286 (print de ayuda): sigue sugiriendo guardar .json y `verificar`; dejar solo la linea 287 (vivo).
6. `02-notas/ficha-lanzamiento-vigente.md`: no menciona mejoras IA ni Secuencia/Lo mas destacado. Agregar 1 linea: "Anuncios: multianunciante, Secuencia y Lo mas destacado OPT_OUT (blindaje_meta.py); prueba = payload-meta.py vivo --campana <id> en VERDE."
Sin cambios (ya dicen vivo): meta-armador l.18, meta-auditor l.33, clonar-oferta l.140, lanzar-oferta l.112, chequeo-lanzamiento.py, ampliacion-idioma y bidcap-ejecutor prompts. modelar-oferta delega en lanzar-oferta.
Despues de aplicar: `propagar-regla.py viejo "payload-meta.py verificar"` (patron descartado) y `cerrar`.

## Recurrencia
3ra vez de la misma causa (regla guardada que no llega al molde). Respuesta ya aplicada en el chat: propagar-regla.py + candado en hook-garantias-agentes.py stop. No hace falta agente nuevo.
