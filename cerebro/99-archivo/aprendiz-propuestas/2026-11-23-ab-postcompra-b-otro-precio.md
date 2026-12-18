# Propuesta: A/B de postcompra cuando la B lleva otro precio
- Senal: vas a crear un test A/B de postcompra (crear_test_ab) y la variante B debe costar distinto que la A.
- Causa raiz: crear_test_ab copia la A (incluido su precio) y no hay herramienta que cambie el precio de una sola oferta; el agente frenó a medias y cerró el turno sin probar otra via.
- Leccion (04-lecciones/2026-11-23-ab-postcompra-b-otro-precio.md):

---
type: leccion
created: 2026-11-23
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-23"
---
# A/B de postcompra: la B con otro precio se resuelve antes de cerrar

## Punto clave
crear_test_ab en postcompra crea la B como copia de la A, con el precio de la A. Crear el test no alcanza si la B debe costar otro precio.
Criterio de terminado: listar_tests_ab muestra el test creado y la B con el precio correcto; HTML de A y B leido, y verificado como visitante del pais.
Accion: 1) listar_tests_ab antes de crear (no duplicar). 2) Crear y confirmar. 3) Cambiar el precio solo de la B por otra via: cambiar_producto_oferta_postcompra afecta todas las ofertas del producto, no usarla para esto; si no hay herramienta por oferta, panel por Chrome de trabajo con candado (regla 69). 4) Nunca cerrar el turno con "quedo a medias" sin haber probado esa via; si aun asi falla, avisar con el paso exacto. 5) No llamar "verificado" a una oferta sin leer su HTML.

- INDEX: - Vas a crear A/B de postcompra con B a otro precio -> cambiar solo el precio de la B por otra via; cerrar con listar_tests_ab y HTML de A y B. [[2026-11-23-ab-postcompra-b-otro-precio]]
- Checklist: 2026-11-23 | clon-tienda, postcompra-constructor | A/B postcompra con B de otro precio: cambiar solo el precio de la B por otra via; cerrar con listar_tests_ab. [[2026-11-23-ab-postcompra-b-otro-precio]]
- Accion: ADD (causa nueva; el match mas cercano es 2026-11-23-ab-una-sola-variable, ver cruce abajo)

## Parche de agentes (no aplicado, Franco decide)
- Agente clon-tienda, seccion TAREA C postcompra, linea 20 (paso 3): agregar al final "Si la B lleva otro precio: crear_test_ab copia el precio de la A; cambiarlo solo en la B por otra via (no cambiar_producto_oferta_postcompra) y verificar con listar_tests_ab antes de cerrar."
- Agente postcompra-constructor, linea 4 (tools) y su seccion de A/B: mismo texto.

## Cruce con reglas vigentes
- 2026-11-23-ab-una-sola-variable dice "precio identico en A y B". Con D49 (B mas cara) eso choca. Propuesta: agregar en esa leccion "salvo que la variable medida sea el precio (D49)". Es UPDATE, no se aplica sin OK.
- Recurrencia: "cerrar con pasos pendientes" ya tiene 2026-11-20-lanzar-nunca-terminar-turno-con-pasos-pendientes. Es 2da vez de la familia, no 3ra: no hace falta agente nuevo ni checklist extra fuera de lo propuesto.

## Fila para los checks de la sesion
- Verificado por artefacto: correccion de Franco recibida; no se leyeron las ofertas A ni se corrio el barrido de la tienda checa (lo hace clon-tienda en el reintento, regla 67).
