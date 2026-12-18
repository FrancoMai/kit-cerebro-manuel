# Propuesta aprendiz 2026-11-20: clips unicos por tramo y emocionales
Accion: UPDATE de [[2026-11-09-video-montaje-microcortes-cortes-mal-puestos-y-fragmentos-repetidos]] (ya prohibia tramos repetidos). Recurrencia: 2da-3ra vez misma causa -> checklist mecanico, no agente nuevo.

## Senal de deteccion
Franco rechaza tandas porque el mismo clip de TikTok aparece varias veces en un creativo, o los clips son neutros/no emocionales, o las tandas se parecen.

## Causa raiz
La regla de no repetir era texto sin conteo: nadie compara cantidad de clips fuente distintos contra cantidad de tramos de B-roll, ni mide emocion ni diferencia entre tandas.

## Texto a agregar en la leccion (Punto clave + accion)
## Punto clave
Dentro de un video, cada tramo de B-roll sale de un clip fuente DISTINTO: nunca reusar cortes del mismo clip.
Clips virales y emocionales (cara, reaccion, dolor visible), congruentes con la frase y el producto. Cada tanda nueva usa clips y gancho distintos a la anterior.
Accion: antes de renderizar, tabla tramo -> clip fuente -> frase -> emocion; correr autochequeo: clips_unicos == tramos_broll y cero clips compartidos con la tanda previa. Si falla, buscar mas clips en TikTok, no reusar.
Ejemplo: tandas rechazadas de una oferta italiana (2026-11-20).

## Linea de INDEX (append a la entrada existente de montaje, linea 17)
; cada tramo de B-roll = clip fuente distinto (clips_unicos == tramos), emocional y congruente; tanda nueva sin clips de la anterior (2026-11-20).

## Checklist (<=220)
- 2026-11-20 | creador-creativos, video-auditor | Contar clips unicos == tramos de B-roll; clips emocionales y congruentes; cero clips de la tanda previa | leccion montaje 2026-11-09

## Parches exactos
- creador-creativos, regla 11 MONTAJE (linea 126), agregar: "Autochequeo antes de render: tabla tramo->clip fuente->emocion; clips_unicos == tramos_broll; ningun clip de la tanda anterior; si no alcanza, mas TikTok."
- video-auditor, paso 2 hojas de cuadros (linea 35): agregar: "Contar clips fuente distintos vs tramos de B-roll: si clips_unicos < tramos, clip neutro/no emocional, o clip compartido con la tanda previa = CORREGIR."
