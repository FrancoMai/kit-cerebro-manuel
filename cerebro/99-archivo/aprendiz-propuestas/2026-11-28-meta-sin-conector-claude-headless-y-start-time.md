> CONTRADICHA 2026-12-02: nunca usar flags de permisos en claude -p; ver 2026-12-02-trabajador-claude-p-sin-flags-de-permisos.md

# Propuesta aprendiz 2026-11-28 - MCP no carga: claude -p headless; start_time y turno de Meta

Accion: ADD (grep INDEX "headless|1487057|quien toma Meta": sin match de esto). Recurrencia: 1ra vez.

Senal: el chat o un subagente (meta-armador) devuelve SIN CONECTOR (no aparecen tools de Meta/Impultienda); o meta_ads.py da 1885183 al crear anuncios.
Causa raiz: los MCP pueden no cargar en una sesion y meta_ads.py (app en desarrollo) no crea anuncios ni ve borradores del conector.

## Leccion (02-notas no; 04-lecciones/2026-11-28-meta-sin-conector-usar-claude-headless.md)
---
type: leccion
created: 2026-11-28
tags: [meta-ads, cerebro-ia]
status: activa
moc: moc-meta-ads
---
# Sin conector MCP: claude -p headless
## Punto clave
Si Meta/Impultienda MCP no cargan, no frenar ni reintentar igual: correr `~/.local/bin/claude.exe -p "<prompt>" < /dev/null`, que si trae los conectores.
## Que hacer
- meta_ads.py sirve para campana, conjunto y subir videos/imagenes; NO para crear anuncios (1885183) y lo que crea no es borrador del conector.
- Conjunto creado PAUSED por Graph: start_time no se edita al activar (1487057). Si se activa ya, fijar start_time al crear o crear el conjunto justo antes de activar.
- Error 613 frena meta_ads.py ~30 min: seguir con otra via, no reintentar.
- Antes de tocar una campana: anotar en estado.md de la oferta "Meta: <chat-id> desde HH:MM"; si otro chat la tiene, no tocar (caso: 2 chats, 4 ads staged duplicados).
- Caso (ejemplo): clon de una oferta en un mercado nuevo, 2026-11-28.

## Linea INDEX
- [meta-ads] Tools MCP de Meta/Impultienda no cargan (SIN CONECTOR): usar claude -p headless; meta_ads.py no crea anuncios; start_time al crear; anotar turno en estado.md -> [[2026-11-28-meta-sin-conector-usar-claude-headless]]

## Linea checklist (<=220, sin oferta)
- 2026-11-28 meta-armador: sin tools MCP, usar claude -p headless; fijar start_time al crear el conjunto; anotar en estado.md que chat toma Meta antes de tocar. [[2026-11-28-meta-sin-conector-usar-claude-headless]]

## Parche (agente meta-armador.md, seccion Paso 0, al final)
"Si no ves tools de Meta/Impultienda: no devolver SIN CONECTOR; ejecutar el trabajo via claude -p headless. Antes de tocar la campana, anotar el turno en estado.md."
