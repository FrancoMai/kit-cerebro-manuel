---
type: leccion
created: 2026-11-04
tags: [ofertas, cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-04
moc: moc-cerebro-ia
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
---

# Un render que falla deja el archivo viejo y parece terminado

## Punto clave
Borrar `out/render.mp4` antes de renderizar, con `--concurrency=3` y la salida a un log. Después comparar hora y tamaño, y mirar cuadros sacados del archivo FINAL en un momento donde se vea el cambio. Si solo cambia el audio: `--codec=wav` y unirlo al video ya hecho (segundos en vez de 10 minutos).


## Qué pasó
El render de Remotion falló, y el paso siguiente (volumen y unión de audio) tomó el `out/render.mp4` anterior. Salió un "v2" con duración y LUFS correctos que era la versión vieja. Se notó porque pesaba exactamente lo mismo que la v1 (31.200.874 bytes). Antes, `render.sh` también había fallado por memoria con concurrencia 7, y funcionó con 4 o 3.

## Por qué pasó
El comando filtraba la salida con `grep` y `tail`, así que el error no cortaba la cadena. Duración y LUFS solo prueban que hay un video, no que sea el nuevo (regla 9).

## Cómo evitar
Borrar `out/render.mp4` antes de renderizar, con `--concurrency=3` y la salida a un log. Después comparar hora y tamaño, y mirar cuadros sacados del archivo FINAL en un momento donde se vea el cambio. Si solo cambia el audio: `--codec=wav` y unirlo al video ya hecho (segundos en vez de 10 minutos).

## Señal de detección
Estás por unir el audio o entregar después de un render → borrá antes el render viejo y confirmá hora, tamaño y un cuadro con el cambio en el archivo final.
