---
type: leccion
created: 2026-11-15
tags:
  - meta-ads
  - cerebro-ia
status: validada
moc: moc-meta-ads
source: "yo, sesion 2026-11-15 (correccion directa de Franco)"
---

# Campana subida a una cuenta que no es Francia

## Punto clave
- Error: una oferta (articulaciones, Italia) se subio a una cuenta publicitaria distinta de Francia.
- Regla: TODA campana, conjunto y anuncio nuevo va SOLO a la cuenta "francia", ID <ID>.
- Antes de cada ads_create_* se confirma el account_id con ads_get_ad_accounts. Si no coincide, no se sube.
- Lo ya subido queda como esta (decision de Franco, no se toca).

## Senal
Al armar o subir una campana nueva en Meta, cuando la cuenta destino no es francia (ESCALA GLOBAL, POLONIA, TESTEOS ARGENTINA, etc.).

## Que hacer
Verificar el account_id <ID> antes de crear. Si no coincide, frenar y no subir. Ver regla 60 en CLAUDE.md y [[feedback-cuenta-meta-solo-francia]].

## Por que
Franco: "nunca mas subas campanas a una CP que no sea la de Francia". Subirla a otra cuenta salio muy mal.

**Why:** orden explicita de Franco (2026-11-15).
**How to apply:** en cada skill o agente que cree campanas (meta-ads, lanzar-oferta, meta-armador), el paso 1 es confirmar la cuenta francia.
