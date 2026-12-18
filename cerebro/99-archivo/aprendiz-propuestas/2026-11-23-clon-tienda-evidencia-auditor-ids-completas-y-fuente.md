---
type: leccion-propuesta
created: 2026-11-23
tags:
  - productos-digitales
  - cerebro-ia
status: propuesta
moc: moc-productos-digitales
source: "yo, sesion 2026-11-23 (aprendiz, correccion de Franco sobre tarea H de clon-tienda)"
---

# Evidencia para auditor: IDs completas, fuente de cada dato y sin mezclar fuentes

## Senal de deteccion
Un agente escribe una seccion "Evidencia para auditor" (o similar) con IDs, precios o zona horaria que el auditor debe cruzar.

## Causa raiz
El agente resumio datos (IDs cortadas, dato de una tool que no es la de la tienda) sin anotar de que tool sale cada uno, y el auditor no puede cruzarlos.

## Leccion
Al dejar evidencia para un auditor:
- Cada ID va completa, tal como la devuelve la tool. Prohibido abreviarla (ej. "e5d6de23"). Si no se pudo completar, se escribe "ID NO COMPLETA" y se dice por que.
- Cada dato lleva su fuente: nombre de la tool y campo (ej. impultienda_listar_tiendas, campo idioma).
- Un dato de configuracion de la tienda (zona horaria, moneda, idioma) se lee de la tool de la tienda (impultienda_configurar_tienda o listar_tiendas), nunca de una tool de tests u otra que lo repita.
- Si dos fuentes difieren (ej. moneda pedida CZK y moneda base USD), se marca como DIFERENCIA y se explica; no se reporta solo como dos datos.
- Antes de cerrar, la seccion se cuenta: IDs completas = IDs citadas.

## Punto clave
- Evidencia = IDs completas + fuente de cada dato.
- Diferencia entre fuentes = se marca, no se suma.
- Un dato de la tienda sale de la tool de la tienda.

## Linea de INDEX (propuesta)
- [productos-digitales] Dejas evidencia para un auditor -> IDs completas y fuente (tool + campo) por dato; diferencias marcadas. [[2026-11-23-clon-tienda-evidencia-auditor-ids-completas-y-fuente]]

## Linea de checklist aprendido (maximo 220 caracteres, sin nombre de oferta)
2026-11-23 · clon-tienda · Evidencia para auditor: IDs completas, fuente tool+campo por dato, diferencias marcadas. [[2026-11-23-clon-tienda-evidencia-auditor-ids-completas-y-fuente]]

## Parche propuesto (procedimiento de un agente)
- Agente clon-tienda, seccion de verificacion, linea 24: despues de "anotarlo en `_staging/<clon>/clon-tienda.md` con ids." agregar: "Los IDs van completos tal como los devuelve la tool (nunca abreviados); cada dato lleva tool y campo de origen; si dos fuentes difieren se marca como DIFERENCIA."

## Correccion de Franco
Correccion no encontrada en contexto: no hay texto de correccion en 01-diario/2026-11-23.md ni en _staging/oferta-sabiduria-oculta-cz/. Se redacta solo con los tres errores verificados en tienda-cz.md (seccion "Evidencia para auditor", punto 6 con 13 IDs abreviadas; punto 2 con zona horaria desde impultienda_listar_tests_ab; punto 1 con moneda CZK vs USD base sin marcar).

## Recurrencia y accion
- Accion: ADD (no hay leccion sobre evidencia para auditor en 04-lecciones/INDEX.md; las busquedas de "evidencia", "IDs completas", "abreviad" dieron cero).
- Primera vez de esta causa: no aplica 3 strikes.
- Cuidado: la leccion es general (vale para cualquier oferta y cualquier agente que deje evidencia), no sale de una oferta.
