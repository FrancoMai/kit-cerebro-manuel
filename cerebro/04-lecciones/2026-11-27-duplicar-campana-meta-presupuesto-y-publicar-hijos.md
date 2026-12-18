---
type: leccion
created: 2026-11-27
tags: [meta-ads]
status: activa
recurrencias: 1
validada: 2026-11-27
moc: "moc-meta-ads"
---

# Duplicar una campana en Meta: presupuesto heredado, choque CBO/ABO y publicar los hijos

## Qué pasó
Al duplicar la campana S/O Rumania para el mercado de idioma rumano:
1. La copia heredo el presupuesto YA ESCALADO del original (36 USD, no 15).
2. Le puse presupuesto al conjunto encima del de la campana y Meta rechazo todo: "Can't Set Ad Set and Campaign Budget".
3. `ads_activate_entity` sobre la campana publico SOLO la campana; el conjunto y los 4 anuncios quedaron en borrador y hubo que publicarlos aparte.
4. Se gastaron ~6 lecturas de borrador de ~70k caracteres cada una para descubrirlo.

## Por qué pasó
La duplicacion copia el estado actual del original (presupuesto incluido), y el borrador no avisa del choque hasta publicar. La publicacion de la campana no arrastra a los hijos agregados.

## Cómo evitar
Despues de `ads_duplicate_entity`:
- Leer el borrador UNA vez guardando la salida en archivo y buscar con grep solo `daily_budget`, `start_time` y `publish_error`.
- El presupuesto va en UN solo nivel: si la campana tiene presupuesto, ponerle 15 USD y `daily_budget:null` al conjunto.
- Publicar con `object_ids` = campana + conjunto + anuncios en una sola llamada.
- Verificar en vivo `level=ad`, filtrando por campaign.id.

## Señal de detección
Estás por duplicar una campana o un conjunto en Meta para otro mercado.

## Caso 2026-11-30
Variaciones POV S/O: 4 campanas duplicadas; 3 de 4 (HU, GR, CZ) salieron ABO porque el original era ABO. La copia hereda tambien el tipo de presupuesto: pasar a CBO antes de publicar y leer cada copia. Franco pidio dejar esas 3 como estan.
