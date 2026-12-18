# Propuesta aprendiz 2026-11-30: rechazo "figura publica o marca" = difuminar autor y titulo (procedimiento aprobado por Franco)

Accion: UPDATE de la propuesta pendiente `_staging/aprendiz-propuestas/2026-11-28-ocr-video-antes-de-subir-y-no-apelar-autor-real.md` (nunca se escribio: no existe la leccion ni ocr-difuminar-video.py). Se fusionan en UNA leccion. Recurrencia: 3ra vez (TR 11-23, RO 11-28, HU 11-30) = checklist dentro de meta-vigia y clon-videos, no agente nuevo.
Origen: acierto (Franco: "perfecto, lo hiciste bien", repetirlo). Nadie fallo.

## Senal de deteccion
Meta rechaza un anuncio de video por "figura publica o marca", o vas a subir un video con la tapa de un libro real.

## Causa raiz
La tapa usada en el video trae autor y titulo reales; el arreglo vivia en scripts de _staging sin ruta fija, asi que cada vez se redescubria.

## Leccion (04-lecciones/2026-11-28-video-clonado-ocr-cuadro-por-cuadro-antes-de-subir.md, reemplaza el texto de la propuesta del 28)
---
type: leccion
created: 2026-11-28
tags: [meta-ads, productos-digitales]
status: activa
moc: moc-meta-ads
---
# Rechazo por figura publica o marca: difuminar autor y titulo, no apelar
## Punto clave
Autor real o titulo real de un libro en cualquier cuadro = rechazo "figura publica o marca". No se pide revision: se arregla el video. Procedimiento aprobado por Franco (2026-11-30).
## Accion
1. OCR cuadro por cuadro (rapidocr) con palabras clave del autor y del titulo, original y traducido (ej. HARRY, JOSEPH, REVIVAL). Solo eso se difumina, nada mas.
2. Caja detectada se mantiene 6 cuadros; GaussianBlur sigma 18 (OpenCV; ffmpeg con muchos overlays se cae). Script: _staging/hu-ads1/blur.py (cambiar src y salida) -> a ~/herramientas.
3. Re-OCR = 0 coincidencias; subir el video con miniatura nueva.
4. Anuncio "<nombre> v2" con copy (emojis incluidos) y UTM identicos; borrar el rechazado (regla 65).
5. El mismo mp4 arreglado reemplaza ese video en toda campana que use el original.
6. Cuadros temporales en %TEMP%, nunca en el vault.

## Linea de INDEX (meta-ads)
- Rechazo "figura publica o marca" en video -> OCR rapidocr + blur autor/titulo (6 cuadros, sigma 18), OCR 0, v2 igual y borrar el viejo; no apelar. [[2026-11-28-video-clonado-ocr-cuadro-por-cuadro-antes-de-subir]]

## Linea de checklist (Checklist aprendido)
- 2026-11-30 | meta-vigia, clon-videos | Rechazo por figura publica o marca: no apelar; difuminar autor y titulo con OCR, OCR 0, anuncio v2 igual y borrar el viejo. [[2026-11-28-video-clonado-ocr-cuadro-por-cuadro-antes-de-subir]]

## Parches exactos (no aplicados)
- Herramienta: copiar _staging/hu-ads1/blur.py a ~/herramientas/ocr-difuminar-video.py con args `<mp4> <salida> --claves A,B,C` e imprimir "OCR restante: N" (antes: ro-ads5/cuadro.py, misma funcion; quedarse con blur.py).
- meta-vigia.md, seccion de rechazos: "figura publica o marca = NO pedir revision; ocr-difuminar-video.py con autor+titulo, OCR 0, miniatura nueva, anuncio v2 (copy y url_tags identicos), borrar rechazado, y reemplazar el mismo video en las otras campanas que lo usen."
- clon-videos.md, paso final: correr el script en modo verificar; "OCR restante: 0" en estado.md.
- clon-auditor.md: compuerta OCR VIDEO de la propuesta del 28 (sin cambios).

APRENDIZAJE: un arreglo aprobado que vive en un script de _staging se redescubre cada vez; se sube a ~/herramientas y al agente que lo dispara.
