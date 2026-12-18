---
type: nota
created: 2026-11-22
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-21 (modelar + lanzar Lettura Fluida IT); medido sobre el transcript del chat y _staging/lectura-fluida-it"
---

# Ingenieria inversa: lanzamiento Lettura Fluida IT (2026-11-21)

## Punto clave
La oferta salio completa y activa (1-1-3, 15 USD/dia, inicio 2026-11-22 00:00 IT), pero ~16 h se fueron esperando por APIMart sin saldo y el chat se compacto 8 veces. El costo grande no fue crear: fue un bloqueo de saldo que no se detecto al inicio y correcciones de congruencia/postcompra que un autochequeo del trabajador habria evitado.

## Medido (transcript 3a063357, extracto en _staging/lectura-fluida-it/ii/extracto.txt)
- Rango: 2026-11-21 02:29 UTC -> lanzada ~21:59 UTC (18:59 AR). Hueco sin avance 04:08 -> 20:06 UTC (~16 h) esperando a Franco tras el 402.
- Tokens del hilo principal: 45,2 M de cache leido, 3,1 M de cache creado, 144k de salida. 8 compactaciones de contexto.
- Llamadas: 96 Bash, 38 Agent, 30 SendMessage, 9 ads_activate_entity. Agentes: 8 general-purpose, 4 ebook-constructor, 4 postcompra-auditor, 3 postcompra-constructor, 3 congruencia-auditor, 3 aprendiz, 2 landing-constructor, 2 landing-auditor, 2 creador-creativos, 1 c/u modelo-espia, oferta-investigador, portada-auditor, ebook-auditor-previo, meta-armador, meta-auditor, auditor-aprendizajes.
- 16 resultados con error: 6 del hook "IMAGENES FRENADAS", 5 de APIMart 402, 1 permiso denegado (clasificador), 2 de Chrome (pestana/locator del panel APIMart), 2 de estado.

## Linea de tiempo por etapa
| Etapa | Resultado | Vueltas |
|---|---|---|
| M Modelo (modelo-espia) | LISTO con huecos (ganchos y landing del competidor sin leer) | 1 |
| A Oferta | APROBAR congruencia | 1 |
| Pre-vuelo Meta | OK cuenta francia | 1 |
| Portada | APROBAR portada-auditor | 1 |
| B2 Ebook | 402 a las 3/22 imagenes -> puente IA Impultienda (job 18072) -> Franco recargo -> rehecho con APIMart 28 pag, 22 img, ~0,33 USD, APROBAR | 3 |
| C Impul Pay + Pixel + CAPI | OK, 1 pixel en tienda | 1 |
| Videos | video-auditor BLOQUEAR (paginas del ebook puente, B-roll propio, VIGENTES.json) -> APROBAR | 2 |
| Congruencia | CORREGIR: 8 productos bono/bump/upsell, valores de bonos checkout 10/7/6 vs landing 15/17/12, variante B 80% en vez de -75%, copy V2 | 2 |
| Postcompra | BLOQUEAR: variante B sin juego (paso a ruleta), precios fijos en vez de tokens, signo % | 2 |
| Meta | borrador -> meta-auditor APROBAR -> ACTIVE; casi se borran 2 order bumps pasados como "sobrantes" | 1 |
| Landing post-lanzamiento | Franco vio la portada del bloque oferta descentrada (img sin margin auto) | 1 extra |

## Que salio bien
- Modelar + lanzar en un solo chat, cero preguntas a Franco salvo el saldo.
- Pixel propio + CAPI + Impul Pay resueltos solos via Chrome de trabajo.
- Sellos y chequeo-lanzamiento en verde antes de activar (rojo a las 18:54, verde 18:59).
- El aviso "4 persone" (orden de Franco) publicado y verificado por curl.

## Errores y causa raiz
| Error | Causa raiz | Arreglo |
|---|---|---|
| APIMart 402, 16 h parado | no hay chequeo de saldo antes de la etapa B; la clave era de otra cuenta | SKILL lanzar-oferta paso 3b (aplicado) |
| Ebook por IA de Impultienda y despues rehecho | plan B tomado como entrega; arrastro paginas malas al video | 3b: el puente se marca para rehacer (aplicado) |
| video-auditor BLOQUEAR | videos con paginas del ebook puente; VIGENTES.json no actualizado | ya cubierto por regla de VIGENTES (II Fegato); falta: videos solo despues del ebook APROBADO |
| congruencia CORREGIR (8 productos, valores bonos, -75%, copy) | cada constructor no cruza su pieza contra la ficha maestra antes de entregar; el valor del bono en checkout no lo edita el conector | propuesta 2 |
| postcompra BLOQUEAR | precios escritos a mano; variante B sin juego | postcompra-constructor CERO PRECIOS FIJOS (aplicado) |
| guardar_html denegado al subagente | permiso de MCP no autorizado para subagentes | 3b: lo publica el orquestador (aplicado); propuesta 4 |
| 2 order bumps casi borrados | el orquestador paso IDs de Impultienda como sobrantes de Meta | meta-armador SOLO META (aplicado) |
| Portada descentrada | img inline sin display:block/margin auto | landing-constructor IMAGEN CENTRADA (aplicado) |
| Hook IMAGENES FRENADAS x6 | se dispara por mencionar el script de imagenes aunque solo se consulte saldo | propuesta 5 |

## Top mejoras (archivo exacto)
1. Pre-vuelo de saldo APIMart + permisos MCP al inicio — `~/.claude/skills/lanzar-oferta/SKILL.md` paso 3b. APLICADO.
2. Autochequeo de congruencia del trabajador contra `ficha-maestra.md` (precio -75%, valores de bonos iguales en landing y checkout, 3 bumps, idioma de cada producto) antes de llamar a congruencia-auditor — `.claude/agents/landing-constructor.md` y `postcompra-constructor.md`. PROPUESTA (script `herramientas/autochequeo-congruencia.py`).
3. Postcompra solo con tokens y juego en la variante B — `.claude/agents/postcompra-constructor.md`. APLICADO.
4. Permiso permanente para `impultienda_guardar_html` y `guardar_html_postcompra` en subagentes — `.claude/settings.json` (allow). PROPUESTA (toca configuracion: la decide Franco).
5. Hook de imagenes: no frenar comandos de solo lectura (balance, grep) — hook en `~/herramientas` que emite "IMAGENES FRENADAS". PROPUESTA.
6. Barrido de Meta acotado a entidades de Meta — `.claude/agents/meta-armador.md`. APLICADO.
7. Imagen centrada en landing — `.claude/agents/landing-constructor.md`. APLICADO.
8. Videos recien con ebook APROBADO (no el puente) y chat partido por etapa para no compactar 8 veces — `SKILL.md` lanzar-oferta (orden de etapas). PROPUESTA.

## Resultado
Campana <ID> + conjunto + 3 anuncios ACTIVE en cuenta francia, 15 USD/dia. Tienda lettura-fluida-bambini con 1 pixel + CAPI, ebook APIMart aprobado, postcompra A/B caja vs ruleta.
