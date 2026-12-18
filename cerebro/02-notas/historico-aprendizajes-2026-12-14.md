---
type: analisis
created: 2026-12-14
tags: [meta-ads, ofertas]
status: activo
moc: pendiente
source: "Cerebro-Historico semanal (pedido Franco 2026-12-11 punto 7); primer historico, sin anterior"
---

# Historico de aprendizajes 2026-12-14 (primero)

## Punto clave
Con los datos que hay hoy, Sabiduria Oculta (S/O) es el unico motor probado: 561 de 637 ventas y 19.003 de 21.798 USD de gasto en 12 dias. Todo lo nuevo (Estoica, Pesebre, Dulces) tiene 4 dias o menos y no se puede juzgar. Costo por venta de todo ronda 31-36 USD; el punto de equilibrio es ~24 USD (derivado, ver limites). Faltan datos de ROAS por oferta: la tabla por mercado esta vacia y el bot de hoy fallo.

## Limites de los datos (leer antes)
- Ventas y gasto por campana salen de `_staging/torre/ofertas-ventas-historial.json` (2026-12-02 a 2026-12-13, generado 2026-12-14 03:09). Cada dia trae [ventas, gasto USD] por campana. Ventas = Impultienda (regla vigente); el gasto es el de Meta. No trae ingresos, asi que no hay ROAS propio por campana.
- Ticket derivado: Serbia S/O = 21 ventas, 422,05 USD, ROAS real 1,33 (herramientas/logs/ofertas-con-senal.md, 2026-12-10) = ~26,7 USD por venta; equilibrio ROAS 1,12 = ~24 USD de costo por venta. Es una estimacion de UNA campana, no un dato general.
- `02-notas/tabla-rendimiento-por-mercado.md` (2026-12-14) esta SIN filas: el ranking por mercado no se pudo usar.
- `herramientas/logs/bot-luca-ultimo.md` (2026-12-14 03:34): Meta devolvio error 2 y la corrida se corto; no hay reporte del bot de hoy.
- El historial incluye una fila basura "campaign.name" (8 ventas, 330 USD) y filas con ID numerico o `+` en el nombre; las excluyo de las tablas por oferta. Un dia con campana nueva tiene menos de 12 dias de datos.

## 1. Que funciono y que no
### Por oferta (12 dias, historial Impultienda/Meta)
| Oferta | Ventas | Gasto USD | Costo/venta | Ultimos 4 dias (10-13/12) | Lectura |
|---|---|---|---|---|---|
| Sabiduria Oculta (todos los mercados) | 561 | 19.003 | 33,9 | 162 ventas, 5.779 USD, 35,7 | Motor. Costo por venta algo mas alto en los ultimos 4 dias |
| Tablas y Bocados (RO, GR, etc.) | 32 | 1.126 | 35,2 | 23 ventas, 794 USD, 34,5 | Con senal: GR ROAS real 1,67 en 4d (ofertas-con-senal, 2026-12-10); RO 0,51 |
| Biblia Etiope 88 libros | 17 | 561 | 33,0 | 12 ventas, 337 USD, 28,1 | Mejora al escalar; RO ROAS real 3d 6,72 (banco, 2026-12-10) |
| Alma Gemela | 7 | 234 | 33,4 | 3 ventas, 79 USD | RO ROAS 1,17 y 0,68 los ultimos 4 dias (banco, 2026-12-10) |
| Mente Estoica JP | 4 | 306 | 76,5 | 4 ventas, 306 USD | Caro; campana desde 10/12, sin dias cerrados suficientes |
| Pesebre Crochet (CZ) | 4 | 191 | 47,8 | igual | Muy pocos datos |
| Dulces de Navidad sin azucar (RO, GR) | 4 | 161 | 40,3 | igual | Muy pocos datos |
| Cena Navidad HU, Carpeta Emergencia CZ, Apicultura RO, Munecos GR | 1 c/u | 20-30 c/u | - | - | Sin muestra |
| Mapa Oculto del Cuerpo RO, Rugaciuni RO, Biblia Benzi RO | 1-2 | 16-72 | - | - | Sin muestra, sin segunda prueba |
Fuente de la tabla: historial JSON (2026-12-14), calculo propio gasto/ventas. Costo por venta no es ROAS: usar el ticket derivado solo como guia.

