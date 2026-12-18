---
type: nota
created: 2026-11-14
tags: [meta-ads, ofertas, productos-digitales]
status: activa
source: "yo, sesion 2026-11-14 (Franco: aplicar tal cual lo que enseño Luca; Italia candidato n.1 de lanzamiento; portada al inicio del video en todos los anuncios)"
moc: "[[moc-meta-ads]]"
aliases: ["Decisiones D30+", "Metodo vigente de ofertas v2"]
---

# Decisiones vigentes (Franco, 2026-11-14): D30 en adelante

## Punto clave
Suma a D1-D29 ([[decisiones-oferta-franco-2026-10-29]]); si una fila choca con una de D1-D29, manda esta. Origen del contenido: [[metodo-luca-llamadas-2026-11-13]]. Vale para ofertas nuevas y para anuncios nuevos de cualquier oferta (lo ya publicado no se toca).

## Decisiones
- D30 MERCADOS DE CPM BAJO PRIMERO. Las ofertas nuevas se lanzan en países de CPM bajo. Candidato n.1: RUMANIA (Franco 2026-11-26; antes Italia). Ganadora en RO = ROAS>=3 replica en todos; 2-3 solo GR/HU/CZ; <2 se apaga. [REEMPLAZADA 2026-12-10 por CLAUDE.md y regla 45: ganadora = un MERCADO con 8+ ventas Impultienda y ROAS real >=1,8, pesan mas las ventas (Franco 2026-12-14, ficha-regla-bot-escala); 1,12-1,8 con ventas = SENAL (probar 2 mercados mas)] Ranking y fundamento en [[cpm-paises-meta-donde-lanzar-2026-11-14]]. Polonia sigue activa donde ya hay oferta.
- D31 TODOS LOS ANUNCIOS NUEVOS (video): la PORTADA del libro aparece desde el segundo 0 junto al B-roll del gancho (portada visible en el inicio, no solo al final), luego B-roll del resultado y páginas del libro (la comida y debajo la página que la resuelve). Anuncio super simple, previsualización del contenido. Auditor: video-auditor lo exige.
- D32 TEST [REEMPLAZADA 2026-12-10: test = 15 USD/dia por campana; apagar/escalar SOLO regla 45]: 25 USD por campaña y por oferta (Franco, 2026-11-14; reemplaza los 10 USD del 2026-11-07). 2-3 ofertas por día, decisión a los 2 días enteros sin tocar; promesa hasta 50 USD. Mirar ventas y costo por venta del principal antes que ROAS; nunca el día en curso. Con gasto chico una sola venta mueve el ROAS (0,9 a 4): no apagar por eso, dejar llegar a ~50 USD.
- D33 APAGADO (FINAL, Franco 2026-11-14; deroga D15 y el corte de ~15 USD de la regla 29): SI O SI se apaga a las 48 h de prendida la campana si no tiene ganancia; no se corta antes por perdida chica. Despues, si en los ultimos 3 dias cerrados NO hay ganancia -> se apaga; si hay -> se deja. Ganancia = ROAS real (Shopify/Impultienda) sobre ~1,12. Luca: nunca por el dia en curso.
- D39 CONFLICTO LUCA vs REGLA DE FRANCO (Franco, 2026-11-14): Claude NO decide ni aplica: AVISA en una linea y espera lo que Franco diga (regla 10). Excepcion: lo ya ordenado en D32-D40.
- D40 AUTONOMIA DE ESCALA Y REPLICA (Franco, 2026-11-14, OK dado): Claude apaga, escala y lleva a otros mercados SOLO segun D33/D34/D38, sin pedir permiso. Replica: ROAS estable >=2 en 4 dias -> otros mercados + 20% cada 4 dias. APIMart autorizado para el LIBRO del producto principal (tope 1 USD por libro); bonos, upsells y downsells con el generador GRATIS de Impultienda. Mercados: primera tanda de 10 paises; Franco los dice; Claude entrega lista sugerida por menor CPM ([[cpm-paises-meta-donde-lanzar-2026-11-14]]) y la usa si Franco no dice otros.
- D34 ESCALA (Franco 2026-11-14 sobre lo de Luca; REEMPLAZA el salto unico de D19):
  a) Normal: +20% cada 3-4 dias (30% a veces) si en los ultimos 3 dias cerrados hay muchas compras y el ROAS aguanta; despues se deja, no se satura. Se prefiere sumar mercados a subir el presupuesto.
  b) [REEMPLAZADA 2026-12-10: x2 con ROAS real >4 en 48 h sin minimo de ventas; +20% con ROAS>=2 y 5+ ventas; regla 45] ROAS >= 7 con 3 COMPRAS O MAS (Franco, 2026-11-14; con menos compras no se duplica) (promedio de los ultimos dias cerrados): se SUBE 100% (el doble del presupuesto actual) y se analiza 48 h. Si mantiene el ROAS o baja poco (ej. de 7 a 5 o 6): se duplica de nuevo y otra vez 48 h. Si baja mas que eso: el presupuesto queda QUIETO, no se toca mas.
  c) Jamas se baja un presupuesto como forma de escalar; el apagado se rige por D33 y la regla 29.
  d) Horizontal (D38/D40): ROAS estable positivo >= 2 en 4 dias incluyendo lunes y martes -> mismo anuncio/landing/libro a otros mercados con 50 USD cada uno (primera tanda 10 paises) y +20% cada 4 dias; ROAS >= 3 en 4 dias -> 7 mercados de CPM bajo (Italia, Francia, Chequia, Rumania, Alemania, Polonia y los que marque el analisis).
