# Propuesta aprendiz 2026-11-11: checkout sin texto legal ni avisos; las pruebas de lectura no escriben

Accion: ADD (2 lecciones cortas, 2 lineas de INDEX/checklist) + parche de agentes ya aplicado por el orquestador (verificar). Recurrencia: 1ra vez cada una (no hay 3 strikes); va como compuerta dentro de landing-constructor y landing-auditor, no agente nuevo.

## Senal de deteccion
A) Estas por escribir texto en cualquier zona del checkout (abajo del checkout, encabezado, pie) o por agregar un aviso legal (entrega inmediata, renuncia al desistimiento, garantia, terminos) en tienda, landing o checkout.
B) Estas por "probar" o "leer" un ajuste de Impultienda llamando una herramienta de escritura (configurar_checkout y similares) para ver su valor.

## Causa raiz (una frase)
A) El constructor invento por cuenta propia un bloque legal por supuesta exigencia del mercado, sin que Franco lo pidiera ni existiera regla que lo autorizara. B) Se uso una herramienta que escribe al instante como si fuera de lectura; no devuelve el valor anterior, asi que la prueba cambio el estado real y no se pudo revertir con certeza.

## Leccion A (para 04-lecciones/2026-11-11-checkout-sin-texto-legal-ni-avisos.md)
```
---
type: leccion
created: 2026-11-11
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
validada: 2026-11-11
---
# Checkout y landing sin texto legal ni avisos agregados
## Punto clave
Franco (2026-11-10): en ninguna oferta, en ninguna tienda, va texto en la parte de abajo del checkout ni avisos legales propios (entrega inmediata, renuncia al desistimiento, terminos). Solo existe lo que Franco pide; lo que "el mercado podria exigir" no se agrega por iniciativa.
## Que paso
El constructor puso en "Abajo del checkout" de las tiendas de una oferta un bloque legal en el idioma del mercado y se creyo que tambien en otra. Se retiro y se guardo memoria.
## Accion
Antes de guardar checkout o landing: dejar vacio todo campo de texto de checkout y no escribir avisos legales. Si crees que un mercado lo exige, escribilo como advertencia de una linea al lado del entregable (regla 10), nunca aplicado. El auditor de landings revisa que el campo este vacio.
```

## Leccion B (para 04-lecciones/2026-11-11-lectura-no-se-prueba-con-herramientas-que-escriben.md)
```
---
type: leccion
created: 2026-11-11
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
validada: 2026-11-11
---
# Leer un ajuste no se prueba con una herramienta que escribe
## Punto clave
Una herramienta de escritura (configurar_checkout y afines) aplica al instante y no devuelve el valor anterior: probarla "para ver" cambia la tienda real sin poder saber a que valor volver. Se restauro ocultar_garantia a true solo porque se conocia el valor.
## Accion
Para saber un valor: usar la herramienta de lectura (ver/listar/leer) o el panel. Si no hay lectura, no escribas: avisa a Franco. Si hace falta escribir de prueba, antes leer y anotar el valor actual por otra via y restaurarlo y verificarlo por artefacto despues.
```

## Lineas de INDEX (04-lecciones/INDEX.md, area productos-digitales)
- Estas por escribir texto en el checkout o agregar un aviso legal en tienda/landing -> no se agrega nada; campo de texto del checkout vacio; advertencia al lado, nunca aplicado. [[2026-11-11-checkout-sin-texto-legal-ni-avisos]]
- Estas por probar/leer un ajuste de Impultienda con una herramienta de escritura -> usa solo lectura; las de escritura aplican al instante y no devuelven el valor anterior. [[2026-11-11-lectura-no-se-prueba-con-herramientas-que-escriben]]
(Alternativa UPDATE: sumarlas a la linea 32 "configurar un checkout" junto a [[2026-10-31-checkout-sin-telefono]]; el auditor decide.)

## Lineas de checklist (<=220 caracteres, sin oferta)
- 2026-11-11 | landing-constructor, landing-auditor | No agregues texto ni avisos legales en el checkout ni en la tienda; deja vacio el campo de abajo del checkout y reporta solo como advertencia. [[2026-11-11-checkout-sin-texto-legal-ni-avisos]]
- 2026-11-11 | todos los agentes de Impultienda | Para leer un ajuste usa solo herramientas de lectura; las de escritura aplican al instante y no devuelven el valor previo, no se usan de prueba. [[2026-11-11-lectura-no-se-prueba-con-herramientas-que-escriben]]

## Parche de agente (ya aplicado segun Franco; verificar)
- landing-constructor.md y landing-auditor.md: compuerta "checkout sin texto legal; campo abajo del checkout vacio; BLOQUEA si hay aviso". Si falta la regla B, agregar en landing-constructor, seccion de reglas de Impultienda: "Prohibido usar configurar_checkout u otra herramienta de escritura para leer o probar."

## Registro de pruebas Meta
No aplica (no es prueba de Meta).

## Recurrencia
Ninguna de las dos llega a 3 strikes. B se vincula a la regla 9 (verificar por artefacto) y a la regla 10 (decision de Franco); si reaparece, checklist dentro del agente que escribe.
