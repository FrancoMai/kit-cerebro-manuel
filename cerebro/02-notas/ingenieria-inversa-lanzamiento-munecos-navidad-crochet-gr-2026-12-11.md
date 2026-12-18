---
type: nota
created: 2026-12-11
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-12-11"
---
# Ingenieria inversa: lanzamiento Muñecos de Navidad a Crochet GR (modelada, 2026-12-11)

## Punto clave
Lanzada en ~10 h de reloj (orden 10/12 21:48 -> 3/3 anuncios aprobados 11/12 10:16, inicio 12/12 00:00 AR). Se perdieron ~6 h en esperas evitables (cola por tope 6 y saldo APIMart en el token) y una vuelta entera de ebook (4 figuras vs promesa de 50). Las tres causas quedan cerradas en moldes.

## Linea de tiempo (artefacto: _staging/oferta-munecos-navidad-crochet-gr/estado.md)
- 21:48 orden -> chat gerente: candado + pedido-trabajador.md + `gerente.py lanzar` -> EN COLA (6/6). El vigilante lo arranco 00:10.
- 00:10-01:50: brief, modelo, oferta (APROBAR v1), tienda/landing (APROBAR v4), postcompra, tracking (pixel+CAPI, Utmiflow, Clarity) — todo bien y en paralelo.
- Bloqueo: APIMart 402 (token 166041 con 0,047 USD). Franco "recargo" pero el saldo no llego al token. Reintento automatico frenado por poca memoria -> sesion quieta hasta que el chat la retomo 07:24.
- 07:40 portada APIMart; 08:10 ebook-auditor CORREGIR (4/50 figuras) -> +46 figuras; 09:35 videos APROBAR (6 vueltas, jurado v1/v3 AJUSTAR); 10:17 Meta + meta-auditor APROBAR; 10:16 vigia 3/3 ACTIVE.

## Errores y causa raiz
| Error | Costo | Causa | Arreglo (donde quedo) |
|---|---|---|---|
| Pedido EN COLA 2,5 h | velocidad | tope 6 de trabajadores | tope ilimitado (gerente.py, tablero.py, skill gerente, procedimiento) |
| Espera APIMart ~5,5 h | velocidad | cupo del TOKEN != saldo de la cuenta; reintento frenado sin retomar | lanzar-oferta: aviso pide subir cupo del token en la misma linea |
| Ebook 4/50 figuras | calidad + APIMart + 1 vuelta | auditor previo no contaba unidades vs numero de la promesa | ebook-auditor-previo: compuerta CANTIDAD DE LA PROMESA |
| Landing 4 vueltas | tokens | falso positivo: markdown de firecrawl muestra bloque de direccion oculto | lanzar-oferta: checkout se juzga por captura movil |
| Videos 6 vueltas | tokens | jurado AJUSTAR 2 de 3 | sin cambio: el jurado hizo su trabajo |
| Chat gerente: ruta de gerente.py mal (2 llamadas) | tokens | la skill da la ruta exacta y no la lei primero | leer el paso d de la skill antes de buscar |

## Razonamiento que funciono
- Chat = gerente: anotar y lanzar trabajador, no construir aca (el chat quedo en ~140k igual por las consultas de estado; responder estado leyendo solo `tail estado.md`).
- Sin portada realista no hay videos ni campana: se espero en vez de lanzar con portada puente (regla 55). Nada quedo en pausa sin dueno.
- Biblioteca GR con 8 vendedores (>=3): se aviso y se siguio, como pidio Franco.

## Pendiente
- Contar borradores en el Administrador de dia (Claude in Chrome, solo contar; todo se creo por API).
