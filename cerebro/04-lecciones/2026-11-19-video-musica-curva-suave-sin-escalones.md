---
type: leccion
created: 2026-11-19
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-11-19"
---
# Musica del video: curva suave, nunca escalones
## Punto clave
Todo render toma el volumen de musica de ~/herramientas/musica_suave.py (volumen_expr), nunca un volume con if/between propio. Base 0.06; en frase clave baja solo a ~45% (~-7 dB), rampas coseno 0,6 s; cierre sube suave a x1.8 en 1,2 s. Nunca silencio.
## Accion
- Creador: importar volumen_expr; prohibido escribir escalones de volumen a mano.
- Auditor: medir la curva de musica del stem (RMS cada 0,1 s): ningun salto > 3 dB en 0,1 s; voz >= ~18 dB sobre musica. Si hay escalon: CORREGIR.
- Ejemplo: render-pa.py y render-mn.py tenian base 0.10, clave x0.12 y cierre x3.5 de golpe; con musica_suave.py, voz ~21 dB sobre musica.
- Relacionada: [[2026-11-09-video-musica-baja-y-tarde-compuertas-no-corridas-reporte-no-es-evidencia]]

