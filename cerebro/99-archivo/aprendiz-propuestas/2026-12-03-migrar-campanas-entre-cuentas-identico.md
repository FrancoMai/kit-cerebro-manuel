# Propuesta aprendiz: migrar campanas entre cuentas = copia IDENTICA

Accion: ADD (grep "migrar", "otra cuenta", "dsa" en INDEX y meta-armador: sin regla de migracion). Recurrencia: 1ra vez (pariente de "clonar = copiar la ultima version viva", regla 70).

Senal: vas a pasar campanas de una cuenta publicitaria a otra (plan B, cuenta nueva, baja de cuenta).
Causa raiz: el script de migracion se escribio copiando solo campos basicos y "marcando" la copia, en vez de leer TODOS los campos del original.

## Leccion propuesta: 04-lecciones/2026-12-03-meta-migrar-campanas-entre-cuentas-identico.md
```
---
type: leccion
created: 2026-12-03
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-12-03"
---
# Migrar campanas entre cuentas: todo identico
## Punto clave
Migrar de una cuenta publicitaria a otra = copia IDENTICA: mismo nombre (sin sufijos tipo " - CP2"), mismos pixeles, misma pagina, misma publicacion del anuncio (effective_object_story_id, no se resuben videos) y TODA la configuracion: dsa_beneficiary/dsa_payer (obligatorios en la UE), regional_regulation_identities, tracking_specs, url_tags, spend_cap, puja, atribucion, presupuesto.
## Caso
2026-12-03 migrar-cp2.py v1 copiaba campos basicos, sin DSA/tracking_specs/spend_cap y con " - CP2" en el nombre. Franco lo corrigio.
## Accion
Leer el original con todos los campos que admite el POST y copiar cada uno; despues comparar campo a campo original vs copia (GET de ambos) antes de dar por migrado.
```

## Linea de INDEX (area meta-ads)
- **Vas a migrar campanas a otra cuenta publicitaria** -> copia identica: mismo nombre, pixel, pagina, story_id y todos sus campos (DSA, tracking_specs). [[2026-12-03-meta-migrar-campanas-entre-cuentas-identico]]

## Linea de checklist (reglas-de-franco-para-agentes, 2026-12-03, meta-armador)
- 2026-12-03 meta-armador: al migrar campanas entre cuentas, copia todos los campos (DSA, tracking_specs, spend_cap), mismo nombre y publicacion. [[2026-12-03-meta-migrar-campanas-entre-cuentas-identico]]

## Moldes a cambiar (propagar-regla.py buscar migrar)
1. ~/herramientas/migrar-cp2.py: YA CORREGIDO (linea 94-112 copia dsa_*, regional_*, tracking_specs, spend_cap, effective_object_story_id; nombre sin sufijo). Falta solo: al final de migrar(), GET de campana/conjunto en CP1 y CP2 y log de campos distintos (comparacion campo a campo).
2. ~/cerebro/.claude/agents/meta-armador.md, despues de la linea 8 (SEGURIDAD META), agregar:
   "> MIGRAR ENTRE CUENTAS (Franco 2026-12-03): copia IDENTICA, mismo nombre sin sufijos, mismos pixel/pagina/publicacion (effective_object_story_id) y todos los campos (dsa_beneficiary, dsa_payer, regional_regulation_identities, tracking_specs, url_tags, spend_cap); comparar campo a campo al terminar. [[2026-12-03-meta-migrar-campanas-entre-cuentas-identico]]"
3. memory/feedback-paises-regulados-art-of-god-lo-hace-claude.md linea 9: ya dice "crear/clonar/migrar, revisar issues_info": OK, sin cambio.
Patron viejo para `viejo`: `" - CP2"` (sufijo en nombre de campana migrada).
