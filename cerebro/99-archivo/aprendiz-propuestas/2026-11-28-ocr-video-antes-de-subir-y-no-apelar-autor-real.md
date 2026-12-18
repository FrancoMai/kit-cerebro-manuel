# Propuesta aprendiz 2026-11-28: OCR cuadro por cuadro antes de subir video clonado

Accion: ADD (leccion nueva; INDEX no tiene "ocr"; la nota de ingenieria inversa TR lo propuso y nadie lo implemento). Recurrencia: 2da vez (TR 2026-11-23, RO 2026-11-28). A la 3ra: checklist obligatorio en clon-videos.

## Senal de deteccion
Meta rechaza un anuncio de video por "figura publica o marca" (o vas a subir un video clonado con portada o B-roll de libros).

## Causa raiz
La compuerta OCR de video quedo escrita en una nota y no como script ni paso de clon-auditor, asi que el clon copio la tapa con el autor real.

## Leccion propuesta: 04-lecciones/2026-11-28-video-clonado-ocr-cuadro-por-cuadro-antes-de-subir.md
---
type: leccion
created: 2026-11-28
tags: [meta-ads, productos-digitales]
status: activa
moc: moc-meta-ads
---
# Video clonado: OCR cuadro por cuadro antes de subir a Meta
## Punto clave
Un nombre de autor real, titulo de libro real o "ahora disponible en <idioma>" en cualquier cuadro = rechazo "figura publica o marca". Apelar no sirve: se arregla el video. Paso 2 veces (TR, RO "PS - ads 5").
## Accion
1. Antes de subir todo video: `py -3 ~/herramientas/ocr-difuminar-video.py <mp4> --permitidos <textos propios>` (OpenCV + rapidocr, difumina todo texto no permitido, verifica OCR = 0). ffmpeg con >100 overlays se cae: usar OpenCV.
2. Incluye portada desde el seg 0 y estantes/libros del B-roll.
3. Rechazo por figura publica/marca: el vigia NO apela; corre el script, sube el anuncio nuevo y borra el viejo (regla 65).
4. Cuadros temporales en carpeta fuera del vault (%TEMP%); nunca rm en el cerebro (regla 2).

## Linea de INDEX (meta-ads)
- Rechazo "figura publica/marca" o video por subir -> ocr-difuminar-video.py cuadro por cuadro (OCR 0); no apelar. [[2026-11-28-video-clonado-ocr-cuadro-por-cuadro-antes-de-subir]]

## Linea de checklist (Checklist aprendido)
- 2026-11-28 | clon-videos, clon-auditor, meta-vigia | OCR por cuadro a todo video antes de subir; rechazo de marca: arreglar, no apelar. [[2026-11-28-video-clonado-ocr-cuadro-por-cuadro-antes-de-subir]]

## Parches exactos (no aplicados)
- Herramienta: mover _staging/ro-ads5/cuadro.py a ~/herramientas/ocr-difuminar-video.py con args <mp4> --permitidos y salida "OCR restante: N".
- clon-auditor.md, despues de "## Compuerta ENTREGAS (2026-11-26)": "## Compuerta OCR VIDEO (2026-11-28): todo mp4 corre ocr-difuminar-video.py --solo-verificar; texto ajeno (autor, titulo real, 'disponible en') = BLOQUEAR a clon-videos."
- clon-videos.md, paso final: correr ocr-difuminar-video.py y anotar "OCR restante: 0" en estado.md.
- meta-vigia.md, seccion de rechazos: "figura publica o marca = no apelar; OCR + anuncio nuevo + borrar viejo."
- clon-extractor (ya pedido en nota TR, sin aplicar): marcar nombres propios del manifiesto como RIESGO-META.

APRENDIZAJE: una compuerta que solo vive en una nota no existe; se implementa como script y paso del auditor en el mismo ciclo.
