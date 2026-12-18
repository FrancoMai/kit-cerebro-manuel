---
type: nota
created: 2026-11-28
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-28 (Franco: resultado muy bueno)"
---

# Ingenieria inversa: lanzamiento modelado Harta Ascunsa a Corpului RO (2026-11-28)

## Punto clave
Oferta modelada de un competidor, lanzada completa en un chat: ~19 trabajadores + ~14 auditores, 0,71 USD de APIMart, Meta aprobo 3/3 en 15 min. Las vueltas salieron de 4 causas previsibles (precio de paquetes postcompra, cajas rojas/LUFS del video, avatar de clips, hook que no grabo un APROBAR). Todas quedan como checklist en el primer prompt del agente.

## Resultado
- Campana <ID> (francia, 15 USD/dia, solo RO, inicio 2026-11-29 00:00 Paris). Tienda harta-ascunsa-corpului, 79 RON (tachado 316), 5+4+4.
- Paso M (modelo-espia) una sola vez; oferta y portada aprobadas en la 1a vuelta; landing + ebook + guiones en paralelo apenas aprobo la portada.
- Stripe copiado de otra tienda RO ("Copiar de otra tienda", sin login). Meta: meta-auditor en una vuelta.

## Vueltas y causa raiz
| # | Que paso | Vueltas | Causa | Regla para la proxima |
|---|---|---|---|---|
| 1 | Downsells D1-D4 quedaron a -50% del upsell (2x1 y 3x1 a la mitad de oferta.md) | 4 | Modo "siempre" + descuento automatico; despues 2x1/3x1 con 0% esconde tachado; precio_original del producto NO lo usa la oferta | Paquete postcompra: precio fijo del mercado = 2 x precio final y 50% en la oferta (169 -> 338, 125 -> 250). Descuento de 2 decimales no da redondo desde cualquier tachado: el fijo tiene que ser multiplo del final. Verificar con ver_postcompra que el % sea distinto de 0 |
| 2 | Guiones: 3 clips con mujeres de 20-25 (avatar 35-60) y "el higado guarda la ira" como dato medico | 2 | Prompt del creador sin edad ni atribucion | Primer prompt: clips de mujer de la edad del avatar; toda frase organo-emocion con "segun la tradicion antigua" |
| 3 | Render: cajas rojas sobre el vacio (plantilla de otra pagina) y LUFS V3 -15,3 | 2 | Sin mirar fotograma por caja; ajuste de musica que baja el total | Autochequeo: fotograma de CADA caja + LUFS integrado -14 +-1 de los 3 antes del auditor |
| 4 | El APROBAR del ebook-auditor no quedo en _gates | 1 | Hook no lo grabo (primera linea) | Tras cada auditor, `ls _staging/_gates/ \| grep <oferta>`; si falta, auditor nuevo corto de confirmacion |
| 5 | `sellos.py sellar` con nombres de archivo no cuenta | 0 | chequeo-lanzamiento lee el gate del hook por pieza (portada/ebook/landing/checkout/upsells/videos/meta) | No sellar a mano: manda el gate |

## Hallazgos tecnicos (medidos)
- ebook-constructor y creador no pueden lanzar subagentes: el orquestador lanza ebook-auditor-previo y portada-auditor.
- Firecrawl no lee Reddit, Goodreads ni eMAG; citas RO salen de libris.ro y carturesti.ro.
- APIMart filtra "cuerpo/silueta humana translucida": pedir "figura dorada meditando" o "maniqui de vidrio dorado".
- Voz Gemini RO estilo calm sale ~50% mas lenta que el guion: pedir fast/brisk desde la primera toma.
- utmiflow-conectar.js (timeout CDP) y alta_clarity.py (portapapeles) fallaron; se rodeo con cdp-page.js leyendo el campo. Pendiente arreglar los dos scripts. El agente pego un token en el campo equivocado del panel y lo borro: un paso por campo, verificar antes de guardar.
- Checkout Impultienda: aviso bajo el email y sellos "7 zile Garantie" son texto fijo aunque las opciones de ocultar esten en true = ADVERTENCIA, no falla.
- medir_video marca poco movimiento con paginas quietas: manda la regla 59a.
- Precio de bonos en el checkout no viene cargado: cargar el valor en el mercado del pais igual que la landing.
- curl a Impultienda: Cloudflare pide User-Agent de navegador.

## Razonamiento que funciono
- Arreglo de 1-3 cosas = lo hace el orquestador directo (editar_producto, disenar_checkout, ffmpeg de ganancia), no un agente: ahorro ~100k por arreglo.
- Un auditor nuevo y angosto por vuelta, solo sobre lo corregido.
- El jurado es consejero: con video-auditor APROBAR se sube y decide Meta a 2 dias.
- Pais no dado: Rumania por la regla CPM, avisado en una linea al arrancar.

## Mejora pendiente de eficiencia
- Todo en un chat llego a ~338k tokens. Proximo: chat 1 oferta+portada, chat 2 tienda+libro+videos, chat 3 Meta+cierre (ya escrito en lanzar-oferta, no se cumplio).
