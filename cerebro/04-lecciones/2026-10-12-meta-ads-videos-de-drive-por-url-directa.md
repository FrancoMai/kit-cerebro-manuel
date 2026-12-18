---
type: leccion
created: 2026-10-12
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-12, ampliada hasta 2026-10-18), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 3
validada: 2026-10-13
moc: moc-meta-ads
---

# Creativos de Drive a Meta por URL directa (videos e imagenes)

## Punto clave
Usar https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t (carpeta compartida "cualquiera con el enlace"). Verificar con ads_get_ad_videos que queden "ready". Recurrencia 2 (imagenes): con IMAGENES esa URL falla ("Image Wasn't Downloaded", Meta respeta el robots.txt de ese dominio). Para imagenes usar <URL><ID> (con =s0 al final para el tamano original).


## Qué pasó
La skill mandaba bajar los creativos y alojarlos en un CDN propio; no habia token de meta_ads.py
ni config de shopify.py. Funciono pasarle a ads_creative_upload_media la URL de descarga directa
de Drive: 9 videos, hasta 92 MB, todos "ready".

## Por qué pasó
Las URLs de "ver" de Drive devuelven HTML, pero la de descarga directa de una carpeta publica
devuelve los bytes.

## Cómo evitar
Usar https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t (carpeta
compartida "cualquiera con el enlace"). Verificar con ads_get_ad_videos que queden "ready".

Recurrencia 2 (imagenes): con IMAGENES esa URL falla ("Image Wasn't Downloaded", Meta respeta el
robots.txt de ese dominio). Para imagenes usar <URL><ID> (con
=s0 al final para el tamano original). 10 de 10 subidas.

Fusion (2026-10-13, misma causa raiz): material libre de descorche. Pexels da 403 a curl en sus
paginas pero no en los archivos: buscar en Chrome (videos con ?orientation=portrait), sacar los
IDs y pasar images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg o la URL de videos.pexels.com
del redirect. Descartar content.pexels.com/aigc-bundle (anuncios IA).

Ampliacion (2026-10-18): pasar ganadores de una cuenta a otra (de una cuenta deshabilitada a una
viva). ads_get_ad_videos devuelve download_hd_url null. Lo que anduvo: ads_get_ad_preview del
creativo, bajar su preview_url y sacar del HTML el mp4 de video.*.fbcdn.net cuyo efg dice 720p;
esa URL publica entra con ads_creative_upload_media (2 de 2 "ready"). La miniatura grande es el
jpg t15.5256-10 del mismo HTML. Antes de subir, buscar si el video ya esta en la cuenta destino:
la duracion de ads_get_ad_videos coincide al milisegundo; confirmar con un cuadro (ffmpeg sobre
el mp4) porque la miniatura puede ser otro cuadro del mismo video.

## Señal de detección
Estás por subir creativos de Drive a Meta → probá primero la URL directa con uno solo (videos:
descarga directa; imágenes: lh3.../d/<ID>=s0). Material libre de descorche: links de Pexels desde
Chrome. Ganadores de otra cuenta: mp4 del HTML de ads_get_ad_preview, y antes buscá el mismo
video por duración en la cuenta destino.
