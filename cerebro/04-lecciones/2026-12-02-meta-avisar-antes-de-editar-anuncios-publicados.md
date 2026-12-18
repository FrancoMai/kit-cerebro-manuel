---
type: leccion
created: 2026-12-02
tags: [meta-ads]
status: activa
moc: moc-meta-ads
severidad: grave
validada: 2026-12-02
---
# Avisar a Franco ANTES de editar anuncios ya publicados (error grave)

## Punto clave
Cambiar el creativo de un anuncio publicado (aunque sea solo apagar multianunciante o mejoras IA) es un CAMBIO IMPORTANTE para Meta: el conjunto vuelve a la fase de aprendizaje y el anuncio vuelve a revision (doc oficial: facebook.com/business/help/<ID> y /<ID>). Antes de tocar anuncios publicados, avisarle a Franco en simple que afecta el rendimiento y esperar su OK. Lo que se corrige siempre, sin tocar lo vivo, es lo NUEVO: todo anuncio nuevo sale de fabrica sin multianunciante, sin Secuencia y sin "Lo mas destacado del sitio web".

## Que paso
2026-12-02: para apagar multianunciante, Secuencia y "Lo mas destacado" se cambio el creativo de 103 anuncios activos en 32 campanas con una tarea automatica, sin avisar que eso reinicia el aprendizaje. Franco no lo sabia hasta que pregunto. Ademas la primera pasada dejo Secuencia y Lo mas destacado prendidos (faltaba format_transformation_spec). Franco freno la tarea y no quiere mas cambios sobre lo publicado.

## Regla
1. SOLO cambios MASIVOS (muchos anuncios publicados a la vez, varias campanas) = avisar ANTES: que cambia, cuantos anuncios/campanas, "vuelve a aprender y puede bajar el rendimiento unos dias", y esperar OK de Franco. Vale aunque el pedido sea de Franco. Lo normal NO se frena: luca_bot, escalas, apagados, vigia arreglando un rechazo, lanzar/clonar (Franco 2026-12-02).
2. Prohibido para siempre en todo anuncio nuevo: multianunciante, Secuencia, Lo mas destacado del sitio web. Se corrobora en CADA campana que se sube: payload-meta.py verificar + hook-armado-meta.py + abrir 1 anuncio en el Administrador y leer "Activada/Desactivada". Sin eso la campana no se da por publicada.
3. Lista de lo tocado el 2026-12-02: _staging/fix-multianunciante/campanas-tocadas.md (para medir el efecto).
