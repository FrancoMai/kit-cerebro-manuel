---
type: leccion
created: 2026-10-23
tags: [ofertas, landings, auditoria, clonado]
status: activa
recurrencias: 2
validada: 2026-10-23
moc: "[[moc-productos-digitales]]"
---

# Una landing "clonada" se copia y se audita contra la original

## Punto clave
1) Antes de tocar nada, captura de la original a ancho celular. 2) Replicar sección por sección, en el mismo orden y con el mismo diseño; solo cambia el idioma. Imágenes con texto: mismo fondo y tipografía (Playfair Display para estos títulos), texto nuevo en el idioma; se conserva el arte (dividisores, libros).


## Qué pasó
Para Polonia armé una landing con mi propio diseño (héroe oscuro, secciones nuevas, textos reescritos) en vez de copiar la página real de Shopify. Franco: "no se ve ni parecida a mi web real... entrá a Shopify, copiá el código de la web, traducilo al polaco al igual que las imágenes y listo". La original es una pila de imágenes a ancho completo (frase, libros, "Este libro es para ti si…", 2x1, beneficios), bloque de producto (imagen con cinta, título, precio, barra de visitantes, caja negra con contador, botón verde, garantía), imagen de bonos, reseñas.

## Por qué pasó
Leí el JSON de la plantilla y NO miré la página renderizada; reinterpreté en vez de clonar, y publiqué sin compararla con la original.

## Cómo evitar
1) Antes de tocar nada, captura de la original a ancho celular. 2) Replicar sección por sección, en el mismo orden y con el mismo diseño; solo cambia el idioma. Imágenes con texto: mismo fondo y tipografía (Playfair Display para estos títulos), texto nuevo en el idioma; se conserva el arte (dividisores, libros). 3) Auditar: `python ~/herramientas/comparar-landing.py <url original> <url copia> salida.png` y mirar lado a lado; no se entrega sin que coincidan estructura, orden y estilo. 4) Dejar anotado qué se cambió a propósito (cifras, contadores).

## Señal de detección
Estás por publicar o mostrar una landing "clonada" que no viste lado a lado con la original renderizada → detente: corré comparar-landing.py y corregí las diferencias.

## Recurrencia 2026-10-23 (Franco, 2ª vez en el día)
Tras corregirme, copié la landing de la tienda en ESPAÑOL (todo imágenes) y Franco dijo que el modelo correcto era la tienda en FRANCÉS: es su versión vigente, hecha en HTML nativo (bloque custom-liquid `eos-landing` con su CSS y JS). Qué hacer: antes de clonar, preguntarte cuál es la versión más reciente del dueño (la tienda del idioma más nuevo, no la más vieja) y verificarlo con él en una línea si hay dos candidatas. Con la versión francesa el trabajo fue: extraer el bloque tal cual (estilos incluidos), traducir cada texto, reemplazar el script del contador, rehacer solo las imágenes con texto (ChatGPT con sesión del dueño: adjuntar la imagen, pedir el reemplazo de textos, descargar el blob).
Herramientas: `comparar-landing.py` (lado a lado) y `auditar-landing.py <url> <idioma> [url_original]` (restos de idioma, botón a /checkout, precio, imágenes rotas, contadores, secciones vs original; veredicto ENTREGABLE/REVISAR).
