---
type: leccion
created: 2026-11-11
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
validada: 2026-11-11
---
# Conector de claude.ai con 404 "Server not found": chat nuevo, no /mcp

## Punto clave
- Un conector de claude.ai (ej. Impultienda) que da 404 "Server not found" en una sesion tiene una referencia vieja guardada: reconectarlo con /mcp abre una URL que devuelve ese mismo error y no lo arregla.
- Se arregla abriendo un chat nuevo (los conectores se cargan al arrancar); si sigue, quitar y volver a agregar el conector en claude.ai y abrir otro chat.

## Accion
Que paso: Impultienda quedo 404 toda la sesion mientras en la app de Claude Code estaba conectado; se perdio tiempo reintentando. Senal: estas por reintentar un conector con 404 "Server not found" -> detente, deja el estado en estado.md, avisa a Franco que abra chat nuevo y retoma desde el archivo. Entre tanto, rodea lo que se pueda (rclone para Drive).

## Reafirmada 2026-11-11 (noche, oferta higado graso PL)
- Se repitio: el conector cayo a mitad de subir portadas, se reintento 8 veces seguidas y al traspasar se le indico a Franco /mcp -> Authenticate (no sirve). Lo correcto: guardar el estado (ruta y vencimiento de la subida firmada) y pasar a chat nuevo; solo si el 404 sigue ahi, quitar y re-agregar el conector.
- Si Franco duerme: el prompt de traspaso incluye plan B (Chrome de trabajo, regla 46) para no depender de el.
