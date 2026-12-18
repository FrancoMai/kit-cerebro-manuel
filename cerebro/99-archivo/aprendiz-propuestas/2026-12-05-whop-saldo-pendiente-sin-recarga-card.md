# Propuesta aprendiz 2026-12-05: Whop ya no da plata al instante (saldo pendiente no recarga la Whop Card)

Accion: UPDATE (nota regla-impulpay-o-stripe-por-pais + memoria project-impulpay-vs-stripe-por-pais). Sin leccion nueva en 04-lecciones. Recurrencia: no (1ra vez).

## Senal de deteccion
Vas a elegir o defender Impul Pay por "cobro inmediato", o a recargar la Whop Card con saldo pendiente (error "Los fondos pendientes aun no se pueden usar para recargas").

## Causa raiz
El cerebro asumia una ventaja de liquidez de Whop que Whop retiro (~2026-12-03) para cuentas con poco historial, y la UI de Tarjetas sigue diciendo lo contrario.

## Leccion (va como parrafo nuevo en la nota, no archivo aparte)
---
type: nota (UPDATE)
created: 2026-12-05
tags: [finanzas, ofertas]
status: vigente
source: "Franco, sesion 2026-12-05; soporte Whop (Tyler/Stefani)"
---
## Punto clave
Desde ~2026-12-03 Whop no deja mover saldo PENDIENTE a la Whop Card (cuentas con poco historial; sin monto fijo ni excepciones). La UI que dice "se puede gastar de inmediato" esta desactualizada. Impul Pay ya NO tiene ventaja de liquidez: Stripe paga a ~3 dias.
Accion: elegir pasarela por FRICCION TOTAL del comprador por tienda/pais/mercado: rechazos del front, rechazos de upsells/downsells de un clic, bumps tomados, AOV, conversion de checkout, metodos locales y dias de cobro; nunca por "plata al instante" ni solo por rechazos del pago principal (caso 2026-12-05: Stripe no rechazo ningun upsell de un clic, Impul Pay si). Liberacion real: whop.com/dashboard/<biz>/balance/usd/ > Pendiente. Franco pidio revaluar Impul Pay vs Stripe tienda por tienda sin perder metodos locales (tarea abierta, decide Franco por regla 11 si toca plata/flujo de caja).

## Linea de INDEX
- Vas a elegir Impul Pay por cobro inmediato o recargar Whop Card con saldo pendiente -> desde 2026-12-03 Whop no lo permite; decidir por friccion total por tienda/pais (front, upsells 1 clic, bumps, AOV, checkout, metodos locales, dias de cobro). [[regla-impulpay-o-stripe-por-pais]]

## Linea de checklist (<=220)
- 2026-12-05 | cobro-por-mercado | Compara pasarelas por friccion total por tienda/pais: rechazos front y upsells 1 clic, bumps, AOV, checkout, metodos locales, dias de cobro. [[regla-impulpay-o-stripe-por-pais]]

## Moldes a cambiar
`propagar-regla.py buscar instante` y grep "inmediat|Whop Card|saldo" en .claude, 02-notas y memoria: ningun agente, skill ni prompt de tarea afirma hoy que Impul Pay paga al instante (los 5 matches de "instante" son de quiz/videos/agentes, no aplican). Patron viejo para `viejo`: no existe.
1. 02-notas/regla-impulpay-o-stripe-por-pais.md, tras la linea 45 (regla 0 UNA SOLA PASARELA): agregar parrafo
   "00000. LIQUIDEZ WHOP (Franco, 2026-12-05): desde ~2026-12-03 el saldo pendiente de Whop NO recarga la Whop Card (cuentas con poco historial, sin excepciones; la UI dice lo contrario y esta desactualizada). Impul Pay ya no da plata al instante; Stripe paga a ~3 dias. La pasarela se elige por FRICCION TOTAL del comprador por tienda/pais/mercado: rechazos del front, rechazos de upsells/downsells de un clic, bumps tomados, AOV, conversion de checkout, metodos locales y dias de cobro (nunca solo rechazos del front; Stripe no rechazo upsells de un clic, Impul Pay si). Revaluar Impul Pay vs Stripe por tienda sin perder medios locales (pendiente con Franco). Liberacion: whop.com/dashboard/<biz>/balance/usd/ > Pendiente."
2. memory/project-impulpay-vs-stripe-por-pais.md, al final: "- 2026-12-05: Whop ya no deja recargar la Whop Card con saldo pendiente (desde ~12-03, poco historial); se perdio la ventaja de plata al instante. Elegir por friccion total (front, upsells 1 clic, bumps, AOV, checkout, metodos locales, dias de cobro); revaluar por tienda con Franco. Ver nota."
3. 02-notas/claude-md-texto-movido-2026-11-19.md: 1 linea "2026-12-05 UPDATE regla-impulpay-o-stripe-por-pais: liquidez Whop retirada".
4. Cerrar con `propagar-regla.py cerrar "Whop saldo pendiente no recarga Whop Card; pasarela por friccion total del comprador"`.
5. Agente/skill que pide la comparacion (orquestador -> analista, skill cobro-por-mercado): al pedir "Impul Pay vs Stripe" pedir SIEMPRE las 7 metricas por tienda/pais, no solo rechazos. Texto para cobro-por-mercado/SKILL.md, seccion de eleccion de pasarela: "Comparar Impul Pay vs Stripe = friccion total por tienda/pais: rechazos front, rechazos upsell/downsell 1 clic, bumps, AOV, conversion checkout, metodos locales, dias de cobro (Franco 2026-12-05)."
CLAUDE.md: UPDATE corto en UNA SOLA PASARELA: cambiar "probar que se paga igual o mejor" por "probar menor o igual friccion total (front, upsells 1 clic, bumps, AOV, checkout, metodos locales, dias de cobro)".
