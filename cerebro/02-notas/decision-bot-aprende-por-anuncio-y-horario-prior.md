---
type: nota
created: 2026-10-26
tags: [meta-ads]
source: "Franco, sesion 2026-10-26 (chat con Claude, antes de dormirse). Criterio propio de Franco, no de terceros"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Bot aprende por anuncio", "Horario como prior del bot"]
---

# Decision: el bot aprende por anuncio; el horario es solo un prior

## Punto clave
El bot de presupuesto y puja tiene que aprender del comportamiento de cada anuncio, minuto a minuto y dia a dia, y subir o bajar presupuesto o limite de puja segun eso. El horario de venta (Shopify) sirve como prior: dice cuando conviene mirar para subir o bajar, pero puede haber excepciones. La prioridad es maximizar ganancia y evitar perdidas.

## Reglas que salen de esta decision
- Nunca apagar un anuncio o conjunto con ROAS 1,5 o mas en los ultimos 4 o 7 dias (guardia: `roas_no_apagar`).
- Apagar solo con ROAS menor a 1,4 en 4 o 7 dias, con gasto minimo de 10 USD en esa ventana (`roas_apagar`, `gasto_minimo_ventana`).
- Corte sin venta (reglas 38 y 42, Franco 2026-10-26): apagar un anuncio con 10 USD o mas gastados en 7 dias y ninguna compra en esos 7 dias (`corte_sin_venta_usd`). Si el anuncio tuvo ventas, no aplica: se critica por ROAS.
- Subir presupuesto y puja: con ventas de hoy y ROAS de hoy >= 2 (Franco, 2026-10-27).
- Abrir la canilla (puja): con venta de hoy y ROAS >= 2, o con 2+ ventas en 4 dias y ROAS 4d >= 2. Nunca con una sola venta en 4 dias ni sin ventas (lección de CPA, 2026-10-28).
- Bajar presupuesto y puja: con ROAS de 4 dias menor a 2 y gasto minimo de 5 USD. Madrugada (0 a 7 h local del mercado) sin venta hoy: cierra la puja (Franco, 2026-10-28).
- Horario por mercado (`mercados` en escala-plan.json): Francia en hora de Paris, Argentina en hora de Buenos Aires, Emprende Global en hora de Argentina (la tienda esta en hora de Argentina aunque la cuenta de Meta este en Los Angeles).
- CP Manual (Argentina, ticket neto 10 USD; bruto Meta ~15,65): umbrales 3,1 en Meta (= ROAS 2 neto), freno de CPA > 5 con 10 USD gastados (Franco, 2026-10-29).
- Si surge un error con el bot mientras Franco duerme, Claude lo corrige solo (autorizacion de Franco, 2026-10-26).

## Detalle
- Por que: un horario fijo no alcanza. El bot debe aprender cada anuncio; las franjas de Shopify son la primera pista (ver [[mejores-horarios-de-venta-francia-y-global]]).
- Estado al guardar (2026-10-26): el horario por mercado y la regla de apagado (4 y 7 dias) ya estan en el bot. El aprendizaje minuto a minuto por anuncio todavia no esta armado: es el paso siguiente.
- Ventanas de medicion: 4 y 7 dias, y acumulado de 30 dias como referencia.

Relacionado: [[bot-escala-de-madrugada-por-franja-horaria]] (metodo de terceros, no adoptado en su forma original), [[protocolo-aprendizaje-meta-ads]].
