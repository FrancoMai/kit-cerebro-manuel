---
type: nota
created: 2026-11-23
tags: [productos-digitales, ofertas, meta-ads]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-23 (Franco, tras la mentoria con Luca [[mentoria-luca-2026-11-23]])"
---
# Decisiones AOV de Franco 2026-11-23 (D41-D47)

## Punto clave
Meta: 100 USD o mas por cliente en cada oferta. El ticket sube con los adicionales (5 pre-compra + 4 upsells + 4 downsells, D52 2026-11-25), no con el libro. Vale para ofertas NUEVAS y MODELADAS; los clones copian literal (regla 70). Si choca con reglas viejas de precios de upsells, manda esto.

## Decisiones
- D41 Front: base 17,99-19,99 USD (D5 sigue: ~19,90 EUR oeste de Europa). SUPERSEDIDO (Franco 2026-12-02): piso de front 17,99 USD en todo mercado; solo baja si Franco fija el precio en el pedido (ej. Tablas 12,90). El front no se sube: el ticket se gana con los adicionales.
- D42 Pre-compra: EXACTAMENTE 5 order bumps (D52, 2026-11-25; antes 3), con precios DISTINTOS, de mayor a menor en el orden de muestra, entre 40-60% del principal en moneda local (Franco 2026-11-24; reemplaza 9,90 / 12,90 / 14,90; dato: en India eran 50% del principal y en Hungria 9%). Cada uno resuelve un problema real que el avatar siente que necesita; si no es valioso, se rehace.
- D43 Post-compra: 4 upsells + 4 downsells (D52, 2026-11-25; antes 5 ofertas), escalera base USD 47 -> 37 -> 27 -> 17. Un solo downsell de rebaja (~50%, para que se sienta distinto) como primer downsell; despues NO se repite la misma oferta rebajada: 2x1, 3x1, otro producto, combos, lo que el A/B diga. Cada una resuelve un problema real.
- D44b (Franco 2026-12-11) SUPERSEDE el piso de D41/D44: [[regla-precio-minimo-front-y-paises-pobres]].
- D44 Mercados: base USD convertida a moneda local; en mercados de bajo poder (India, este) se ajustan bumps/upsells al poder adquisitivo; el front NO baja de 17,99 USD (Franco 2026-12-02) salvo precio fijado por Franco.
- D45 Producto y anuncios: el libro principal resuelve el problema de verdad y rapido; los videos MUESTRAN la solucion y dan valor real desde el anuncio (pasos, resultado, paginas del metodo), no solo "este libro te ayuda". Desde ya en toda oferta nueva/modelada.
- D46 Robot A/B de postcompra (tarea Cerebro-Upsells-AB, 03:00 AR, todas las ofertas incluidos clones): cada dia mira los A/B de upsells, deja quieto lo que funciona, decide entre 48 h y 3 dias, aplica el ganador, lanza el siguiente test subiendo ticket y calidad percibida, y anota lo aprendido en [[registro-ab-postcompra]] para las ofertas nuevas. Cambios al producto principal solo si el analisis muestra que sube el PROFIT. Reporta en el resumen diario.
- D47 Diferenciacion: Claude busca ideas para resolver mejor y mas rapido el problema del avatar. Formatos nuevos (quiz, juegos, comunidad) SOLO cuando Franco lo pida explicito. Marca personal: fuera de alcance.
- Anuncios: se apaga/escala por CAMPANA, nunca anuncio suelto (ya era asi: regla 45).
- D48 (Franco 2026-11-23, todas las ofertas): el precio de la escalera (ej. 47 USD) es lo que PAGA el cliente (precio final, despues de cualquier descuento de la oferta post-compra). El tachado/precio de comparacion tiene que coincidir con el % que se muestra: con -75%, tachado = precio final / 0,25. Vale para pre y post compra.
- D49 CORREGIDA (Franco 2026-12-05, regla 71): A y B SIEMPRE con HTML y juego; nunca test sin juego. Texto viejo: (Franco 2026-11-23): en TODA tienda de Sabiduria Oculta (y en cada clon nuevo de S/O), el A/B de post-compra es: A = lo que hay (sin juego); B = precio mas alto (escalera D43/D48) + HTML con juego interactivo (regla 71). Solo eso cambia.
- D50 (source: yo, sesion 2026-11-24) Robot de AOV (mismo Cerebro-Upsells-AB, 03:00 AR; herramientas/aov_diario.py + upsells-ab-diario.ps1): mide cada dia el AOV por tienda activa (dia cerrado y 7d, tasa de bump, tasa post-compra, extra por cliente) y EJECUTA solo, sin pedir permiso ni avisar antes, un cambio por tienda para subir el AOV radicalmente hasta 100 USD por cliente. Limites: solo tiendas con campana ACTIVE en francia (nunca Chleby ni Nuggetsy); nunca baja el precio del libro principal; precios escalonados de mayor a menor siempre (bumps 40-60% del principal); una variable por test; reglas 70/71 (juego, sin trivia); cada cambio en [[registro-ab-postcompra]] y en el resumen diario; si el AOV de una tienda cae 15%+ tras un cambio, lo revierte solo. A Franco solo resultados por hitos (40/50/60/70/80/90/100/120/150 USD o +10% semanal: "pasamos de X a Y USD") en el reporte de Telegram de las 06:00.
- D51 (source: yo, sesion 2026-11-24) El robot de AOV actua en TODA tienda con oferta activa desde la PRIMERA venta (1 venta en 7 dias alcanza; sin umbral de ventas). Ganador de un A/B: por ingreso por comprador con los datos que haya, sin esperar 30 conversiones ni 7 dias, con minimo 48 h desde el ultimo cambio de esa tienda; si el AOV cae 15%+, revierte. Reemplaza el "7 dias o 30 conversiones" de D50. La espera de 48 h es solo para el robot: una auditoria AOV pedida por Franco revisa tambien los cambios del robot de <48 h y los corrige si el dato lo pide, anotando "corrige al robot" (Franco 2026-12-05).
- D52 (Franco 2026-11-25, regla dura, ofertas NUEVAS y MODELADAS; clones copian el original): toda oferta sale con EXACTAMENTE 5 order bumps pre-compra + 4 upsells + 4 downsells. Reemplaza D42 (3 bumps) y D43 (5 post-compra). Cada uno es una necesidad real atada al principal; se disenan con [[aprendizajes-upsells-sabiduria-oculta-2026-11-25]]. Corregido en CLAUDE.md regla 58, agentes, skills, checklists y ficha maestra.

## Ciclo sin fin 48h (Franco, 2026-11-26)
Lectura a 48 h minimo; sin diferencia clara = segunda vuelta de 48 h y despues se elige si o si; al elegir se lanza el siguiente A/B de ticket. Estado en _staging/upsells-ab/estado-ciclos.md. AOV comparado dia a dia en el reporte. Implementado en upsells-ab-diario.ps1 (tarea Cerebro-Upsells-AB, 03:00).