### Sabiduria Oculta por mercado (costo por venta; menos de 24 = sobre equilibrio estimado)
| Mercado (campana original) | Ventas | Gasto USD | Costo/venta | Dato de ROAS real (ofertas-con-senal, 2026-12-10/12) |
|---|---|---|---|---|
| Hungria | 17 | 371 | 21,8 | Hungria POV 4d ROAS 1,70 |
| Croacia | 25 | 621 | 24,8 | 4d ROAS 1,29 |
| Ucrania | 63 | 1.571 | 24,9 | 4d ROAS 1,48 |
| Serbia | 27 | 696 | 25,8 | total 1,33 el 10/12; 0,24 con 5 ventas el 12/12 |
| Chequia | 20 | 522 | 26,1 | - |
| Bulgaria | 17 | 451 | 26,5 | 4d ROAS 1,36 |
| Eslovaquia | 21 | 605 | 28,8 | 4d ROAS 1,54 |
| Suecia | 16 | 490 | 30,6 | - |
| Portugal | 17 | 609 | 35,8 | 4d ROAS 1,61 |
| Francia | 25 | 974 | 39,0 | 4d ROAS 1,33 |
| Israel | 39 | 1.701 | 43,6 | total 0,91 el 09/12 (apagada) |
| Corea del Sur | 38 | 1.668 | 43,9 | 4d ROAS 1,62 |
| Japon | 44 | 2.632 | 59,8 | - (mayor gasto del periodo) |
Idiomas (ampliaciones): Hungaro 15 ventas / 433 USD = 28,9; Checo 14 / 374 = 26,7; Rumano 13 / 369 = 28,4; PT-BR 20 / 861 = 43,1; Frances 3 / 75 = 25,0 (4 dias). Griego (3 ventas, ROAS 0,58) y Hebreo/Japones (0 ventas) no funcionaron (registro-pruebas-meta-ads, 2026-12-05; ofertas-con-senal, 2026-12-10).
Por que (hipotesis, no probado): los mercados chicos del este de Europa tienen CPM bajo y compran la promesa; Japon, Israel y Corea gastan mucho con CPM alto y costo por venta 44-60 (CPM no esta en esta fuente). Las fuentes dicen "senal" pero el costo por venta de Japon, Israel y Corea queda sobre el equilibrio estimado.

### Renovaciones vs originales (S/O)
Campanas "RENOVACIONES": 35 ventas, 1.105 USD = 31,6 por venta. Originales: 526 ventas, 17.898 USD = 34,0 (historial JSON, 2026-12-14). Las renovaciones tienen pocos dias (la mayoria desde 11-12/12); lectura: no empeoran el costo por venta, sin muestra para decidir. Las lineas de registro-pruebas-meta-ads.md (2026-12-12 y 2026-12-14) de renovaciones y escala 11/12 cerraron "sin datos" por falta de ID de campana: no aportan veredicto.

### Angulo y precio
- Variacion POV vs clasica S/O (registro-pruebas-meta-ads, 2026-12-05): ROAS Meta GR 1,98 vs 1,91; CZ 0,62 vs 1,29; HU 0,96 vs 1,13; IN 1,68 vs 2,15. No mejora; el 10/12 Hungria POV y Grecia POV si dieron senal en 4d (ofertas-con-senal).
- Oferta nueva RO con CTR enlace menor a 5% no vende en ~40 USD (registro 2026-12-04, Numerele Ingerilor y Somn bebe: 0 compras).
- Precio: el historial no trae precio por campana; no se puede cruzar. Pregunta abierta.

## 2. Patrones nuevos desde el ultimo historico
Es el primer historico, asi que todo es base. Patrones que ya se ven:
1. S/O concentra 88% de las ventas (561 de 637) y 87% del gasto (19.003 de 21.798) (historial JSON).
2. Ninguna oferta nueva distinta de S/O llego aun a 10 ventas en 12 dias; Tablas y Bocados es la mas avanzada (32 ventas) y Biblia Etiope la de mejor costo por venta reciente (28,1).
3. Mercados chicos del este de Europa y Balcanes (HU, HR, UA, RS, CZ, BG) tienen el costo por venta mas bajo; Japon, Israel, Corea y PT-BR el mas alto.
4. Ampliaciones de idioma de comunidades grandes (RO, HU, CZ) venden; las de GR, HE y JA no (registro y ofertas-con-senal).
5. Hay una brecha: las campanas se corren con ROAS "real" distinto entre fechas (Serbia 1,33 el 10/12 y 0,24 el 12/12 con 5 ventas): una sola fecha engana.

## 3. Preguntas abiertas para el proximo historico
1. Con ingresos por campana (no solo ventas): cual es el ROAS real por oferta y por mercado, y el ticket real por oferta (AOV 100 USD es la meta; el ticket derivado de Serbia es 26,7)?
2. Por que la tabla de rendimiento por mercado esta vacia y por que fallo el bot de hoy (error de Meta)? Reparar la fuente antes de la proxima corrida.
3. Mente Estoica JP, Pesebre CZ, Dulces RO/GR, Cena HU, Carpeta CZ: alcanzan ROAS real 1,12 con 3 dias cerrados? Nada aqui se puede decir todavia.
4. Las 17 campanas "Sabiduria Oculta 13/12" (LT, EE, LV, MD, GP, MQ y otros paises chicos): vendieron? Solo 1 dia de datos (Lituania 6 ventas, 168 USD).
5. Japon S/O: 2.632 USD y 59,8 de costo por venta; se justifica o se apaga con la regla 45?
6. Las renovaciones con 5 anuncios nuevos: sostienen costo por venta bajo despues de 6+ dias?
7. Por que subio el costo por venta de S/O en los ultimos 4 dias (35,7 contra 33,9 promedio)? Fatiga o mezcla de mercados nuevos?
