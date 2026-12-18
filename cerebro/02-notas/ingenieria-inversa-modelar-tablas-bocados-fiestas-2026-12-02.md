---
type: nota
created: 2026-12-02
tags: [productos-digitales, ofertas, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-12-02 (correcciones de Franco sobre Tablas y Bocados RO+GR)"
---
# Ingenieria inversa: modelar "Tablas y Bocados para las Fiestas" (RO + GR)

## Punto clave
Se lanzo en ~3,5 h con modo hibrido (trabajador de fondo + vigilante), pero salio con 3 fallas que Franco tuvo que ver: el libro no cumplia el NUMERO de la promesa, la landing tenia contador + boton bajo la portada, y el precio front quedo debajo del piso. Las tres las tenia que frenar un auditor y no lo hizo.

## Recorrido
1. Candado + pedido-trabajador.md + lanzar-trabajador.ps1 + vigilante: ok, 4 llamadas.
2. Frenado: plan Impultienda 60/60 tiendas; comprar cupos = plata, se pregunto a Franco (bien). Franco compro.
3. Trabajador termino: tiendas, ebook, videos, postcompra, Meta, vigia 6/6 ACTIVE. VEREDICTO LANZADA.
4. Franco marco 3 errores -> correcciones por retomar al trabajador.

## Errores, causa raiz y regla
| Error | Causa raiz | Regla para la proxima |
|---|---|---|
| "150 tablas y bocados" y el libro traia ~141 | el plan conto como "temas" esquema, ordenes, listas, brindis; ebook-auditor solo conto 150 items | NUMERO DE LA PROMESA = UNIDADES REALES del tipo prometido (recetas, rituales, ejercicios). Lo extra va aparte y no cuenta. ebook-auditor lista los N y BLOQUEA si alguno no es del tipo prometido |
| Contador + boton bajo la portada en el bloque 1 | landing-constructor uso la variante "hero con boton" (regla 56, solo avatar de impulso) sin que la ficha lo declare; landing-auditor aprobo | Default: portada -> directo dolores. Sin excepcion (Franco 2026-12-10: `hero_boton` eliminado, regla 56): contador o boton en bloque 1 = landing-auditor CORREGIR |
| Precio 12,90 EUR / 59 lei | el pedido decia "debajo de 14,90 EUR" y el investigador eligio el mas bajo, pisando el AOV (front 17,99-19,99 USD) | Front NUNCA debajo de 17,99 USD equivalente (Franco 2026-12-02), aunque el competidor sea mas barato; ganarle se hace con valor, no con precio. Si el pedido trae un tope, va entre 17,99 USD y ese tope; si no entra, 17,99 manda |

## Fallas de proceso (velocidad y tokens)
- Cupo de tiendas: chequear `impultienda_ver_plan` (tiendas usadas/limite) ANTES de lanzar; si faltan, avisar a Franco en el primer mensaje, no a la hora.
- Retomar con correcciones: el vigilante termina al ver el VEREDICTO-FINAL viejo. Antes de retomar, cambiar la linea a `VEREDICTO-FINAL: PENDIENTE (correcciones)` o el vigilante corta en falso.
- El trabajador retomado quedo quieto sin hacer el pedido: tras retomar, confirmar en 5 min que estado.md cambio; si no, SendMessage con la orden directa.
- Tokens: para mirar 1 bloque de la landing no leer el HTML entero (12k chars); grep del tramo o `leer_html` + buscar el marcador.
- Revisar el pedido de Franco contra las reglas duras ANTES de mandarlo al trabajador (aca, "debajo de 14,90" choca con el piso de AOV): una linea de aviso evita rehacer.

## Cierre (2026-12-03)
Correcciones LISTAS y verificadas: libro 150 recetas reales (12 capitulos), bloque 1 sin contador ni boton en RO y GR (visto en vivo), precio 89 lei / 15,90 EUR (RO base 19,35 USD). Campanas RO <ID> y GR <ID>, 6/6 ACTIVE desde 03/12 00:00 AR.
