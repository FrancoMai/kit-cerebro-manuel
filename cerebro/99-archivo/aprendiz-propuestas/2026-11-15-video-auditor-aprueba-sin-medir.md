# Propuesta aprendiz 2026-11-15: video-auditor aprueba sin medir (UPDATE)

Accion: UPDATE (no ADD). La leccion [[2026-11-15-video-paginas-quietas-ganchos-tiktok-likes-subtitulos-musica-unica]] e INDEX linea 14 ya cubren libro quieto, gancho TikTok top likes unico, B-roll viral sin texto, subtitulos y 1 cancion. Falta lo nuevo: el auditor aprobo igual.

Senal: video-auditor da PASA y Franco encuentra paneo del libro, 2 musicas, gancho o B-roll sin fuente.
Causa raiz: el auditor aprueba leyendo el guion/reporte del creador en vez de medir el MP4 renderizado.
Recurrencia: 2da vez de "auditor aprueba sin evidencia del artefacto" (antes: 2026-11-09 musica baja, compuertas NO CORRIDAS). A la 3ra: checklist con script obligatorio dentro de video-auditor.

Parche a la leccion (agregar al final de "## Punto clave", <=300 chars):
"El video-auditor mide el MP4, no el guion: cuenta pistas de audio/canciones (1), revisa fotogramas del libro sin desplazamiento lateral, y exige URL + likes del TikTok de cada gancho y de cada B-roll. Sin evidencia anotada = BLOQUEAR."

INDEX linea 14, agregar al final: "; el auditor mide el MP4 (pistas, fotogramas, URL+likes), sin evidencia BLOQUEA."

Linea de checklist (video-auditor, 2026-11-15, <=220): "Medi el MP4 final, no el guion: 1 sola cancion, libro sin paneo lateral, gancho y B-roll con URL+likes del TikTok del nicho, subtitulos; falta evidencia = BLOQUEAR. [[2026-11-15-video-paginas-quietas-ganchos-tiktok-likes-subtitulos-musica-unica]]"
