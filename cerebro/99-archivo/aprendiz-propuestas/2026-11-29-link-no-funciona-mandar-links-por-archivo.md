# Propuesta aprendiz 2026-11-29: "el link no funciona" = links directos por archivo

Accion: ADD (grep "link no funciona", "carpeta drive", "file/d" en INDEX, triage-reglas, atencion-triage y procedimiento-atencion: 0 matches). Recurrencia: 1ra vez.

## Senal de deteccion
Cliente escribe que el link de entrega (carpeta de Drive) no abre o esta vacio, sobre todo desde app de correo movil (Outlook Android).

## Causa raiz
Mandamos la entrega como link de CARPETA: falla en apps de correo moviles y, si la carpeta quedo vacia, el cliente no recibe nada.

## Leccion propuesta (04-lecciones/2026-11-29-atencion-link-no-funciona-links-directos-por-archivo.md)
---
type: leccion
created: 2026-11-29
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Atencion: "el link no funciona" = mandar un link directo por archivo
## Punto clave
Ante "el link no funciona", no se reenvia la carpeta: se manda un link directo por cada PDF (drive.google.com/file/d/ID/view) y el paso "copia el link y pegalo en Chrome". Antes, verificar que la carpeta tenga los archivos.
## Accion
1. Listar la carpeta de Drive de la entrega y confirmar que no este vacia (si lo esta, cargarla primero).
2. Responder con un link /file/d/ID/view por archivo, con su nombre, en el idioma del cliente.
3. Agregar: si no abre desde la app de correo, copiar el link y pegarlo en Chrome.
Caso: cliente FR en Outlook Android, carpeta vacia el 22-11 (corregida 26-11); resuelto con links por PDF el 29-11.

## Linea de INDEX (area productos-digitales)
- "El link no funciona" (carpeta Drive) -> verificar carpeta llena; link directo por archivo + "pegalo en Chrome". [[2026-11-29-atencion-link-no-funciona-links-directos-por-archivo]]

## Linea de checklist
- 2026-11-29 | atencion-triage | Ante "el link no funciona": verifica la carpeta y manda un link por archivo + "pegalo en Chrome". [[2026-11-29-atencion-link-no-funciona-links-directos-por-archivo]]

## Parche exacto
- Agente atencion-triage (.claude/agents/atencion-triage.md), seccion de casos de entrega: agregar la linea de checklist.
- 02-notas/procedimiento-atencion-gmail-<mail-soporte>.md, seccion de herramientas de lectura: "leer-todos2.js de _staging/gmail-atencion-2026-11-07 esta roto (salto de linea literal dentro de split); usar cdp.js + .expr en _staging/atencion-diaria/<fecha>/." (opcional: arreglar el script).
