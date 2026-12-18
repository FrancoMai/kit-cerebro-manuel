---
type: leccion-propuesta
created: 2026-11-10
tags:
  - meta-ads
  - ofertas
  - cerebro-ia
status: propuesta
moc: moc-productos-digitales
source: "correccion de Franco, sesion 2026-11-10"
---

# Propuesta: BLOQUEAR de auditor se reporta con puntos; excepcion de Franco vale solo para esa oferta

## Senal de deteccion
Un auditor (landing o congruencia) da BLOQUEAR y el orquestador frena el lanzamiento sin reportar los puntos a Franco. Franco declara una excepcion para esa oferta.

## Causa raiz
El orquestador trata el BLOQUEAR de un auditor como freno definitivo y no como dato para decidir; la decision de excepcion es de Franco (regla 10), y los cambios de congruencia se aplican desde la siguiente oferta.

## Leccion (propuesta)
---
Un BLOQUEAR de auditor se reporta a Franco con sus puntos concretos (qué falla, dónde, qué cambia para pasar). Franco decide: si declara excepcion para una oferta puntual, esa excepcion vale solo para esa oferta y para lo que él nombra. Los cambios de congruencia y los controles del auditor se aplican desde la siguiente oferta, salvo que Franco diga lo contrario. Una excepcion se cumple tal cual: no se tocan landing, portada ni anuncios de esa oferta, y los pedidos fuera de su alcance (otra oferta, otra identidad) no se ejecutan en ese chat.

## Punto clave
- BLOQUEAR de auditor = reportar puntos, no frenar solo.
- Excepcion de Franco = solo esa oferta, nombrada por él; el resto sigue la regla vigente.
- Cumplir la excepcion sin tocar lo que Franco dejó como está.

## Linea de INDEX (propuesta)
- **Estas por lanzar una oferta y un auditor da BLOQUEAR** → reporta los puntos a Franco; una excepcion suya vale solo para la oferta que nombra; congruencia desde la siguiente oferta. [[2026-11-10-bloquear-auditor-excepcion-franco-por-oferta]]

## Linea de checklist (propuesta, 2026-11-10, agente: lanzar-oferta)
- Ante BLOQUEAR de auditor: reporta puntos a Franco; excepcion suya = solo esa oferta. Ver [[2026-11-10-bloquear-auditor-excepcion-franco-por-oferta]]

## Accion
ADD (no hay leccion equivalente en INDEX). Recurrencia: primera vez registrada, no hay 3 strikes.
Agregar en la skill `lanzar-oferta` (SKILL.md, linea 16 y linea 54, paso 8): al recibir BLOQUEAR de auditor, presentar a Franco los puntos y el paso exacto; si Franco declara excepcion, registrarla en el diario con alcance (oferta) y no aplicarla a otra oferta.
