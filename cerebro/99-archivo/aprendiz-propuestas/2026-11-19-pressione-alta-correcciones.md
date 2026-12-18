# Propuesta aprendiz 2026-11-19: correcciones de Franco (caso Pressione Alta IT)
Fuente: correccion de Franco 2026-11-19. Accion global: ADD 1 leccion (landing+promesa+video+Meta) y UPDATE de payload-dorado (candado de mejoras IA). Recurrencia: punto 8 = 3+ strikes -> checklist dentro de meta-armador y meta-auditor + candado en script.

## Senal de deteccion
Armas o auditas promesa, portada, landing, videos o conjunto Meta de una oferta nueva.

## Causa raiz (una frase)
Los auditores verificaban presencia de piezas (hay promesa, hay carrusel, hay mejoras IA en el payload) y no su contenido real (promesa concreta, solo paginas interiores, mejoras prendidas en el AD, hora 00:00 en el numero).

## Leccion propuesta: 04-lecciones/2026-11-19-landing-promesa-video-meta-verificar-contenido-no-presencia.md
---
type: leccion
created: 2026-11-19
tags: [productos-digitales, meta-ads]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-19"
---
# Promesa concreta, landing limpia, videos congruentes y Meta verificado en el AD
## Punto clave
Se audita el contenido real, no la presencia de la pieza. Ejemplo: en una oferta de presion alta la promesa salio abstracta, el carrusel mezclo presentacion, la hora del conjunto quedo 09:00 y las mejoras IA apagadas (3ra vez).
## Accion
1. Promesa de landing y portada: dolor directo + resultado tangible con numero o plazo. Nunca abstracta.
2. Carrusel = SOLO paginas interiores del libro. Presentacion = seccion aparte con portada y boton.
3. Nunca imagen suelta antes de bonos. Verificar la landing a 390px antes de aprobar.
4. Imagen bajo la promesa e imagen de presentacion = la misma portada recortada SIN fondo.
5. B-roll y ganchos congruentes con lo que se vende (recetas -> ganchos de recetas).
6. Conjunto Meta: hora de inicio 00:00 en el numero, sin importar la zona de la cuenta.
7. Mejoras IA: ads_update_entity del AD con {"advantage_plus_creative_defaults":"OFF","advantage_plus_creative_features":["enhance_cta","inline_comment"]}; verificar con ads_get_creatives [advantage_plus_creative_enhancements]. degrees_of_freedom_spec del creativo NO las prende.

## Linea de INDEX (area productos-digitales / meta-ads)
- [productos-digitales] Armas/auditas promesa, landing, video o conjunto Meta -> promesa con numero/plazo; carrusel solo interiores; presentacion aparte; portada sin fondo; 390px; ganchos congruentes; inicio 00:00; mejoras IA por update del AD y verificadas -> [[2026-11-19-landing-promesa-video-meta-verificar-contenido-no-presencia]]

## Lineas de checklist (02-notas/reglas-de-franco-para-agentes.md, todas <=220 chars)
- 2026-11-19 | oferta-investigador, ebook-constructor, landing-constructor, congruencia-auditor, portada-auditor | Escribi la promesa directa al dolor con resultado tangible (numero o plazo); abstracta = CORREGIR. [[2026-11-19-landing-promesa-video-meta-verificar-contenido-no-presencia]]
- 2026-11-19 | landing-constructor, landing-auditor | Carrusel solo con paginas interiores del libro; presentacion en seccion aparte con portada y boton; nunca imagen suelta antes de bonos. [[mismo]]
- 2026-11-19 | landing-constructor, landing-auditor | Imagen bajo la promesa y de presentacion = misma portada recortada sin fondo; verificar la landing a 390px antes de aprobar. [[mismo]]
- 2026-11-19 | creador-creativos, video-auditor | B-roll y ganchos virales del mismo tema que se vende (recetas -> ganchos de recetas); incongruente = BLOQUEAR. [[mismo]]
- 2026-11-19 | meta-armador, meta-auditor | Inicio del conjunto siempre 00:00 en el numero, sin importar la zona horaria de la cuenta. [[mismo]]
- 2026-11-19 | meta-armador, meta-auditor | Mejoras IA solo via ads_update_entity del AD (enhance_cta, inline_comment) y verificadas en ads_get_creatives; nunca en degrees_of_freedom_spec. [[payload-dorado-anuncio-meta]]

## Parches a agentes/skills (no aplicados)
- .claude/agents/meta-armador.md, seccion checklist de cierre: agregar pasos "start_time = manana T00:00:00 (verificar el numero leido, no la zona)" y "tras crear cada ad: ads_update_entity con advantage_plus_creative_features; leer ads_get_creatives; si alguna != OPT_IN, repetir antes de seguir".
- .claude/agents/meta-auditor.md, compuertas: BLOQUEAR si start_time no termina en T00:00 o si enhance_cta/inline_comment no figuran OPT_IN en advantage_plus_creative_enhancements de cada anuncio.
- ~/herramientas/chequeo-lanzamiento.py (candado): por cada ad de la campana leer advantage_plus_creative_enhancements y start_time del adset; exit 1 si falta OPT_IN o la hora != 00:00.
- .claude/agents/landing-auditor.md: render a 390px obligatorio; compuertas carrusel-solo-interiores, presentacion separada, nada suelto antes de bonos, portada sin fondo en promesa y presentacion.
- .claude/agents/landing-constructor.md y oferta-investigador.md / ebook-constructor.md: regla de promesa concreta (numero/plazo) y portada recortada sin fondo.
- .claude/agents/congruencia-auditor.md y portada-auditor.md: CORREGIR promesa sin numero/plazo.
- .claude/agents/creador-creativos.md y video-auditor.md: compuerta de congruencia tema-gancho-B-roll con lo que se vende.
