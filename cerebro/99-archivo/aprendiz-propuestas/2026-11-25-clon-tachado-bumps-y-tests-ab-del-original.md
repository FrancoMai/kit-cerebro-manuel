Senal: clon-auditor ve en el checkout del clon (a) tachado de bumps convertido desde USD (ej. 470,48 kr) en vez de 4x el precio fijo (476 kr), y (b) 0 tests A/B de postcompra aunque el original los tiene.
Causa raiz: clon-tienda copia el precio pero no el tachado ni los tests A/B, y nadie compara esos dos datos contra el original antes de auditar.
Accion: UPDATE (propuesta ampliada 2026-11-25 con el COMO del arreglo: crear_test_ab sobre cada A + precio_por_pais con precio_original=4x; sin tests no hay reparto 50/50) (agente clon-tienda paso 3 + clon-auditor item 1 y 5) + ADD leccion. Recurrencia: 1ra vez (con esta oferta). Parte meta-auditor: NOOP (ya cubierto en meta-auditor lineas 15 y 68: borrador se lee con object_state=draft, mejoras IA se verifican tras publicar).

## Leccion propuesta: 04-lecciones/2026-11-25-clon-tachado-bumps-y-tests-ab-como-el-original.md
---
type: leccion
created: 2026-11-25
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Clon: tachado de bumps = 4x precio fijo y tests A/B copiados del original

## Punto clave
Fijar el precio por pais no fija el tachado: el checkout lo convierte desde USD y queda con decimales raros.
Tampoco se crean solos los tests A/B de postcompra. Un clon debe tener el mismo numero de tests que el original.

Accion: tras fijar precios, poner tachado de cada bump = 4x su precio fijo (D5, -75%). Contar tests A/B del original y crear los mismos en el clon (versiones B traducidas). COMO: crear_test_ab sobre cada A crea la copia B; luego guardar_html_postcompra + alternar_html en la B y cambiar su producto por panel (Chrome turnos, select Producto + Guardar). Tachado: precio_por_pais con precio_original=4x. Hacerlo justo tras duplicar, sin esperar al auditor. Verificar con checkout?country=XX: tachado = 4x precio y tests iguales.
Ejemplo: clon a Noruega dejo 0 tests (Italia tiene 4) y tachados 470,48/431,27/... kr en vez de 476/436/396/356/316 kr.

## Linea de INDEX
- Clon: checkout con tachado de bumps convertido o 0 tests A/B de postcompra -> tachado 4x precio fijo + mismos tests que el original, verificar checkout?country=XX [[2026-11-25-clon-tachado-bumps-y-tests-ab-como-el-original]]

## Linea de checklist (2026-11-25, clon-tienda / clon-auditor)
En todo clon, tras duplicar: crear_test_ab sobre cada A (B con HTML local y su producto) y tachado 4x con precio_por_pais precio_original. [[2026-11-25-clon-tachado-bumps-y-tests-ab-como-el-original]]

## Parches exactos
- Agente clon-tienda, paso 3 (linea 20): agregar al final "Tras precio_por_pais, fijar el tachado de cada bump = 4x su precio local (no convertido) y crear los mismos tests A/B de postcompra que tiene el original (contarlos con el manifiesto); verificar con checkout?country=XX."
- Agente clon-auditor, item 1 (linea 19): agregar "tests A/B de postcompra: mismo numero que el original (0 donde el original tiene N = CORREGIR)". Item 5 (linea 23): agregar "tachado de cada bump = 4x su precio local fijo, leido en checkout?country=XX; convertido desde USD = CORREGIR".

## Fila para registro de pruebas
No aplica (no es prueba de Meta).
