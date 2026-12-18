# Propuesta aprendiz 2026-12-10: anuncio por object_story_id sin receta de mejoras IA

Accion: UPDATE (la regla ya existe en meta-armador L10/L100-108 y meta-auditor L10/L94-95; fallo el camino, no la regla). Recurrencia: 3er strike de "mejoras IA prendidas" (2026-11-20, 2026-12-02, 2026-12-10) = checklist dentro del agente, no agente nuevo.

## Senal de deteccion
Anuncios armados por un agente que no es meta-armador, o creados con object_story_id (post sin publicar), sin `payload-meta.py vivo` VERDE en el cierre.

## Causa raiz
El armado se hizo fuera de meta-armador (general-purpose) por la via post-id, que no pasa por blindaje_meta.py/meta_ads.py, y sin meta-auditor nadie leyo Meta en vivo.

## Leccion (archivo propuesto: 04-lecciones/2026-12-10-meta-post-id-tambien-lleva-receta-mejoras-ia.md)
---
type: leccion
created: 2026-12-10
tags: [meta-ads]
status: propuesta
moc: pendiente
---
# Anuncio por post id tambien lleva la receta de mejoras IA
## Punto clave
Todo anuncio, de cero o por object_story_id, lleva Lo mas destacado del sitio web y Coleccion (sa_collection) en OPT_OUT. Solo lo arma meta-armador con meta_ads.py/blindaje_meta.py y no esta listo sin `payload-meta.py vivo --campana <id>` VERDE + meta-auditor.
## Caso
2026-12-10, CP CEREBRO, prueba pagina nueva: un agente general-purpose subio 15 anuncios con post id; quedaron prendidos Lo mas destacado y Coleccion. Nadie corrio payload-meta.py vivo ni meta-auditor.
## Accion
Orquestador: armado de anuncios Meta = SIEMPRE agente meta-armador, nunca general-purpose. ROJO con campana sin arrancar = arreglar-mejoras-ia.py --anuncio <ids> --confirmar y re-correr vivo; campana ya gastando = regla CAMBIO MASIVO (avisar antes).

## Linea de INDEX
- Post id o armado fuera de meta-armador -> mejoras IA OPT_OUT + payload-meta.py vivo VERDE. [[2026-12-10-meta-post-id-tambien-lleva-receta-mejoras-ia]]

## Linea de checklist (<=220)
- 2026-12-10 meta-armador/meta-auditor: todo anuncio, tambien por object_story_id: Lo mas destacado y Coleccion OPT_OUT, verificado con payload-meta.py vivo VERDE antes de dar por listo. [[2026-12-10-meta-post-id-tambien-lleva-receta-mejoras-ia]]

## Moldes a cambiar
(`propagar-regla.py buscar object_story_id`)
1. .claude/agents/meta-armador.md L10 (MEJORAS IA, MECANICO): agregar al final: "Vale igual por object_story_id (post sin publicar): Lo mas destacado (website_media_spec MANUAL) y Coleccion (sa_collection) OPT_OUT. Sin vivo VERDE no hay 'listo' (2026-12-10)."
2. .claude/agents/meta-armador.md L114 (POST-PUBLICACION): agregar: "Rehecho con object_story_id = misma receta blindaje_meta.py y payload-meta.py vivo VERDE."
3. .claude/agents/meta-auditor.md L94: agregar: "Anuncios por object_story_id se auditan igual: si payload-meta.py vivo no corrio o da ROJO = BLOQUEAR (2026-12-10)."
4. .claude/skills/lanzar-oferta/SKILL.md L259: tras "object_story_id + url_tags" agregar "+ receta mejoras IA (Lo mas destacado y Coleccion OPT_OUT) por meta-armador; cierre payload-meta.py vivo VERDE + meta-auditor".
5. 02-notas/checklist-preivuelo-lanzamiento.md L54: agregar "+ Lo mas destacado y Coleccion OPT_OUT verificados con payload-meta.py vivo".
6. Orquestador (CLAUDE.md regla CAMBIO MASIVO... "verificados en cada campana"): sin cambio de texto; ya lo exige. Opcional hook: hook-armado-meta.py rechaza POST /ads con creative.object_story_id si no paso por meta_ads.py (a evaluar).
Patron viejo para `propagar-regla.py viejo`: ninguno (no hay texto que diga lo contrario; el hueco fue de camino).
