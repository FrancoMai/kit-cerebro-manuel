---
type: nota
created: 2026-12-10
tags: [meta-ads, ofertas, cerebro-ia]
source: "yo, sesion 2026-12-10"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Ingenieria inversa escala 3 ofertas a 9 mercados"]
---

# Ingeniería inversa: escalar 3 ofertas ganadoras a 9 mercados (2026-12-10)

## Punto clave
Orden "escalá X, Y, Z a 3 mercados nuevos para mañana" = 1 pedido + 1 trabajador de fondo POR OFERTA, en paralelo, con los mercados ya elegidos por el chat. Salió en ~5 h: 9 campañas, 36 anuncios activos (verificado en vivo). El error del día no fue del chat sino de una regla vieja: el bot armaba campañas "Idioma" antes de escalar por países.

## Qué se hizo (secuencia que funcionó)
1. Ver dónde corre cada oferta: [[tabla-rendimiento-por-mercado]] (ranking y "donde corre cada oferta") + `ls _staging | grep <oferta>` + estado.md de clones recientes + el último reporte del analista. Con 3 lecturas alcanzó.
2. Elegir mercados: ROAS histórico de las 3 cuentas, excluyendo los usados (geo Francia incluye CH), más afinidad con el nicho (Biblia = ortodoxos/cristianos: UA, GR, KR; Tablas = Brasil n.1).
3. Un pedido-trabajador.md por oferta con el pedido literal de Franco, un bloque común de reglas y el criterio de terminado → `candado-oferta.py tomar` y después `gerente.py lanzar` (sin el candado responde "NO ES TU CANDADO").
4. Los trabajadores: clonar-oferta por mercado, de a uno en Meta, auditores, meta-vigia y estado.md con VEREDICTO-FINAL.
5. Cierre: leer solo el final de los estado.md y verificar en vivo las 9 campañas (estado, presupuesto, inicio, anuncios activos) con una sola llamada en bucle.

## Errores y cómo no repetirlos
- "NO ES TU CANDADO": la skill gerente YA dice (paso b) tomar el candado antes de lanzar; lo salteé por no leerla. Lección: antes de `gerente.py lanzar`, leer los pasos a-d de la skill gerente.
- Campaña "Idioma Rumano Biblia Etiope" armada por el bot con la oferta en 3 países. Causa: la regla de 2026-11-27 no miraba en cuántos mercados corría la oferta. Arreglo: escalar primero por países; idioma recién tras ~15-20 mercados nuevos (MIN_MERCADOS=16 en ampliacion_idioma.py). Campaña pausada con gasto 0. Ver [[regla-ampliacion-de-idioma]].
- Primero puse 20 fijo y Franco aclaró "referencia 15-20, no obligatorio". Lección: un número que da Franco como ejemplo se guarda como REFERENCIA; si hace falta un piso de máquina, se usa la punta baja y se dice.
- Firecrawl se quedó sin créditos en las 4 cuentas durante los clones: no se pudo ver la tienda como visitante del país. Antes de lanzar clones masivos: `firecrawl-rotar.py` y avisar si queda en 0.
- Tablas GR corre en CP CEREBRO 2 y los clones fueron a CP CEREBRO: manda la orden literal de Franco ("en cp cerebro") sobre la regla "misma CP". Anotado en estado.md.

## Mejoras (calidad, velocidad, tokens)
- Tokens del chat: ~170k por releer salidas largas. Leer solo `tail` de estado.md y VEREDICTO-FINAL; nunca listados completos de carpetas.
- Paralelo: 3 ofertas en 3 trabajadores a la vez; dentro de cada uno, Meta de a un mercado (regla 54). Funcionó sin pisarse.
- Mercados que comparten traducción (PT/BR) o un clon base reciente en el mismo idioma reducen costo: elegirlos cuando el ROAS empata.
- Verificación final barata: una sola consulta a Meta por campaña con `ads{effective_status}` reemplaza leer reportes largos.

## Quedó pendiente (dueño: este chat / mañana)
- Contar borradores en el Administrador (Biblia, de día, Claude in Chrome).
- Firecrawl: sumar cuenta (Franco) y después ver las 9 tiendas con IP del país.
- Precios en coronas de los upsells de Suecia: se confirman con la 1ra venta.
- Pie del ebook UA de Alma Gemela ("ваш" -> "ваша") y griego de Biblia sin revisión de un hablante.
- Clarity sobrantes zr1a1p1vn9 (SE) y zr1a8dvwta (HR) sin borrar.
- Revisar el reporte del bot del 11/12: 0 campañas "Idioma" nuevas.
- Propuesta del aprendiz en _staging/aprendiz-propuestas/2026-12-10-ampliacion-idioma-solo-tras-20-mercados.md para /aprende.
