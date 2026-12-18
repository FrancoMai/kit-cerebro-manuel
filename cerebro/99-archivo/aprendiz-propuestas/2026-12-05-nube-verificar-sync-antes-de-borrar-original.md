# Propuesta aprendiz: verificar sincronizado en la nube antes de borrar el original

Accion: ADD (grep "icloud", "robocopy", "limpieza de disco" en INDEX, notas, agentes y skills = 0 matches). Recurrencia: 1ra vez.

## Senal de deteccion
Mover algo a una carpeta de nube (iCloud Drive, OneDrive, Google Drive) para "subirlo y despues borrar el original" en una limpieza de disco.

## Causa raiz
Se trato "copiado a la carpeta de nube" como "subido": la carpeta es local y si el cliente de sync se cierra (lo cerro el usuario al tocar la app) nada sube.

## Leccion propuesta (04-lecciones/2026-12-05-nube-verificar-sync-antes-de-borrar-original.md)
---
type: leccion
created: 2026-12-05
tags: [cerebro-ia]
status: propuesta
moc: pendiente
source: "Franco, chat limpieza de disco 2026-12-05"
---
# Antes de borrar el original, verificar que la nube lo sincronizo

## Punto clave
Copiar a la carpeta de iCloud/OneDrive/Drive no es subir.
Antes de borrar el original: (1) el proceso de sync corre (iCloudDrive.exe, OneDrive.exe...), (2) cada archivo figura sincronizado (estado de la nube, no solo presente),
(3) se reverifica al final. Si el proceso se cae a mitad, no se borra nada y se avisa en una linea.

## Accion
Tras copiar: `Get-Process iCloudDrive` (o el cliente que toque); estado por archivo (icono/atributo de la nube o conteo en la web). Recien con todo sincronizado se borra el original (y solo con OK de Franco, regla 2).

Caso: copia de iPhone (Apple\MobileSync) copiandose con robocopy a iCloudDrive cuando el proceso iCloudDrive se cerro al tocar la app.

## Linea de INDEX
- Senal: subir a nube y borrar el original -> verificar proceso de sync vivo y cada archivo sincronizado antes de borrar. [[2026-12-05-nube-verificar-sync-antes-de-borrar-original]]

## Linea de checklist (reglas-de-franco-para-agentes.md)
- 2026-12-05 · limpieza de disco · Antes de borrar un original subido a la nube, verificar proceso de sync vivo y cada archivo sincronizado. [[2026-12-05-nube-verificar-sync-antes-de-borrar-original]]

## Moldes a cambiar
`propagar-regla.py buscar icloud` = 0 moldes. No hay agente ni skill de limpieza de disco: sin parche. Patron viejo para `viejo`: no existe.
