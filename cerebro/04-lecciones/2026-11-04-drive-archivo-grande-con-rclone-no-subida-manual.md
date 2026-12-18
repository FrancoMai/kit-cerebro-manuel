---
type: leccion
created: 2026-11-04
tags: [productos-digitales, cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-04
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-11-04 (libro de 25 MB: intente la extension de Chrome y el conector de Drive, ambos con tope; pedi subida manual a Franco dos veces)"
aliases: ["Drive: archivo grande con rclone, no subida manual"]
---

# Drive: archivo grande con rclone, no subida manual

## Punto clave
La extension de Chrome corta las subidas en 10 MB y el conector de Drive exige el archivo en base64 dentro de la llamada. Ninguno de los dos sirve para un PDF de 25 MB. La via que funciono: rclone (remoto `gdrive:`, autorizado una vez por Franco), sin comprimir ni dividir el archivo.

## Que paso
Franco pidio subir el libro de la oferta a la carpeta de Drive. Probe la extension y el conector, los dos fallaron por tope, y le pedi a Franco que lo subiera a mano. Franco lo rechazo: "subirlo a mano o tener que hacer algo yo no es una opcion". Recien despues encontre rclone.

## Por que paso
Tome el tope de la herramienta puente como si fuera el de Drive. Y busque la salida dentro del navegador en vez de buscar otra herramienta con credenciales.

## Como evitar
- Subida de archivos a Drive: rclone primero. Comando: `rclone copyto <pdf> gdrive:<nombre>.pdf --drive-root-folder-id <id>`. Verifica tamano (`lsl`) y MD5 contra el local. El progreso puede mostrar el doble del total; el dato bueno es el tamano del archivo remoto.
- Nunca comprimir ni partir el PDF para pasar un tope de herramienta.
- Carpeta en lector: share_file con permissionId "anyoneWithLink", role "reader".

## Senal de deteccion
Estas por subir un archivo grande a Drive y la extension o el conector dan error de tamano → detenete, corre rclone desde PowerShell con la ruta de `WinGet\Packages\Rclone.Rclone_...\rclone.exe`; no le pidas a Franco que lo suba a mano.
