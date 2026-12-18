---
type: leccion
created: 2026-11-07
tags:
  - ofertas
  - meta-ads
status: activa
moc: moc-meta-ads
recurrencias: 2
---

# Anuncio con imagen incongruente y hook de Meta sin mapa de paginas

## Punto clave
Antes de decir que un anuncio esta listo: cada imagen tiene que mostrar el producto o el avatar real, y el hook de Meta tiene que tener su mapa de paginas cargado. Lo ultimo me lo perdi al dar por bueno el hook.

## Que paso
- Un cierre de video uso un bebe comiendo sandia para vender nuggets. Franco lo marco como incongruente.
- El hook de armado de Meta frenaba cualquier anuncio de Polonia porque no existia `paginas-por-dominio.json`. Lo reporte como "funciona" sin verificar el mapa.

## Por que paso
- Elegi fotos por parecido visual y por cantidad, sin revisar el sentido del producto.
- Di el hook por activo porque estaba registrado, no porque lo probara con el caso real.

## Como evitar
- Revisar la hoja de cuadros completa contra la oferta antes de entregar; descartar toda imagen que no muestre el producto, su uso o el avatar del mercado.
- Probar el hook de Meta con un caso real (dominio + pagina) y confirmar que el mapa existe.

## Senal de deteccion
- Estas por entregar un anuncio con fotos de stock → revisa cada cuadro contra el producto antes.
- Estas por dar por activo un hook → busca su archivo de datos y prueba un caso.
