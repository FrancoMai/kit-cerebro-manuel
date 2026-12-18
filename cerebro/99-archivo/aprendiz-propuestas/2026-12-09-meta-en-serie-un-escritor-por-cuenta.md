# Propuesta aprendiz 2026-12-09: Meta en serie, un escritor por cuenta (+3 relacionadas)

Accion: UPDATE regla 54 + ADD 1 leccion (agrupa 1,3,4,5). Punto 2 = NOOP (ya arreglado en meta_ads.py).
Recurrencia: paralelo sin limite ya fallo antes (regla 54, 2026-11-11 era "paralelo"); 1ra vez del choque de cuota Meta. Sin agente nuevo.

## Senal de deteccion
Error 17/80004 "User request limit reached", auditor Meta SIN VERIFICAR, anuncios duplicados, error 3843057/1885183 tras activar, video reusado con paginas en otro idioma.

## Causa raiz
El orquestador trato la cuenta Meta como recurso paralelizable y dio por buenos anuncios/videos sin leer el artefacto real (issues_info, cuadros del video).

## Leccion (04-lecciones/2026-12-09-meta-en-serie-un-escritor-por-cuenta.md)
---
type: leccion
created: 2026-12-09
tags: [meta-ads]
status: propuesta
moc: pendiente
---
# Meta en serie: un solo agente escritor por cuenta
## Punto clave
Varios agentes Meta en paralelo sobre la misma cuenta agotan la cuota (codigo 17) y los auditores no pueden leer. Escritura Meta = 1 agente por cuenta, mercados en cola.
## Accion
- Mercados de una misma cuenta: preparar en paralelo (traduccion, videos, tienda); crear/activar en Meta EN SERIE.
- Cuota >=75% (x-business-use-case-usage) = esperar, no reintentar.
- Tras activar, leer issues_info y ad_review_feedback de cada anuncio; 3843057/1885183 = rehacer con creativo de object_story_spec/imagen subida, nunca post inline de app.
- Video reusado/clonado: video-auditor cuadro a cuadro buscando paginas o textos en otro idioma (regla CERO INGLES); miniatura no alcanza.
- Un script por mercado (nunca un armar.py compartido); sin loops en segundo plano; nunca matar procesos ajenos ni usar rm (regla 2).
Caso: renovacion de oferta escalada en 8 mercados, 2026-12-09.

## Linea de INDEX
- Varios agentes Meta a la vez / codigo 17 / duplicados / 3843057 tras activar -> Meta en serie, 1 escritor por cuenta, leer issues_info de cada anuncio, video-auditor cuadro a cuadro [[2026-12-09-meta-en-serie-un-escritor-por-cuenta]]

## Linea de checklist (<=220)
2026-12-09 | orquestador/meta-armador | Crear y activar en Meta en serie, un agente por cuenta; tras activar, leer issues_info de cada anuncio [[2026-12-09-meta-en-serie-un-escritor-por-cuenta]]

## Moldes a cambiar
1. CLAUDE.md:117 (regla 54), agregar al final: "EXCEPTO META (Franco 2026-12-09): escritura en Meta en serie, un solo agente por cuenta; paralelo solo lo que no toca Graph."
2. .claude/skills/lanzar-oferta/SKILL.md:33, sumar: "Meta (crear/activar) nunca en paralelo: un agente escritor por cuenta."
3. .claude/skills/clonar-oferta/SKILL.md:29, sumar: "Varios mercados: preparar en paralelo, subir a Meta en serie."
4. .claude/agents/meta-armador.md, seccion de cierre: "Tras activar, leer issues_info y ad_review_feedback de cada anuncio; error 3843057/1885183 = rehacer sin post inline."
5. .claude/agents/meta-auditor.md: "Chequear issues_info de cada anuncio activo; cualquier error = CORREGIR."
6. .claude/agents/video-auditor.md: "Video reusado/clonado: revisar cuadro a cuadro (1 cada 2 s) paginas del libro y nombres en el alfabeto/idioma del mercado."
7. _staging/oferta-renovacion-so-2026-12-09/brief-mercado.md (prompt de tarea): reemplazar el lanzado de 8 agentes en paralelo por cola en serie.
Patron viejo para `propagar-regla.py viejo`: "agentes Meta en paralelo" / "mercados en paralelo en Meta".
