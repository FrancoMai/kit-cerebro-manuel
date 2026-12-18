---
name: limpieza-rapida
description: Limpieza RAPIDA y segura del disco de la PC de Franco. Usar cuando Franco diga /limpieza-rapida, "limpieza rapida", "libera espacio rapido". Borra solo lo regenerable ya aprobado y libera de la PC lo que iCloud YA subio (sin borrarlo de la nube). No pregunta: todo lo que hace esta aprobado por Franco (2026-12-05 y 2026-12-14).
---

# Limpieza rapida (Franco 2026-12-14)

1. Correr: `powershell -NoProfile -ExecutionPolicy Bypass -File ~/herramientas/limpieza-rapida.ps1`
   Hace, en este orden, y mide el espacio de cada paso:
   - Temporales de %TEMP% con mas de 7 dias (nunca la carpeta `Temp\claude`).
   - Volcados de errores (CrashDumps).
   - Caches de paquetes con SU comando: `npm cache clean --force`, `pip cache purge`, `uv cache prune` (solo lo no usado).
   - earshot `decoded` sin uso hace 21+ dias (lo reciente lo usa `musica_congruente.py`).
   - iCloud: `icloud-liberar.ps1` = "Liberar espacio" oficial de Windows (attrib +U) SOLO en `iCloudDrive\PC Franco` y `iCloudDrive\Respaldos`. Windows solo saca de la PC lo ya sincronizado.
2. Leer la salida (log en `~/herramientas/logs/limpieza-rapida.log`) y contarle a Franco: GB liberados por paso, libre final, y en iCloud cuantos archivos ya estan solo en la nube y cuantos siguen subiendo.

## Nunca (reglas duras)
- NUNCA borrar nada dentro de `~\iCloudDrive`: se borra tambien de la nube. Solo "Liberar espacio".
- Un original que se subio a iCloud se borra de la PC solo si TODOS sus archivos figuran solo en la nube (atributo 0x400000 / StorageProviderState) y el proceso iCloudDrive corre. Estado 4 = pendiente de subir, 10 = incompleto: NO se toca.
- Nada del cerebro (_staging incluido), ~/herramientas, programas, Descargas, Videos, OneDrive, packs (pack-edicion-enzo, paquete-fran-extraido, jurado, ebook-muestra), modelos whisper large-v3-turbo y medium.
- Cualquier otra cosa = va a /limpieza-profunda como propuesta, no se borra.
- Los numeros se verifican midiendo el disco (regla 9); si otras sesiones escriben a la vez, el total puede dar negativo: decirlo asi.
