---
type: leccion
created: 2026-11-05
tags: [productos-digitales]
status: activa
recurrencias: 1
validada: 2026-11-05
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-11-05"
---

# La CP no es la tienda: cargar el pixel en la tienda real, no en la que tiene el nombre de la campaña

## Punto clave
- Una campaña (CP) y una tienda pueden tener nombres distintos. Antes de decir que una tienda "no existe", mirar la tienda que la campaña apunta (su landing/URL en el anuncio) y listar las tiendas con `impultienda_listar_tiendas`. - Si la tienda no aparece, buscar por URL o por el dominio del anuncio antes de concluir.


## Qué pasó
Franco pidió cargar el Pixel Comida en la tienda de la CP "francia". Busqué una tienda llamada "francia" en Impultienda, no la encontré y lo dije como hecho. Franco corrigió: "francia" es la campaña (cuenta publicitaria), la tienda es Nuggetsy PL. Lo dije sin mapear campaña contra tienda.

## Cómo evitar
- Una campaña (CP) y una tienda pueden tener nombres distintos. Antes de decir que una tienda "no existe", mirar la tienda que la campaña apunta (su landing/URL en el anuncio) y listar las tiendas con `impultienda_listar_tiendas`.
- Si la tienda no aparece, buscar por URL o por el dominio del anuncio antes de concluir.

## Señal de detección
- **Estás por cargar un pixel o token en Impultienda, o por decir que una tienda "no existe", porque la campaña tiene otro nombre → mapear campaña → URL → tienda antes de afirmar.**

## Dato de la misma sesión (aprobación)
- Cada cambio de pixel o token en Impultienda queda pendiente de aprobación del dueño, con un link que vence en 30 minutos. Si vence, se pide un nuevo link: no se reenvía como si estuviera aprobado.