- D35 [REEMPLAZADA 2026-12-10: ofertas nuevas 1-1-3 con 15 USD; 1-1-5 con 25 USD SOLO en renovaciones de ofertas escaladas] Con 25 USD por campaña rige 1-1-5 (D13/D17). El 1-1-3 de Luca era para 10 USD y ya no aplica.
- D36 OFERTAS MÁS NICHADAS: se diferencia por la oferta ("más para vos"), anuncio simple. Idea sin juicio previo: se prueba.
- D38 REPLICA A OTRO MERCADO (Franco, 2026-11-14). Cuando se cumple la senal de D34 (a o d), Claude ARRANCA SOLO a llevar la MISMA oferta a otro mercado: mismos anuncios (videos regrabados/doblados al idioma, misma portada y estructura), misma landing (6-8 bloques, mismo diseno), mismo libro, TRADUCIDO al idioma del mercado y con precio en moneda local (D5, -75% con tachado). Una tienda por oferta y pais, mismo pixel (D26 pata 2), campana propia por pais, 25 USD de arranque (50 si la senal fue D34 d) [REEMPLAZADO 2026-12-10: replica arranca con 15 USD; senal = ROAS real >=1,8; va en la MISMA cuenta; mercados por ROAS historico de las 3 cuentas]. Antes: cobro-por-mercado (regla 16) y CAPI (regla 23). El orden de paises sale de [[cpm-paises-meta-donde-lanzar-2026-11-14]]. Sin pedir OK en cada paso.
- D37 Riesgo copiadores: tener página/dominio alternativo previsto; reportar copias exactas a Meta (Franco/Claude).
- D41-RO RUMANIA PRIMER PAIS (renombrada 2026-12-10: D41 es el precio del principal en decisiones-aov) (Franco 2026-11-26; reemplaza "Italia siempre primer pais" de 2026-11-14): toda oferta nueva se lanza primero en Rumania (rumano, precio local D5). Ganadora RO: ROAS>=3 replica en todos, 2-3 solo GR/HU/CZ [REEMPLAZADA 2026-12-10 por CLAUDE.md y regla 45: ganadora = un MERCADO con 8+ ventas Impultienda y ROAS real >=1,8, pesan mas las ventas (Franco 2026-12-14, ficha-regla-bot-escala); 1,12-1,8 con ventas = SENAL (probar 2 mercados mas)]. Los demas mercados entran solo por replica (D38/D34d). Video D31: portada desde 0,0 s + B-roll del gancho; el resto del video como el molde aprobado (resultado y debajo la pagina del libro que lo resuelve).

## Cuando Luca decide (resumen operativo, ver [[metodo-luca-llamadas-2026-11-13]])
- APAGA: test sin resultado positivo a los 2 dias enteros sin tocar; validada (5-7 dias) cuando el PROMEDIO de ROAS de los ultimos 3 dias CERRADOS es negativo con cierto gasto (no un solo dia); a veces la pasa a BidCap con el mejor anuncio. Nunca por el dia en curso.
- ESCALA: +20% (a veces 30%) tras 4 dias si "pide mas"; prefiere constancia; mercados antes que presupuesto.
- LLEVA A OTROS MERCADOS: ROAS > 2 en 4 dias incluyendo lunes y martes -> todos con 50 USD; ROAS >= 3 -> 7 mercados baratos. Viernes-domingo son los mejores dias: no ilusionarse con un ROAS 4 del finde.

## Avisos de una línea (regla 10: decide Franco)
- Luca advirtio que duplicar un domingo con ROAS 4 da muy negativo el lunes: el x2 de D34b se evalua con dias cerrados que incluyan lunes/martes cuando sea posible. Aplicado tal cual la orden de Franco; el piso de la regla 29 sigue mandando.
