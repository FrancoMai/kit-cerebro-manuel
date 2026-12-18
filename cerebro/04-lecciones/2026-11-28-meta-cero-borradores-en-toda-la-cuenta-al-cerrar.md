---
type: leccion
created: 2026-11-28
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-28"
validada: 2026-11-28
---
# Meta: cero borradores en TODA la cuenta al cerrar cualquier trabajo

## Punto clave
Quedo un cambio a medio guardar en un conjunto YA PUBLICADO (MOLDOVA S/O, campana Idioma Rumano S/O): regional_regulated_categories=VOLUNTARY_VERIFICATION, de un intento de cargar anunciante/pagador. Los controles solo miraban borradores de la campana nueva, no ediciones pendientes de lo ya vivo ni del resto de la cuenta. Franco lo vio y no sabia si publicarlo o borrarlo.

## Que paso
- Intento: rodear el error de verificacion de anunciante con una categoria voluntaria. Ese ajuste no se publico y quedo como borrador del conjunto vivo.
- Lo que va de verdad es `regional_regulation_identities` (universal_beneficiary + universal_payer). VOLUNTARY_VERIFICATION no hace falta.

## Regla
1. Al terminar CUALQUIER trabajo en Meta (lanza, clona, modela, ampliacion de idioma, arreglo, escala a mano): `ads_get_ad_entities object_state=draft` SIN object_ids sobre la cuenta francia, para ver TODA la cuenta. Tiene que dar `[]`.
2. Si queda algo: se publica con ads_activate_entity SOLO si era el cambio buscado y ya fue verificado. Si no, se descarta con discard_draft_changes (vista previa + confirmation_token). Nunca queda para Franco.
3. Lo que no funciono en un intento se descarta en el mismo paso, antes de probar otra via.
4. meta-armador, meta-auditor y meta-vigia lo controlan. El informe final dice "0 borradores en la cuenta".
