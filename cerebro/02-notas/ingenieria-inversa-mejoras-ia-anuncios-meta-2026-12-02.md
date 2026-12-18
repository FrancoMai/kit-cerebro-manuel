---
type: nota
created: 2026-12-02
tags: [meta-ads, cerebro-ia]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-12-02 (Franco + Claude)"
---
# Ingenieria inversa: apagar multianunciante y mejoras IA en Meta (2026-12-02)

## Punto clave
Se perdieron horas y tokens por 3 cosas: (1) corregir en masa sin probar antes en 1 anuncio y mirarlo en el Administrador, (2) no saber que cambiar el creativo de un anuncio publicado reinicia el aprendizaje y no avisarle a Franco, (3) creer a la API cuando el Administrador mostraba otra cosa. Orden correcto: probar en 1 anuncio, comparar con lo que muestra el Administrador, avisarle a Franco el costo, recien despues aplicar en masa.

## Que se hizo y que salio mal
1. Pedido: sacar multianunciante, "Lo mas destacado del sitio web" y "Secuencia" de todos los anuncios.
2. Causa en el cerebro: si falta `contextual_multi_ads` OPT_OUT en el creativo, Meta prende multianunciante solo. El verificador leia `creative_features` en vez de `creative_features_spec` y nunca veia nada.
3. Primer lote (103 anuncios) armado solo con lo que decia la API. "Lo mas destacado" y "Secuencia" quedaron prendidos: dependen de `format_transformation_spec` (data_source none en carousel, sa_collection y video_slideshow). Lo encontro Franco con una captura. Se descubrio apagando a mano 1 anuncio en el Administrador y comparando el creativo que guardo.
4. El lote fue lento a proposito por el error 80004 (demasiadas llamadas): 1 anuncio cada 4-8 min y pausa si los medidores de uso pasan 25%. Meta no freno la cuenta.
5. Franco pregunto si esto afectaba el rendimiento. La pagina oficial de Meta dice que cambiar el creativo es un "cambio importante": el conjunto vuelve a aprender y el anuncio vuelve a revision. Se freno. Quedaron 103 anuncios en 32 campanas reiniciados; 90 siguen con Secuencia y Lo mas destacado prendidos (Franco decidio no tocar mas lo publicado).

## Que cambio para la proxima
- Los anuncios nuevos salen bien de fabrica: payload-meta.py, meta_ads.py y hook-armado-meta.py exigen los 3 campos. En cada campana se abre 1 anuncio en el Administrador.
- Cambio masivo sobre lo publicado = avisar antes (CLAUDE.md, Vigentes). Lo de todos los dias (luca_bot, escalas, vigia, lanzar/clonar) no se frena.
- Si la API y el Administrador no coinciden, manda el Administrador. Se mide 1 anuncio cambiado a mano antes de escribir el codigo.

## Ahorro de tokens
- Lo caro fueron 2 vueltas completas de lote + compactacion. Probar en 1 anuncio habria costado una sola llamada.
- Leer el log con un resumen en python (conteos), nunca entero.
- Preguntas "afecta el rendimiento?" se contestan con la doc oficial ANTES de empezar, no despues.

## Lo que queda
- Lista de campanas tocadas: _staging/fix-multianunciante/campanas-tocadas.md. Mirar el rendimiento a los 3-4 dias (2026-12-06).
- Lecciones: [[2026-12-02-meta-multianunciante-ausente-es-prendido]], [[2026-12-02-meta-cambios-masivos-de-a-uno-con-medidores]], [[2026-12-02-meta-avisar-antes-de-editar-anuncios-publicados]].
