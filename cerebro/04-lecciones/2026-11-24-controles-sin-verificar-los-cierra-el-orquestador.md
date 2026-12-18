---
type: leccion
created: 2026-11-24
tags: [meta-ads, productos-digitales]
status: activa
moc: "[[moc-meta-ads]]"
validada: 2026-11-24
---
# Lo que un auditor deja SIN VERIFICAR lo cierra el orquestador en el mismo turno

## Punto clave
Si un auditor devuelve "SIN VERIFICAR" o "re-auditar despues", el orquestador lo hace EN ESE MOMENTO con sus propias herramientas (configurar_tracking sin datos = pixel unico; firecrawl mobile:true con location del pais = vista celular; ads_get_ad_entities = estado IN_PROCESS/ACTIVE). Prohibido pasarlo a Franco como "falta" o "para el proximo chat".

## Caso
Relanzamiento Fegato IT 2026-11-24: meta-auditor dejo sin verificar pixel unico y mobile, y en revision los 2 anuncios. Se le reporto a Franco como pendiente sin dueno. Franco: "quien lo va a hacer?". Se hizo en 1 minuto: 1 pixel con token, landing mobile OK, 3 anuncios ACTIVE.

## Regla
Cierre de cualquier lanzamiento: lista de SIN VERIFICAR = 0 antes de responder. Si algo depende de tiempo (revision de Meta), se programa o se vuelve a mirar en el mismo turno; nunca queda sin dueno.
