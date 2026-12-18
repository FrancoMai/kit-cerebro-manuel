# Propuesta aprendiz 2026-11-21: B-roll con 0 fuentes repetidas por creativo
Accion: UPDATE (leccion [[2026-11-19-b-roll-variado-minimo-4-videos-tiktok]], INDEX linea 95, video-auditor 7-quater, creador-creativos punto 11). Recurrencia: 3er strike (2026-11-19, 2026-11-20, 2026-11-21).

Senal: armando B-roll de un video; script de render con pool de N videos cortados en tramos secuenciales.
Causa raiz: el pool de fuentes (4-5) era menor que la cantidad de tomas y el autochequeo media % por fuente y repeticion ENTRE videos, nunca repeticion DENTRO del creativo.

## Texto a sumar a la leccion (Punto clave)
Cada toma de B-roll de un creativo sale de un video de TikTok distinto: 0 fuentes repetidas por creativo. Se bajan fuentes >= tomas ANTES de renderizar; si faltan, se bajan mas (regla 63), nunca se recorta la misma fuente en tramos. El check "% por fuente" no sirve: se cuenta fuentes unicas == tomas. Ej.: rodilla IT 2026-11-21, pool de 4-5 videos, aprobado igual.
Accion: script de render falla si len(set(fuentes)) < len(tomas); video-auditor lo recuenta desde la lista de tomas.

## Linea de INDEX (reemplaza la 95)
- [meta-ads] Armando B-roll de un video (oferta nueva) -> cada toma de un TikTok distinto, 0 fuentes repetidas por creativo; bajar fuentes >= tomas antes del render. [[2026-11-19-b-roll-variado-minimo-4-videos-tiktok]]

## Linea de checklist
- 2026-11-21 | video-auditor, creador-creativos | Fuentes unicas por creativo = tomas de B-roll; si una se repite, CORREGIR y bajar mas antes del render. [[2026-11-19-b-roll-variado-minimo-4-videos-tiktok]]

## Parches (no aplicados)
- video-auditor, compuerta 7-quater: reemplazar el criterio por "len(set(fuente por toma)) == n tomas de B-roll del creativo; cualquier repetida = CORREGIR (no clones)".
- creador-creativos, punto 11 MONTAJE: agregar "Antes de renderizar: fuentes TikTok bajadas >= tomas; el script aborta si una fuente se usa en 2 tomas del mismo video."
- anuncios-video (skill): mismo parche que creador-creativos en su paso de montaje.
