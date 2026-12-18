---
type: leccion
created: 2026-11-18
tags:
  - meta-ads
moc: moc-meta-ads
status: vigente
source: "yo, sesion 2026-11-18 (correccion de Franco sobre Fegato IT)"
---

> Reemplazada por [[payload-dorado-anuncio-meta]] (nota unica) y [[2026-11-17-meta-anuncios-simples-nunca-flexibles]] (leccion viva) el 2026-11-18. Contenido absorbido.


# Titulo y descripcion del anuncio siguen un molde fijo (2026-11-18)

## Punto clave
Todo anuncio lleva titulo "🎁 -75% OFF · <oferta vigente>" (regalo primero, texto = la oferta de la ficha) y descripcion "⭐⭐⭐⭐⭐ 5/5 - <frase corta en el idioma del mercado> ✅" en video_data.link_description. Sin emoji o sin oferta = falla.

## Error
Fegato IT: el armador cargo titulo y descripcion "limpios" por API, sin emoji ni oferta, y no copio el molde que ya estaba en su agente (reglas 5 y 6).

## Accion
1. Armar: copiar literal el molde de meta-armador (puntos 5 y 6); el texto sale de la ficha, nunca retipeado.
2. Auditar: leer title y link_description de cada anuncio PUBLICADO y compararlos con el molde (meta-auditor 0a, 7 y 8).
3. Caso: Fegato IT (camp <ID>, cuenta francia), 3 anuncios corregidos y publicados.
