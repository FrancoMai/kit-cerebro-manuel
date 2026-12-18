# Propuesta aprendiz 2026-11-30: duplicar campana hereda ABO

Accion: UPDATE (no ADD). Ya existe INDEX linea 31 + leccion [[2026-11-27-duplicar-campana-meta-presupuesto-y-publicar-hijos]] (duplicar hereda presupuesto). Se amplia esa leccion y esa linea; no leccion nueva.
Recurrencia: 2da vez "duplicar copia la config del original" (27/11 presupuesto escalado, 30/11 ABO). No es 3 strikes.

## Senal de deteccion
Estas por duplicar una campana en Meta (ads_duplicate_entity o Administrador) para variacion, replica o mercado nuevo.

## Causa raiz
La duplicacion copia el tipo de presupuesto del original (ABO) y la regla CBO solo nombraba campanas "creadas", asi que nadie la verifico por campana.

## Agregado a la leccion 2026-11-27 (seccion nueva)
### Duplicar hereda ABO (Franco, 2026-11-30)
Caso: 4 variaciones duplicadas; la de original CBO salio CBO, las 3 de originales ABO salieron ABO (presupuesto en el conjunto). Violo la regla CBO del 2026-11-29. Franco pidio dejar esas 3 como estan.
## Punto clave (sumar)
Campana duplicada = campana creada: va CBO (presupuesto en campana, conjunto sin daily_budget) salvo BIDCAP.
Antes de publicar, leer CADA copia y pasar meta-auditor.
Accion: tras duplicar, por cada copia: campana daily_budget=15 USD, conjunto daily_budget null; ads_get_ad_entities para verificar; recien ahi publicar.

## Linea de INDEX (reemplaza la 31)
- **Estás por duplicar una campaña en Meta** → hereda presupuesto y ABO: CBO 15 USD, conjunto sin budget (salvo BIDCAP), leé cada copia. [[2026-11-27-duplicar-campana-meta-presupuesto-y-publicar-hijos]]

## Linea de checklist (reglas-de-franco-para-agentes)
2026-11-30 | meta-armador | Al duplicar campana: cada copia a CBO (conjunto sin budget, salvo BIDCAP) y leerla antes de publicar. [[2026-11-27-duplicar-campana-meta-presupuesto-y-publicar-hijos]]

## Parches
Ya aplicados por el orquestador (reglas-armado-campanas-meta, skill meta-ads, meta-auditor). Nada mas.
