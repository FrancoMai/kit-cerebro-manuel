# Propuesta aprendiz 2026-11-28: vigia desde chat principal y clon sin avisos resolubles

Senal: un worker `claude -p` (molde worker-clon.txt) lanza meta-vigia en segundo plano; o un cierre de clon trae "SIN VERIFICAR" o "AVISO".
Causa raiz: el vigia vivia dentro de un proceso que termina, y el cierre acepto como entrega pasos resolubles por via automatica.
Accion: ADD (leccion) + UPDATE (worker-clon.txt, skill clonar-oferta cierre). Recurrencia: 1ra del vigia; SIN VERIFICAR por firecrawl ya tenia regla (FIRECRAWL en CLAUDE.md) = 2da.

## Leccion propuesta: 04-lecciones/2026-11-28-vigia-desde-chat-principal-y-clon-sin-avisos.md
---
type: leccion
created: 2026-11-28
tags: [productos-digitales, meta-ads]
status: activa
moc: moc-productos-digitales
---
# El vigia lo lanza el chat principal y un clon no se entrega con avisos resolubles
## Punto clave
Un agente en segundo plano muere cuando termina el worker `claude -p` que lo lanzo: nadie avisa que los anuncios quedaron programados. El vigia lo lanza el chat principal (o un proceso aparte que escribe ADS-<PAIS> en estado.md) y el chat espera esa marca con until grep y avisa a Franco.
Un clon no se entrega con SIN VERIFICAR ni AVISO que Claude puede resolver: firecrawl sin creditos = firecrawl-rotar.py; diferencia de funnel con el original = corregir por panel en el Chrome de trabajo.
## Accion
Worker: nunca Agent en segundo plano; dejar marca LISTO-ANUNCIOS. Chat principal: lanzar meta-vigia, esperar ADS-<PAIS>, avisar. Cierre: grep "SIN VERIFICAR|AVISO" = 0 salvo paso de cuenta de Franco.
Caso: clon S/O AR 2026-11-28.

## Linea INDEX (area productos-digitales)
- **Lanzas meta-vigia o cierras un clon** → vigia desde el chat principal, until grep ADS-<PAIS> y aviso; sin SIN VERIFICAR ni AVISO resoluble. [[2026-11-28-vigia-desde-chat-principal-y-clon-sin-avisos]]

## Linea checklist (<=220)
2026-11-28 | clonar-oferta | Lanza meta-vigia desde el chat principal, no en un worker; espera ADS-<PAIS> y avisa; cierre sin AVISO resoluble. [[2026-11-28-vigia-desde-chat-principal-y-clon-sin-avisos]]

## Parches
- worker-clon.txt, paso del vigia: reemplazar "lanzar meta-vigia en segundo plano" por "escribir LISTO-ANUNCIOS en estado.md; NO lanzar meta-vigia (lo lanza el chat principal)".
- skill clonar-oferta, cierre: agregar "grep -E 'SIN VERIFICAR|AVISO' estado.md = 0 (firecrawl: firecrawl-rotar.py; funnel distinto: panel en Chrome de trabajo) antes de entregar; el chat principal lanza meta-vigia y espera ADS-<PAIS>".
