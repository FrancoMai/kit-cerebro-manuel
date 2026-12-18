# Propuesta 2026-11-17: compuerta sin herramienta de verificacion no puede bloquear

Accion: UPDATE (linea 15 de INDEX, "con auditor SIN VERIFICAR" deja de ser bloqueo) + ADD leccion nueva. Recurrencia: 3+ (compuertas sin evidencia: 2026-11-09 "no guardes como compuerta lo que no verificaste", 2026-11-14 lanzamiento a medias, 2026-11-17 Fegato) = causa raiz + checklist dentro de los agentes, NO agente nuevo.

## Senal de deteccion
Franco dijo "publica X" y el lanzamiento se frena porque un auditor reporta SIN VERIFICAR / NO PUDE LEER y el hook lo trata como bloqueo; Franco tiene que decir "sin auditor".

## Causa raiz
Se sumaron compuertas (11-12 a 11-17) sin darle al auditor la herramienta ni la evidencia para leerlas, y el hook convertia "no pude leer" en bloqueo.

## Leccion (archivo propuesto: 04-lecciones/2026-11-17-compuerta-sin-herramienta-de-verificacion-no-bloquea.md)
```
---
type: leccion
created: 2026-11-17
tags: [cerebro-ia, meta-ads]
status: activa
moc: moc-cerebro-ia
---
# Una compuerta que el auditor no puede leer no puede bloquear
## Punto clave
Toda compuerta nueva se agrega junto con la herramienta que la verifica. Si el auditor no pudo leer el dato, es ADVERTENCIA, no bloqueo; solo BLOQUEA lo que leyo y esta mal.
## Caso
Fegato IT (2026-11-17): meta-auditor y landing-auditor exigian checkout, portada, destination_spec y precio con IP Italia sin herramientas; el hook bloqueo por SIN VERIFICAR.
## Accion
1. Al crear/editar una compuerta: en el mismo cambio, dar al auditor la herramienta (Impultienda lectura, firecrawl_scrape, Bash) y un script de evidencia (~/herramientas/evidencia-oferta.py).
2. "No pude leer" = ADVERTENCIA en el informe; el hook no bloquea.
3. Constructores, checklist y HOT no piden OK de Franco; sintesis-cerebro marca items de HOT que frenen por OK de Franco.
4. Anuncios flexibles (asset_feed_spec) prohibidos en meta-armador y meta-auditor.
5. Auditores con model: sonnet.
```

## Linea de INDEX (area cerebro-ia, nueva)
- **Estás por agregar o endurecer una compuerta de auditor, o un auditor reporta SIN VERIFICAR / NO PUDE LEER** → la compuerta nace con su herramienta y script de evidencia; lo no leido es ADVERTENCIA, nunca bloqueo ni pedido de OK a Franco. [[2026-11-17-compuerta-sin-herramienta-de-verificacion-no-bloquea]]

## UPDATE linea 15 de INDEX
Reemplazar "ni con auditor SIN VERIFICAR" por "ni con un auditor que LEYO y encontro falla (lo SIN VERIFICAR es advertencia, ver [[2026-11-17-compuerta-sin-herramienta-de-verificacion-no-bloquea]])". Misma correccion en 04-lecciones/2026-11-14-lanzamiento-nunca-a-medias si dice SIN VERIFICAR = bloqueo.

## Linea de checklist (<=220 car.)
2026-11-17 | todo auditor y quien edite compuertas | Toda compuerta nueva trae su herramienta de lectura; lo que no pudiste leer es ADVERTENCIA, nunca bloqueo. [[2026-11-17-compuerta-sin-herramienta-de-verificacion-no-bloquea]]

## Parches de agentes
Ya aplicados segun el orquestador (auditores: Impultienda lectura + firecrawl_scrape + Bash; evidencia-oferta.py; hook sin bloqueo por SIN VERIFICAR). Pendiente verificar: validar-agentes.py y una llamada real del hook con un handback "no pude leer" (leccion hook-probar-con-llamada-real).

## Registro de pruebas Meta
No aplica (no es prueba de Meta).
