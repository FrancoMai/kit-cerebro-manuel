---
type: nota
created: 2026-11-27
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-27 (clon S/O JP -> Israel)"
---
# Ingenieria inversa: clon Sabiduria Oculta Israel (hebreo) 2026-11-27

## Punto clave
Mejor clon hasta hoy en orquestacion: 1 sola corrida `claude -p` (antes 11-19) armo tienda, libros RTL, videos, Meta y auditores, APROBAR en la primera vuelta. Fallas: un cambio de orden a mitad de camino no llego al trabajador, y el chat principal gasto ~40k tokens en una sola lectura de borrador de Meta. Molde a repetir: `_staging/oferta-sabiduria-oculta-il/worker-clon.txt`.

## Como se razono (para repetirlo)
1. Skill clonar-oferta -> molde de worker del ultimo clon igual (JP) -> se adapto a Israel (RTL, ILS, fuente hebrea) y se lanzo en segundo plano. El chat principal solo lanza, espera y verifica.
2. Franco cambio la orden (multipais por idioma -> solo Israel). Matar y relanzar el trabajador podia duplicar la tienda: se dejo correr, se escribio el cambio en estado.md y se verifico el resultado en Meta.
3. El trabajador no releyo estado.md: armo el conjunto con 51 paises + idioma hebreo. El orquestador lo corrigio directo con 1 `ads_update_entity` (estaba en borrador, sin gasto). Despues el trabajador audito y activo ya con solo IL.

## Errores y causa
| Error | Causa | Arreglo |
|---|---|---|
| Conjunto armado con la orden vieja | El worker lee su prompt una vez; estado.md no se relee antes de Meta | Paso fijo en el worker: `grep "CAMBIO DE ORDEN" estado.md` antes de crear conjunto, auditar y activar |
| Edicion del worker-clon.txt no aplico | `sed` con `^SEGMENTACION` y el texto estaba a mitad de linea; no se verifico | Despues de todo sed: grep del texto nuevo (regla 9) |
| ~40k tokens en el chat principal | Lectura `object_state=draft` devuelve todo el arbol con 4 copys enteros | El targeting ya estaba en estado.md: actualizar directo sin leer el borrador, o leer en vivo con `fields:["targeting"]` |
| duplicar_tienda sin espacio (otra vez) | El plan cuenta los PDF de toda la cuenta | Ya previsto: crear_tienda + armar igual (hasta Unlimited 2026-12-14) |
| Libro principal fue lo ultimo (23:36) | Traduccion de 358 paginas RTL | Ya en el minuto 1; no se pudo acelerar mas: aceptado |
| Precio ILS sin ver como visitante IL | firecrawl salio por EE.UU. | Igual que PH: no reintentar, se confirma con la 1ra venta |
| Worker llego a ~350k de contexto | Un solo chat hace todo | Aceptable (1 corrida); si pasa 400k, separar Meta en 2da corrida |

## Mejoras aplicadas
- Skill clonar-oferta: seccion "Trampas medidas (clon IL)".
- Segmentacion pedida por idioma en muchos paises: Meta rechazo RU; locale hebreo = 28 (dato de terceros, Meta lo acepto). Guardado por si Franco lo pide cuando la oferta funcione.
- Orden de Franco 2026-11-27: primero 1 pais, multipais solo si funciona.
