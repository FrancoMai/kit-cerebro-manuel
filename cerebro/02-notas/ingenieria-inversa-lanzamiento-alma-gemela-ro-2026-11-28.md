---
type: nota
created: 2026-11-28
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-28 (ingenieria inversa pedida por Franco del lanzamiento modelado ¿Es mi alma gemela? RO, quiz; Franco: 'el resultado es muy bueno')"
---

# Ingenieria inversa: lanzamiento modelado "¿Es mi alma gemela?" RO, quiz (2026-11-28)

## Punto clave
Lanzada en ~1 h 40 min de reloj (00:00 a 01:40) con 0 vueltas en oferta, portada, ebook, postcompra, landing y Meta; solo videos tuvieron 2 vueltas. Lo que lo hizo rapido: investigacion ya hecha en _staging/nichos (prompt listo), arranque en paralelo de todo lo que no dependia, prompts angostos con molde de la oferta quiz anterior. Lo que costo: errores mecanicos (rutas en la ficha, palabra prohibida en notas, paginas del video que no coinciden con la voz).

## Resultado
Tienda suflet-pereche (a429704a), quiz+venta en una landing, 92/368 RON, 5+4+4, AOV estimado 1,57x, libro 39 pags realista, 3 videos, campana <ID> 1-1-3 a 15 USD, aprobada por Meta en el primer chequeo del vigia.

## Razonamiento que sirvio (repetir)
1. Mercado: Franco no dijo pais, pero el prompt guardado (31-prompts) decia "Rumania n.1" y CLAUDE.md lo confirma. Se eligio RO y se tradujo fiel el nombre de Franco. Leer siempre el prompt guardado de la investigacion antes de decidir pais.
2. El espia (modelo-espia) y la etapa A arrancaron EN PARALELO: la investigacion previa ya traia quiz, bumps, upsells y ganchos; el modelo solo confirmo (Futurio = suscripcion trampa 6,93 USD/sem -> nuestro diferencial pago unico). No hace falta esperar al espia si la investigacion base esta completa.
3. Guiones y clips (fase 1) arrancaron mientras se hacia la portada: los videos no esperaron al libro para lo que no depende del libro.
4. Tienda, ebook, infra (Stripe/pixel/Clarity/UTMIFLOW), postcompra y libros extras: 5 agentes en paralelo apenas hubo store_id. Cada uno con molde de oferta-tipo-de-apego-ro.
5. Arreglos de 1-3 frases (guiones V1/V3, ficha, copy) los hizo el orquestador con python, sin agente: ahorro de una vuelta entera.
6. Re-auditorias angostas: "la pasada anterior dio CORREGIR solo por X; verifica SOLO eso". Costaron ~20-60 s cada una.

## Errores y causa raiz
| Error | Causa | Arreglo para la proxima |
|---|---|---|
| ebook-auditor-previo nunca corrio | Le dije al ebook-constructor "deja piezas.json y avisa; si no respondo, genera igual" y no estaba mirando | El orquestador lanza el ebook-auditor-previo EN EL MISMO turno que el constructor, o el constructor corre el previo como su primer paso y espera su APROBAR |
| ebook-constructor genero portada y prompt sin auditor previo | Igual que arriba | Portada: portada-auditor previo sobre el prompt antes de gastar (mismo patron) |
| Video: 2 paginas no coincidian con la voz (V1 p5, V3 p13) | render-ag.py no valida pagina vs frase | Autochequeo del creador: titulo de la pagina mostrada contiene la idea de la frase (tabla frase-pagina con titulo real) |
| Video: transicion slide lateral (regla 59 a) | render heredado | Corte directo por defecto en render-ag.py; prohibir overlay con x variable |
| Video: clips con texto/logos detectados recien en fase 2 | Revision a ojo en fase 1 | OCR sobre la ventana exacta de cada clip en fase 1 |
| verificar-ficha.py rojo: landing/publicada.html faltante, ruta portada duplicada, "PDF" en nota interna | Formatos que el script espera no estan en el prompt | Ficha: `portada: ebook/portada.jpg` relativo; landing-constructor guarda landing/publicada.html; notas internas sin la palabra prohibida |
| Titulo de pestana recortado (122 > 120 car.) | Limite de Impultienda | Aceptado: H1 y landing llevan la promesa entera; avisar en una linea |
| Herramientas que fallaron: alta_clarity.py (no saca token), utmiflow-conectar.js (connectOverCDP timeout), verificar-borrador-meta.py (timeout CDP) | Selectores/CDP viejos | Arreglar a cdp-page.js (pendiente de herramienta) |

## Tokens
Chat del orquestador ~315k (sobre 150k). Lo grande fueron las notificaciones de agentes. Mejor: un chat por etapa grande (oferta+portada / tienda+libro+videos / Meta+cierre) como ya dice lanzar-oferta; y pedir reportes de <=4 lineas.

## Aprendizajes nuevos de agentes (ya probados hoy)
- Stripe en tienda nueva: panel Pagos > "Copiar de otra tienda" (sin OAuth).
- Antes de un boton con confirmacion nativa en el panel: reemplazar window.confirm (si no, cuelga la pestana).
- Funnel 4+4 con downsells propios: crear primero solo con upsells "solo post-compra", despues cambiar productos de downsells.
- Tachado de downsell = precio del upsell rechazado (el % mostrado es el real).
- curl a *.impultienda.ar puede dar desafio Cloudflare: medir con firecrawl rawHtml + location.
- TikTok por likes: Alexandria scrapecreators tiktok/search-videos sort_by most-liked.
- Bajar PDF del panel: recargar la pagina antes de cada descarga.
- Meta aprobo en <15 min (quiz relaciones con preguntas/condicional).

Relacionadas: [[ingenieria-inversa-lanzamiento-tipo-de-apego-ro-2026-11-27]] [[ingenieria-inversa-lanzamiento-test-apego-ansioso-ro-2026-11-27]]
