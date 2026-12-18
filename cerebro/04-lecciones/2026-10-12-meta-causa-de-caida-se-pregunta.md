---
type: leccion
created: 2026-10-12
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-12, ampliada 2026-10-15), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 1
validada: 2026-10-15
moc: moc-meta-ads
---

# La causa de una caida se le pregunta a Franco, no se adivina

## Punto clave
Ante una caida fuerte, presentarla como dato y preguntar la causa antes de armar un plan encima. - Antes de preguntar, leer el historial de la cuenta (ads_account_get_activity_logs): el 2026-10-15 el gasto de una cuenta se congelo seis horas y la causa estaba ahi ("In grace period" -> "Payment Needed" -> "Active" al cobrarse). El estado en ads_get_ad_accounts ya decia ACTIVE y no lo mostraba.


## Qué pasó
Se atribuyo la caida de ventas de una oferta a que se apagaban los anuncios de las cuentas
viejas. La causa real, que Franco sabia, era que la plataforma no dejaba usar la tarjeta para
pagar los anuncios.

## Por qué pasó
Se construyo una explicacion a partir de los datos sin preguntar el contexto que Franco tenia.

## Cómo evitar
Ante una caida fuerte, presentarla como dato y preguntar la causa antes de armar un plan encima.
- Antes de preguntar, leer el historial de la cuenta (ads_account_get_activity_logs): el
  2026-10-15 el gasto de una cuenta se congelo seis horas y la causa estaba ahi ("In grace
  period" -> "Payment Needed" -> "Active" al cobrarse). El estado en ads_get_ad_accounts ya
  decia ACTIVE y no lo mostraba.

## Señal de detección
Estás por escribir "lo más probable es que la caída sea por..." -> detente: leé el historial de
la cuenta (cobros y estado), mostralo como dato y preguntá la causa antes de diagnosticar.

## Ampliacion 2026-11-20: conector "Tool definitions have changed"
- Ese error no se arregla reintentando: al PRIMER fallo, pedir /mcp -> Reconnect de Facebook Ads (paso de Franco, una linea) y hacer Meta en un chat nuevo y corto. Probar el conector (ads_get_ad_accounts) en el pre-vuelo.
- Caso: bebe IT, 3 reintentos iguales, campana sin crear y chat trabado.
