# Propuesta 2026-11-18: ADD leccion titulo y descripcion de anuncio

Accion: ADD (grep en INDEX: no hay linea que cubra titulo/descripcion con emoji; solo el checklist 2026-11-10 los nombra sin senal propia). Recurrencia: 2da vez que el armador no aplica lo que ya esta escrito en su propio agente (1ra: 2026-11-10 mejoras de IA). Aun no 3 strikes; parche en el agente.

## Senal de deteccion
Anuncio cargado por API con titulo sin emoji y sin la oferta vigente, o descripcion vacia/sin estrellas. Caso: Fegato IT, camp <ID>, cuenta francia, 2026-11-18.

## Causa raiz
El armador cargo titulo y descripcion "limpios" por API y no copio el molde que ya estaba en su agente (reglas 5 y 6); nadie lo comparo con el molde antes de publicar.

## Leccion (archivo sugerido: 04-lecciones/2026-11-18-meta-titulo-y-descripcion-con-molde-fijo.md)
---
type: leccion
created: 2026-11-18
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Titulo y descripcion del anuncio siguen un molde fijo
## Punto clave
Todo anuncio lleva titulo "🎁 -75% OFF · <oferta vigente>" (regalo primero, texto = la oferta de la ficha) y una descripcion "⭐⭐⭐⭐⭐ 5/5 - <frase corta en el idioma del mercado> ✅" en video_data.link_description. Sin emoji o sin oferta = falla.
## Accion
1. Armar: copiar el molde de meta-armador (reglas 5 y 6); el texto sale de la ficha, nunca retipeado.
2. Auditar: leer title y link_description de cada anuncio publicado y compararlos con el molde.
3. Ejemplo: Fegato IT, 3 anuncios salieron sin emoji ni oferta; corregidos y publicados.

## Linea de INDEX
- **Cargas titulo/descripcion de un anuncio Meta** -> titulo "🎁 -75% OFF · oferta vigente"; descripcion "⭐⭐⭐⭐⭐ 5/5 - frase ✅" en video_data.link_description; leer lo publicado. [[2026-11-18-meta-titulo-y-descripcion-con-molde-fijo]]

## Linea de checklist (<=220)
- 2026-11-18 | meta-armador, meta-auditor | Titulo = "🎁 -75% OFF · oferta vigente" y descripcion "⭐⭐⭐⭐⭐ 5/5 - frase ✅" en link_description; el auditor los lee en el anuncio publicado. [[2026-11-18-meta-titulo-y-descripcion-con-molde-fijo]]

## Parche exacto
- meta-auditor.md, seccion 0a (linea 15): agregar "(7) title empieza con 🎁 y nombra la oferta vigente de la ficha; (8) link_description con ⭐⭐⭐⭐⭐ 5/5 ... ✅; falta = CORREGIR".
- meta-armador.md, linea 54 puntos 5 y 6: agregar "copiar literal el molde; el payload se compara con este molde antes de publicar".
