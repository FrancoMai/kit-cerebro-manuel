---
type: leccion
created: 2026-11-09
tags: [meta-ads]
status: activa
recurrencias: 1
validada: 2026-11-09
moc: moc-meta-ads
source: "yo, sesion 2026-11-09 (correccion de Franco sobre los 5 videos Nuggets PL, anuncios-finales-5)"
---

# Musica baja y tarde, compuertas "NO CORRIDA" y jurado simulado en los 5 videos Nuggets PL

## Punto clave
Los 5 videos salieron con la musica baja y arrancando tiempo despues del segundo 0. Nadie escucho ni midio el audio, no corrio congruencia-auditor, el jurado fue simulacion y la verificacion fue solo fecha/duracion/volumen leidos del reporte del agente. Ningun reporte de agente prueba el audio: se mide el stem.

## Reflexion
- **Que paso:** creador-creativos mezclo sin medir musica por tramo y entrego con compuertas en "NO CORRIDA"; video-auditor solo pedia "musica exista", sin exigir 0,0 s ni nivel; el orquestador verifico el reporte, no el artefacto.
- **Causa raiz:** las compuertas permitian entregar con "NO CORRIDA" y el audio solo se verificaba por LUFS total (proxy), que no ve si la musica falta al inicio ni si es baja bajo la voz.
- **Regla:** (1) musica audible desde 0,0 s: RMS de 0 a 1 s del stem de musica > piso (no silencio); (2) nivel de musica en la mezcla medido (musica audible bajo la voz, subida en la solucion, voz inteligible); (3) congruencia-auditor y jurado a ciegas (agentes reales, sin ver el veredicto esperado) obligatorios antes de entregar; (4) nada se entrega con "NO CORRIDA": una compuerta no corrida = se corre, no se declara.
- **Senal de deteccion:** vas a decir "videos listos" con alguna compuerta en NO CORRIDA, o dando por buena la musica por LUFS/duracion/fecha del reporte → detente: mide el stem de 0 a 1 s y el nivel de musica, y corre congruencia-auditor y jurado.
- **Recurrencia:** 2da vez de "se verifico el reporte y no el artefacto" en videos (ver 2026-11-08). Si hay una 3ra: checklist ya esta en agentes; escalar a hook que bloquee entrega con NO CORRIDA.

Relacionado: [[2026-11-08-video-anuncio-checklist-pre-entrega-musica-clips-paginas-gancho]], [[2026-11-04-ofertas-render-fallido-reusa-el-archivo-viejo]].
