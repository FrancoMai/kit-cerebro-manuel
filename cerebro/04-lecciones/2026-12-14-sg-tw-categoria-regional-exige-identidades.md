---
type: leccion
created: 2026-12-14
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-12-14"
---
# Conjunto con SG o TW: categoria regional sin identidades = entrega limitada

## Punto clave
Marcar regional_regulated_categories (SINGAPORE_UNIVERSAL / TAIWAN_UNIVERSAL) sin regional_regulation_identities (beneficiario y pagador) deja el conjunto ACTIVE y aprobado pero con "lugares limitados" en ese pais. Es la 3ra vez (11-29, 12-01, 12-14): ahora lo frena el codigo, no la obediencia.

## Caso
Idioma Japones S/O (campana <ID>, CP CEREBRO, 14/12): armar.py de idioma mando la categoria SG sin identidades; Meta mostro "no seleccionaste el anunciante ni el pagador en Singapur". meta-auditor trataba el DSA ilegible como ADVERTENCIA.

## Accion
- Todo conjunto con SG o TW: categoria + identidades beneficiario y pagador al crear; ids en herramientas/identidades-regionales.json. Sin id verificado para ese pais = sacar el pais.
- meta_ads._pedir (_regional) completa o frena cualquier POST con SG/TW; hook-armado-meta.py frena los conectores MCP.
- meta-auditor lee las identidades por Graph: vacias o aviso Lugares = BLOQUEAR.
- Sigue de [[2026-11-29-multipais-avisos-regionales-de-meta-se-revisan]].
