---
type: nota
created: 2026-10-31
tags: [productos-digitales, ofertas, meta-ads, cerebro-ia]
source: "yo, sesion 2026-10-31 (decision de Franco: APIMart para todas las imagenes; prueba de 1 imagen verificada en el archivo)"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["APIMart imagenes", "Generacion de imagenes con APIMart"]
---

# Generacion de imagenes con APIMart

## Punto clave
Todas las imagenes del negocio se generan con APIMart (modelo `gpt-image-2`), por el script `~/herramientas/apimart_imagen.py`. Cubre productos, bonos, upsells, interior de ebooks, portadas, imagenes de anuncios y miniaturas. El costo por imagen es de centavos (1K ~0,0085 USD, 2K ~0,015 USD, segun la pagina de APIMart; precio de proveedor, no oficial).

## Decision
- Franco decide usar APIMart para todas las imagenes (2026-10-31). La API directa de OpenAI queda como plan B si la calidad no alcanza.
- Videos: van por `apimart_video.py` (otro costo, se pide OK antes).
- Las webs no necesitan imagenes generadas por API; se arman con las plantillas de la oferta.

## Procedimiento
1. Clave: variable de entorno de usuario `APIMART_API_KEY` (ya cargada en Windows). Nunca va en markdown ni en el chat.
2. Piezas: un `piezas.json` con `slug`, `prompt`, `size` y `resolution` en la carpeta de trabajo `_staging/<entregable>/`.
3. Correr con `py -3 ~\herramientas\apimart_imagen.py piezas.json <carpeta-salida>`. Ver `--solo` para una sola pieza.
4. Verificar cada PNG abriendolo antes de entregarlo (el archivo existe, se ve bien, el texto es correcto).
5. Costo: antes de una tanda grande, mostrar cuantas piezas y cuanto cuesta. Gasta saldo: correr solo con orden de Franco.
6. El criterio de la oferta (marca y estilo) se lee antes de generar; el script tiene un freno que lo exige.

## Prueba de referencia (2026-10-31)
- 1 imagen 1:1 en 1K de una taza de ceramica sobre fondo gris. Costo 0,0085 USD. Resultado verificado visualmente: fotorrealista, sin texto ni logos.
- La calidad frente a ChatGPT y a la API directa de OpenAI aun no esta comparada (pendiente).

## Relacionadas
- [[ugc-ia-dopaminico-procedimiento]]: video UGC con persona de IA; usa APIMart para el video.
