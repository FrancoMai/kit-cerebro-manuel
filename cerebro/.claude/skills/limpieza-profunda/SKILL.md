---
name: limpieza-profunda
description: Limpieza PROFUNDA del disco de Franco. Usar cuando Franco diga /limpieza-profunda, "limpieza profunda", "analiza que mas se puede liberar". Corre la limpieza rapida (sin preguntar) y despues ANALIZA todo lo demas y PROPONE una tabla; lo de la tabla NO se ejecuta hasta que Franco apruebe fila por fila.
---

# Limpieza profunda (Franco 2026-12-14)

## Paso 1 - Rapida (se ejecuta sola)
Correr la skill `limpieza-rapida` entera y anotar su resultado.

## Paso 2 - Analisis (solo lectura, NO borrar)
Medir y explicar (GB, ultima vez usado, que lo genero):
- Disco: libre/usado y comparacion con la ultima medicion de `~/herramientas/logs/limpieza-rapida.log`.
- Top carpetas de ~ y AppData\Local (que crecio y por que).
- `cerebro\_staging`: por carpeta. Activa = gasto Meta de HOY + ultimos 7 dias en TESTEOS GLOBAL (<ID>), ESCALA Winners (<ID>) o ESCALA GLOBAL S/O (<ID>) (Franco 2026-12-18) (last_7d no incluye hoy: sumar date_preset=today), o DUENO.txt <72 h, o trabajador vivo / cola de ofertas. Ante la duda = activa.
  - Apagadas: proponer borrar lo regenerable (clips TikTok, renders intermedios, frames, audios intermedios, node_modules, remotion, tmp) y comprimir lo final (videos finales, imagenes generadas, ebook, portadas, .md/.json) en `<carpeta>.zip`, verificar el zip y moverlo a `iCloudDrive\Respaldos\Ofertas apagadas\`. Fegato IT = molde: conservar clips. Los clips se re-bajan de TikTok si se rehace (Franco).
  - Activas: solo listar intermedios repetidos (v1/v2 con final existente, tmp).
- Programas con versiones viejas acumuladas (como CapCut 13 versiones = 20 GB): `AppData\Local\*\Apps`, `.vscode\extensions` duplicadas, `.local\share\claude\versions` (dejar 2), WinGet, `.codex\.tmp`, Claude-Data `vm_bundles`.
- Cachés grandes de apps (Edge cache solo con Edge cerrado, Spotify lo maneja Franco desde la app).
- Carpetas personales que podrian ir a iCloud "solo nube" (lo que Franco casi no abre). Studio One, Musica y Produccion, Native Instruments/Palette, Imagenes\Screenshots y "Videos editados" QUEDAN en la PC (Franco).
- Estado de iCloud: cuanto sigue subiendo; si nada sube en 24 h, reiniciar la app iCloud y avisar.

## Paso 3 - Entregar a Franco
Tabla: que es | GB | ultimo uso | por que se puede | que pasa si se borra | accion propuesta (borrar / comprimir / mover a iCloud / dejar). Total liberable + recomendacion. Opciones numeradas. NO ejecutar nada del paso 2 sin su OK explicito.

## Siempre
- Nunca borrar dentro de iCloudDrive (se borra de la nube). Mover a iCloud = Move-Item dentro del mismo disco (no duplica); el original solo se considera respaldado cuando cada archivo figura solo en la nube.
- Packs de herramientas, carpetas operativas, notas del cerebro, ~/herramientas y programas en uso: intocables.
- Verificar por artefacto (medir antes/despues, contar archivos).
