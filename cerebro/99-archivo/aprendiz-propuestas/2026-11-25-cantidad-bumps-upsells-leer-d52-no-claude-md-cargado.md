# Propuesta 2026-11-25: cantidad de bumps/upsells se confirma en D52, no en el CLAUDE.md cargado

Accion: ADD (leccion nueva) + UPDATE minimo (checklist). El cambio de texto de CLAUDE.md YA esta hecho en disco (regla 58 y Vigentes AOV dicen 5+4+4); no hay que editarlo.

## Senal de deteccion
"Estoy por fijar cantidad de bumps, upsells o downsells" (lanza/modela X, pricing, constructor, auditor).

## Causa raiz
El orquestador uso el CLAUDE.md que cargo al abrir el chat (version con 3 bumps) y no la version nueva en disco ni la decision mas reciente (D52). Una decision posterior a la carga del chat no se ve en el contexto.

## Leccion (borrador)
```
---
type: leccion
created: 2026-11-25
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Cantidad de bumps y upsells: confirmar en D52 antes de fijarla

## Punto clave
CLAUDE.md cargado al abrir el chat puede estar viejo: Franco cambia reglas durante el dia. Para cantidades de adicionales manda la decision mas nueva en decisiones-aov-franco-2026-11-23 (hoy D52: 5 bumps + 4 upsells + 4 downsells; reemplaza 3 bumps y 5 post-compra).

## Que paso
Lanzamiento de una oferta nueva salio con 3 bumps citando regla 58 vieja. Franco: "no te fijaste que ahora hacemos mas?".

## Accion
Antes de fijar cualquier cantidad de adicionales: grep "EXACTAMENTE" en decisiones-aov-franco-2026-11-23.md y en CLAUDE.md del disco (no el cargado); la decision con fecha mas nueva manda. Contar el resultado contra ella antes de armar.
```

## Linea de INDEX
- [productos-digitales] Estas por fijar cantidad de bumps/upsells/downsells -> leer la decision mas nueva en decisiones-aov (hoy D52: 5+4+4) y CLAUDE.md del disco, no el cargado. [[2026-11-25-cantidad-adicionales-confirmar-en-d52]]

## Linea de checklist (<=220)
2026-11-25 · orquestador/pricing · Antes de fijar cantidad de bumps, upsells o downsells, lee la decision mas nueva en decisiones-aov y el CLAUDE.md del disco, no el cargado. [[2026-11-25-cantidad-adicionales-confirmar-en-d52]]

## Parche de agentes
Orquestador de lanza/modela X (skill lanzar-oferta, paso de pricing): agregar linea "cantidades de adicionales = leer decisiones-aov, ultima D, no memoria del chat". Verificar que agentes pricing y landing-auditor ya dicen 5+4+4 (D52 dice que si).

## Recurrencia
No es 3ra vez de esta causa exacta (primera registrada para cantidades). Si se repite: checklist dentro de la skill lanzar-oferta, no agente nuevo.
