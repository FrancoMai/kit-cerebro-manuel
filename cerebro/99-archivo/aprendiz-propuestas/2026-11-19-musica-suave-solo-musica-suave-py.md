# Propuesta aprendiz 2026-11-19: musica suave, solo musica_suave.py
Accion: ADD (leccion nueva) + ADD linea checklist. Recurrencia: 3ra falla de MEZCLA DE MUSICA (2026-11-08 checklist, 2026-11-09 musica baja y tarde, 2026-11-19 musica fuerte y ducking brusco; repetida en 2 chats) -> checklist en el agente/skill que falla, NO agente nuevo.

Senal: video con musica fuerte, o bajadas/subidas de musica audibles en frases clave (ducking brusco, fades exagerados).
Causa raiz: cada render mezcla la musica con niveles y rampas improvisados a mano, sin una herramienta unica ni medicion que lo frene.

## Leccion propuesta: 04-lecciones/2026-11-19-video-musica-suave-solo-musica-suave-py.md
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

## Linea INDEX (area meta-ads)
- Musica fuerte o bajadas/subidas bruscas en frases clave -> mezclar SOLO con ~/herramientas/musica_suave.py y pasar video-auditor 7-ter (saltos <=1,5 dB/0,1 s, bajada <=8 dB, musica >=12 dB bajo la voz). [[2026-11-19-video-musica-suave-solo-musica-suave-py]]

## Linea checklist (reglas-de-franco-para-agentes.md)
- 2026-11-19 | creador-creativos / anuncios-video | Mezcla la musica SOLO con musica_suave.py (sin volumen ni ducking a mano) y medi 7-ter antes de entregar. [[2026-11-19-video-musica-suave-solo-musica-suave-py]]

## Parche (no aplicado)
- .claude/agents/creador-creativos.md, seccion de render/audio: agregar "Musica: SOLO py -3 ~/herramientas/musica_suave.py; prohibido volume/sidechaincompress propios."
- skill anuncios-video SKILL.md, paso de mezcla de audio: misma linea, reemplazando cualquier nivel de musica fijo.
APRENDIZAJE: toda mezcla de musica pasa por una sola herramienta medida; nada de niveles a mano.
