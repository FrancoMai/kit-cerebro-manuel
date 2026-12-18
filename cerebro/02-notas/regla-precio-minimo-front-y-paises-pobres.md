---
type: nota
created: 2026-12-11
tags: [ofertas, productos-digitales]
status: vigente
moc: moc-ofertas
source: "Franco, sesion 2026-12-11"
---
# Precio minimo del front y paises pobres

## Punto clave
Oferta nueva: front >= 17,99 USD. Oferta ganadora (validada) y todo clon/duplicado de ganadora: >= 19,99 USD. Siempre redondear PARA ARRIBA en moneda local. Bumps, upsells y downsells suben en la misma proporcion que el front. Unica excepcion: India y Filipinas a 12,99 USD.

## Regla (Franco 2026-12-11, regla dura)
- Nueva (en test): piso 17,99 USD equivalente local.
- Ganadora (ROAS real >= 1,8 o escalada): pasa a minimo 19,99 USD; al duplicarla/clonarla, el clon nace en 19,99 si el original estaba en 17,99.
- Redondeo: solo hacia arriba al precio local lindo (nunca hacia abajo).
- Adicionales: congruentes con el front (factor nuevo/viejo, redondeo arriba). Tachado = precio / 0,25.
- 19,99 es PISO, no techo (Franco 2026-12-11): una ganadora puede ir a 21,99 / 24,99 / 27,99 USD o mas (con logica, nunca absurdo tipo 200) si los DATOS lo sostienen (precio de la competencia en la Biblioteca/landing, ventas, ticket). Toda suba sobre 19,99 se anota en la tabla de abajo y se compara contra el precio anterior (ventas, conversion, ROAS real de Impultienda) hasta saber cual vende mejor; si rinde peor, se vuelve.
- El precio que Franco fija en un pedido sigue mandando.

## Paises con precio menor (analisis 2026-12-11, ventas Impultienda 90 dias)
| Pais | Front | Dato |
|---|---|---|
| India | 12,99 USD | 28 ventas a 12,99 (antes 5,99), ticket 20,78 USD, Impul Pay |
| Filipinas | 12,99 USD | 0 ventas en 90 dias a 17,99 USD; mismo perfil de poder adquisitivo que India |
Probados y NO necesitan excepcion: Egipto/Marruecos/Arabia (venden a 19,99, ticket 25,38) y Turquia (vende a 19,99, ticket 20,12). Pais nuevo de muy bajo poder adquisitivo = solo con datos de ventas, y se agrega a esta tabla.

## Barrido inicial
2026-12-11: todas las tiendas de Impultienda ajustadas (solo precios). Detalle: _staging/precios-minimos-2026-12-11/. Terminado 2026-12-12: VERIFICACION.md 94 OK / 0 FALLA; Estonia sin tocar (candado de otro chat).

## Seguimiento de precios sobre 19,99 (comparar contra el anterior)
| Fecha | Oferta/mercado | Antes | Ahora | Motivo (dato) | Resultado |
|---|---|---|---|---|---|
