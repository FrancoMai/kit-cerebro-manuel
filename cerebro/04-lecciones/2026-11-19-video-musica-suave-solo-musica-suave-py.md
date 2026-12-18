---
type: leccion
created: 2026-11-19
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-11-19 (correccion repetida)"
---
# Musica de video: suave y siempre con musica_suave.py
## Punto clave
Toda mezcla de musica sale SOLO de `~/herramientas/musica_suave.py` (base 0.05, duck 0.55 ~-5 dB, rampas coseno 1,2 s, cierre x1,5 en 2 s). Nunca volumen ni ducking a mano. video-auditor regla 7-ter bloquea saltos >1,5 dB por 0,1 s, bajadas >8 dB o musica a menos de 12 dB bajo la voz.
## Accion
1. Render: mezclar con musica_suave.py, sin filtros volume/sidechain propios.
2. Medir antes de entregar (7-ter). Si falla, se ajusta en el script, no en el video.
Ejemplo: 2026-11-19 todos los videos sonaban con musica fuerte y bajadas bruscas en frases clave.
