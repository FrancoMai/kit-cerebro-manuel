---
type: leccion
created: 2026-11-30
tags: [meta-ads, ofertas, cerebro-ia]
status: activa
recurrencias: 3
validada: 2026-11-30
moc: moc-meta-ads
source: "Franco, sesion 2026-11-30 (oferta modelada con quiz RO Angelicales)"
---

# Regla escrita sin script que la cuente se repite

## Punto clave
Si un error ya tiene leccion y vuelve, la solucion no es mas texto: es un chequeo en script que lee el artefacto publicado y deja ROJO. Plantillas y archivos de staging que contradicen la regla se corrigen en el origen.

## Qué pasó
En la oferta modelada con quiz RO Angelicales (2026-11-30) Franco corrigio errores ya guardados: mejora IA extra prendida (optimizacion de destino), titulo/descripcion sin emoji ni la oferta de hoy y copy corto, presentacion sin portada y bonos con un emoji como portada.

## Por qué pasó
Las reglas vivian como texto que el auditor lee, pero ningun script contaba el artefacto. La plantilla de quiz-landing no pedia portada en presentacion ni img por bono. La optimizacion de destino la prende `degrees_of_freedom_spec.creative_features.standard_enhancements = OPT_IN` y `advantage_plus_creative_enhancements` NO lo muestra (medido 2026-11-30): el auditor miraba el campo equivocado.

## Cómo evitar
1. Mejoras IA: `payload-meta.py verificar <json de ads_get_creatives con advantage_plus_creative_enhancements + degrees_of_freedom_spec>`: enhance_cta e inline_comment OPT_IN; todo lo demas OPT_OUT, incluido standard_enhancements. Recien en VERDE va la linea `META-VERIF: ... | resto OPT_OUT` en estado.md.
2. Copy (`videos/copy-anuncios.md`): titulo y descripcion CON emoji y la oferta de hoy (-75%), sin estrellas ni 5/5; texto principal largo (7+ lineas) por video.
3. Landing con o sin quiz (`landing/publicada.html`): presentacion con >=1 img de portada + boton; bonos con 1 img por bono; emoji como portada = ROJO.
4. Los 3 juntos: `chequeo-lanzamiento.py compuertas <oferta>` (y dentro del chequeo completo para ofertas nuevas/modeladas; clones no).
Ejemplo: RO Angelicales 2026-11-30 da 5 ROJO de landing en la version corregida por Franco.
Complementa [[2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia]] (sus "descripcion estrellas" queda reemplazado: sin estrellas ni 5/5).

## Señal de detección
Un error que ya tiene leccion vuelve a aparecer, o estas por dar listo un anuncio o una landing (con o sin quiz) sin correr los 2 scripts.
