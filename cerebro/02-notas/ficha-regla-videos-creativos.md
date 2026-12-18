---
type: ficha-regla
created: 2026-12-11
version: 2026-12-11
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "CLAUDE.md vigente, literal (generar-fichas.py v2); texto largo en [[claude-md-texto-completo-2026-12-11]]"
aliases: [Ficha Videos y creativos]
---
# Ficha de reglas: Videos y creativos

SUBTITULOS A MITAD DE PANTALLA (Franco 2026-12-18, unico cambio): en todo video nuevo (ofertas nuevas, modeladas y clones) los subtitulos van casi en la mitad de la pantalla (plantilla v3: top 960 de 1920; gancho 880; SubsV 1000), nunca abajo, para que los botones de Facebook/Instagram no los tapen; todo lo demas del formato queda igual. Archivos: ~/.claude/skills/anuncios-video/references/plantilla-v3.tsx y plantilla-v3-aprobada-anuncio1.tsx (Subs top), template-anuncio|reel/src/video.tsx y reel.tsx (SubsV yAt). Respaldos .bak-2026-12-18.

## Punto clave
Reglas operativas de videos y creativos, LITERAL de CLAUDE.md; cada regla vive en UNA sola ficha. Manda lo vigente.
Cambiar una regla = CLAUDE.md + su ficha (propagar-regla.py). Historia y texto largo: [[claude-md-texto-completo-2026-12-11]].

## Reglas

### Vigentes (2026-10-31): leer esto primero
- FUENTE POR NUMERO (Franco, 2026-12-11): cada numero que se le muestra a Franco dice de que herramienta, tienda o cuenta sale. [[2026-12-11-mejoras-videos-claude]]

### Reglas duras
57. Ganchos de video de hooks virales probados (Franco, 2026-11-12): del nicho, nunca inventados; fuente en el guion. [[feedback-ganchos-virales-probados-siempre]]
59. Creativos de video: 6 compuertas (Franco, 2026-11-15): paginas quietas; gancho de TikTok del nicho con mas likes y fuente; gancho nunca repetido; B-roll viral sin texto; subtitulos; musica viral del nicho y mercado (2026-12-02). video-auditor bloquea. [[feedback-creativos-6-compuertas-video]]
61. Formato de edicion de video (Franco, 2026-11-16; clones: 70): portada desde el segundo 0, dolor en 0-3 s, subtitulos amarillos, cierre con portada, CTA y flecha. Libro >= mitad del tiempo (70% en los nuevos). Cero clips repetidos. [[formato-edicion-video-obligatorio-2026-11-16]]
63. Solo TikTok como banco de videos e imagenes (Franco, 2026-11-16).
64. Sin marca de agua en ningun video (Franco, 2026-11-16): musica baja con `musica_suave.py`; clips a H.264 30 fps sin audio. [[formato-edicion-video-obligatorio-2026-11-16]]

## Tambien aplican (viven en otra ficha)
- ver ficha-regla-ebooks-portadas: ESTILO COMPETENCIA EN VIDEOS Y EBOOKS; 73. Sin adornos ni marcas en las esquinas
- ver ficha-regla-landing-tienda: 20. Todo anuncio lleva los UTM de Impultienda

## Notas de detalle
- [[2026-12-11-mejoras-videos-claude]] [[feedback-ganchos-virales-probados-siempre]] [[feedback-creativos-6-compuertas-video]] [[formato-edicion-video-obligatorio-2026-11-16]]
