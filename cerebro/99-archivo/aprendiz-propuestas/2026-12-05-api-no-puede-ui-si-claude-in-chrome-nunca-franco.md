# Propuesta aprendiz 2026-12-05 (SUPERSEDE de la version anterior de este archivo): anuncio de cero sin enhance_cta y standard_enhancements verificado

Accion: SUPERSEDE + UPDATE (moldes). La version anterior ("API no puede, UI si = Claude in Chrome") queda DESCARTADA por Franco: "no es viable". Se sacrifica enhance_cta.
Recurrencia: 3ra vez de "mejora IA prendida que la lectura de advantage_plus_creative_enhancements no muestra" (11-30 standard_enhancements, 12-02 multianunciante, 12-05 argumentos de venta). 3 strikes = compuerta en script (blindaje_meta.py), no agente nuevo.

## Senal de deteccion
Se arma un anuncio de cero por MCP ads_create_ad inline, o se ve en la UI "Generacion de texto de contenido Advantage+ (argumentos de venta)" prendida aunque los text_* figuren OPT_OUT.

## Causa raiz
Pedir enhance_cta OPT_IN en ads_create_ad inline hace que Meta guarde standard_enhancements OPT_IN (prende argumentos de venta y otras) y el agente verifico solo los text_*, no standard_enhancements.

## Leccion propuesta (04-lecciones/2026-12-05-meta-anuncio-de-cero-sin-enhance-cta-verificar-standard-enhancements.md)
```
---
type: leccion
created: 2026-12-05
tags: [meta-ads]
status: validada
moc: pendiente
source: "Franco, correccion 2026-12-05"
---
# Meta: anuncio de cero sin enhance_cta y standard_enhancements verificado

## Punto clave
En ads_create_ad inline, pedir enhance_cta OPT_IN hace que Meta guarde standard_enhancements OPT_IN (prende "argumentos de venta" aunque los text_* digan OPT_OUT). Se sacrifica enhance_cta: solo inline_comment OPT_IN. Nada de Claude in Chrome para mejoras IA.

## Accion
1. Payload: enhance_cta OPT_OUT, inline_comment OPT_IN, text_generation y todo text_* OPT_OUT explicitos, standard_enhancements OPT_OUT.
2. Tras crear y tras publicar: Graph GET creativo fields=degrees_of_freedom_spec,asset_feed_spec; standard_enhancements OPT_IN = borrar y rehacer (regla 65).
3. Nunca prender ni arreglar mejoras IA por la UI ni pedirselo a Franco.

Caso: Italia BIDCAP CP2 de cero por MCP con enhance_cta pedido: API mostraba text_* OPT_OUT, la UI mostraba argumentos de venta prendidos.
```

## Linea de INDEX
- [meta-ads] **Anuncio de cero por MCP inline** -> enhance_cta OPT_OUT, solo inline_comment; verificar por Graph standard_enhancements != OPT_IN; nada de Claude in Chrome [[2026-12-05-meta-anuncio-de-cero-sin-enhance-cta-verificar-standard-enhancements]]

## Linea de checklist (reglas-de-franco-para-agentes.md, Checklist aprendido) (196 car.)
- 2026-12-05 | meta-armador, meta-auditor, meta-vigia | Anuncio de cero: enhance_cta OPT_OUT, solo inline_comment; verifica por Graph que standard_enhancements no este OPT_IN. [[2026-12-05-meta-anuncio-de-cero-sin-enhance-cta-verificar-standard-enhancements]]

## Moldes a cambiar
`propagar-regla.py buscar enhance_cta` -> moldes que dicen otra cosa:
1. .claude/agents/meta-armador.md L108, reemplazar desde "solo enhance_cta e inline_comment" hasta el final por: "solo inline_comment OPT_IN; enhance_cta, text_generation y todo text_* OPT_OUT explicitos (pedir enhance_cta prende standard_enhancements). Verificar por Graph standard_enhancements != OPT_IN. Nada de Claude in Chrome (Franco 2026-12-05). POST ID: igual que antes."
2. .claude/agents/meta-armador.md L95: "SOLO enhance_cta + inline_comment" -> "SOLO inline_comment (enhance_cta OPT_OUT desde 2026-12-05)".
3. .claude/agents/meta-vigia.md L48 y meta-auditor.md L59, L65, L66: mismo texto que 1; el auditor BLOQUEA si standard_enhancements o enhance_cta OPT_IN.
4. ~/.claude/skills/lanzar-oferta/SKILL.md L294 y .claude/skills/clonar-oferta/SKILL.md L125, L174: "enhance_cta + inline_comment" -> "solo inline_comment (enhance_cta OPT_OUT)".
5. herramientas/blindaje_meta.py L7, arreglar-mejoras-ia.py L21, fix-multianunciante.py L4/75/81/94: MEJORAS_PERMITIDAS = ("inline_comment",); quitar la linea que pone enhance_cta OPT_IN (L81 fix-multianunciante, L65 blindaje). Compuerta: OPT_IN en standard_enhancements = excepcion.
6. memory/feedback-mejoras-ia-receta-ui-y-tienda.md L11 y L34: "SOLO enhance_cta + inline_comment" -> "SOLO inline_comment (enhance_cta sacrificado 2026-12-05)"; L36/L40 sumar: "pedir enhance_cta en inline = standard_enhancements OPT_IN (argumentos de venta); no se pide".
7. CLAUDE.md, MEMORY.md: sin cambios (no nombran enhance_cta).
Patron viejo para `propagar-regla.py viejo`: "enhance_cta + inline_comment", "enhance_cta e inline_comment", "Claude in Chrome en el Administrador (de dia, pocas acciones)".
