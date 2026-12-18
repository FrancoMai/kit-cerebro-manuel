---
type: leccion
created: 2026-11-21
tags: [meta-ads]
status: activa
recurrencias: 1
validada: 2026-11-21
moc: "moc-meta-ads"
---

# Apagar por "no ganar" no es apagar por "no vender"

## Qué pasó
Programe el bot de apagado leyendo la D33 como "a las 48 h sin ganancia se apaga". Franco lo corrigio: a las 48 h se apaga solo si NO HUBO NINGUNA VENTA; la ganancia se mide recien con 3 dias cerrados (break-even o menos = se apaga). Con mi version, una campana con ventas y ROAS bajo a 48 h se habria pausado antes de tiempo.

## Por qué pasó
La nota decia "si no tiene ganancia" y la tome literal sin separar los dos plazos (48 h y 3 dias). No confirme el criterio exacto de cada corte antes de dejar un bot en vivo.

## Cómo evitar
Antes de programar un corte que ejecuta solo, escribir en una linea cada plazo con su condicion ("48 h: cero ventas / 3 dias: ROAS <= 1,12") y probar en simulacro cruzando con el panel de Meta (ads_get_ad_entities) antes de pasar a vivo. El bot lee ventas de Meta, no de Impultienda: conciliar al abrir el chat.

## Señal de detección
Estas por programar o cambiar un corte, apagado o escala automatica de campanas. Ver [[bot-luca-ejecuta-apaga-y-escala-2026-11-21]].
