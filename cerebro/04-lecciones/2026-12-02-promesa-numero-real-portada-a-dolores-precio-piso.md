---
type: leccion
created: 2026-12-02
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
area: productos-digitales
recurrencias: 2
validada: 2026-12-02
source: "yo, sesion 2026-12-02 (Franco corrigio Tablas y Bocados RO+GR)"
---
# Promesa con numero = unidades reales; portada -> dolores; front >= 17,99 USD

## Punto clave
Tres fallas que pasaron TODOS los auditores en Tablas y Bocados RO+GR y las vio Franco. Cada una ahora vive como chequeo en el agente que la tenia que frenar.

## Que paso
1. Promesa "150 tablas y bocados": el libro traia 150 "temas", ~141 recetas (esquema, ordenes, listas, brindis contados como tablas).
2. Landing: contador + boton debajo de la portada en el bloque 1 (Franco: despues de la portada van directo los dolores).
3. Precio front 12,90 EUR / 59 lei: el pedido decia "debajo de 14,90 EUR" y se eligio lo mas bajo, pisando el piso de AOV.
4. Proceso: retomar al trabajador con correcciones dejo el VEREDICTO-FINAL viejo y el vigilante corto en falso; el trabajador retomado quedo quieto.

## Por que
Los auditores contaban items y estructura, no el TIPO de item ni el piso de precio; la variante "hero con boton" (regla 56) se uso sin que la ficha la declare.

## Como evitar
- ebook-auditor lista los N de la promesa y BLOQUEA si alguno no es del tipo prometido; lo extra va aparte y no cuenta.
- landing-constructor/auditor: portada -> dolores; contador o boton en el bloque 1 = CORREGIR, sin excepcion (Franco 2026-12-10: `hero_boton` eliminado, manda regla 56).
- oferta-investigador: front >= 17,99 USD equivalente por defecto (ideal 19,99+). SUPERSEDE 2026-12-10 (Franco): un precio que Franco fija en el pedido MANDA aunque quede bajo el piso; se avisa en 1 linea.
- Antes de retomar con correcciones: `VEREDICTO-FINAL: PENDIENTE` en estado.md y confirmar a los 5 min que el trabajador avanzo.
- 2026-12-09 (recurrencia 2, La Mente Estoica JP): retomar con -Mensaje dejo otra vez el VEREDICTO-FINAL viejo y el vigilante corto en falso. Compuerta aplicada: lanzar-trabajador.ps1 -Retomar archiva SIEMPRE VEREDICTO-FINAL y NECESITO-FRANCO.
- Chequear cupo de tiendas (`impultienda_ver_plan`) antes de lanzar.

## Senal de deteccion
Estas por aprobar un ebook con numero en la promesa, un bloque 1 de landing o un precio front, o por retomar un trabajador ya LANZADO -> detente y aplica los 5 puntos.

[[ingenieria-inversa-modelar-tablas-bocados-fiestas-2026-12-02]]
