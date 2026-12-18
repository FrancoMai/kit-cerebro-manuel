---
type: leccion
created: 2026-11-29
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-29
moc: "moc-cerebro-ia"
source: "yo, sesion 2026-11-29"
---

# Herramienta compartida: leer la version actual antes de reescribir

## Punto clave
Un chat reescribio una herramienta compartida de ~/herramientas desde la version recordada y borro un control que otro chat habia agregado una hora antes. Las herramientas y los hooks los tocan varios chats a la vez.

## Qué pasó
Se reescribio entero (Write) un script compartido y se perdio lo agregado por otro chat.

## Por qué pasó
Se reescribio desde la version recordada, no desde la actual en disco.

## Cómo evitar
- Releer el archivo en disco justo antes de cambiarlo; preferir Edit puntual a Write entero.
- Si cambio desde que lo leiste, conservar lo agregado y probarlo despues.
- Anotar el cambio en 1 linea al tope del script (fecha, que agrega).

## Señal de detección
Vas a reescribir entero un script de ~/herramientas o un hook usado por varios chats.
