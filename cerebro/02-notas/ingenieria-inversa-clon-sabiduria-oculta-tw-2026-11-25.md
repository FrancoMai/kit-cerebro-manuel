---
type: nota
created: 2026-11-25
tags: [productos-digitales, meta-ads]
status: activa
moc: moc-productos-digitales
source: "Claude, sesion 2026-11-24/25 (clon S/O Italia -> Taiwan + Hong Kong)"
---
# Ingenieria inversa: clon Sabiduria Oculta Taiwan + Hong Kong (2026-11-24/25)

## Punto clave
Salio en el dia y activa (4 anuncios aprobados), pero el camino largo fue el libro: se escribio un traductor pagina por pagina cuando ya existia traducir-gemini.py (empaqueta y rota claves). Eso costo horas, cupo de Gemini y ~100k tokens de chat. Proximo clon: pre-vuelo de 4 limites + herramientas existentes + libro en el minuto 1.

## Como fue (orden real)
1. Pedido "China" -> Meta no llega a China continental -> Franco eligio TW + HK (1 tienda zh-TW, 1 campana). Pregunta valida (alcance/mercado, regla 10).
2. clon-armado vuelta 1: manifiesto (diff contra IT vivo), traducciones, precios con cambio en vivo, 13 imagenes EDITADAS (no regeneradas), videos (molde DE). Bien.
3. duplicar_tienda fallo: plan 3 GB cuenta los PDF de TODAS las tiendas. Se freno hasta que Franco libero espacio. Se pudo ver ANTES con ver_plan.
4. clon-armado vuelta 2 (claude -p con conectores): tienda, mercados TWD/HKD, Stripe copiado, landing con tokens, 4 A/B, 13 libros IA, 14 portadas despues de generar. Bien, en 1 vuelta.
5. Meta directo (1 corrida): 1-1-4, 15 USD, 00:00, sin catalogo, UTM. meta-vigia: 4/4 ACTIVE.
6. Libro I-II: traduccion propia pagina por pagina -> 429 en gemini-3.5/3.8-flash en las 6 claves -> cambio a flash-lite -> trozos de 1 bloque -> 2 paginas a mano. PDF: insert_textbox no corta chino -> insert_htmlbox; 14 MB/pagina -> subset_fonts. Resultado 358 pags, 45 MB, cargado.

## Errores y causa raiz
| Error | Costo | Causa raiz | Arreglo |
|---|---|---|---|
| Traductor propio en vez de traducir-gemini.py | horas + cupo + ~100k tokens | no se busco la herramienta (regla 32) | grep ~/herramientas antes de escribir un script |
| Modelos flash con 429 en todas las claves | 40 min con 8/358 paginas | modelo sin cupo gratis | flash-lite desde el arranque |
| duplicar_tienda sin espacio | turno perdido + espera de Franco | sin chequeo de plan | ver_plan antes de duplicar |
| PDF CJK cortado / pesado | 2 rondas | API de texto equivocada | molde ~/herramientas/libro-cjk |
| Libro empezo tarde | fue lo ultimo en cerrar | se armo tienda primero | libro arranca en paralelo en el minuto 1 |
| Chat a 216k | relays y logs largos | orquestador en el mismo chat | chat nuevo por clon, avisos <=5 lineas |

## Lo que salio bien (repetir)
- Imagenes editadas con PIL sobre la original (0 vueltas de auditor por imagen).
- Tienda + Meta por claude -p con conectores, 1 corrida cada uno.
- Portadas una sola vez despues de generar_ebook (regla del clon GR).
- meta-vigia automatico: confirmo 4/4 sin intervencion.

## Pendientes que quedaron
Idioma real de los 13 libros IA sin bajar; checkout sin ver como visitante TW/HK; mejoras IA de Meta (enhance_cta, inline_comment) no visibles; Alipay/WeChat no disponibles en Stripe.

## Meta para el proximo clon
<=6 corridas, 0 esperas por limites previsibles, libro listo antes que Meta, chat <150k.

Actualizacion 2026-11-26: la tienda paso de Stripe a Impul Pay (Franco). Checkout movil HK/TW verificado: un solo procesador; HK suma AlipayHK. Ver [[regla-impulpay-o-stripe-por-pais]]. Stripe ya no esta conectado en esta tienda.
