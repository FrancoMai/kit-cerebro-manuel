---
type: leccion
created: 2026-11-07
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-07
moc: "moc-cerebro-ia"
source: "yo, sesion 2026-11-07 (medicion de transcripts del cerebro)"
---

# Leer capturas PNG completas quema el contexto en cada turno

## Punto clave
Una captura PNG leida con Read entra completa al chat (90-170 mil tokens) y se relee en cada mensaje siguiente. Usa la miniatura (miniatura.py, JPEG de 1024 px) o texto, nunca el original.

## Que paso
Medido en los transcripts: 417 lecturas de capturas completas (ojos.py y chrome-trabajo). El chat cd5cb110 llego a 674k de contexto con 334 turnos.

## Por que paso
Read devuelve la imagen entera sin achicarla, y nadie miraba el tamano. El costo aparece despues, en cada turno, asi que no se nota en el momento.

## Como evitar
- ojos.py guarda JPEG. Imagen de mas de 300 KB: correr miniatura.py y leer el -mini.jpg (hook-imagen-grande.py lo bloquea).
- Para verificar algo, sacar el texto primero (get_page_text o ojos.py).

## Senal de deteccion
Estas por leer un PNG o JPG de una captura -> correr miniatura.py antes; nunca el original.
