# Propuesta aprendiz 2026-11-29: una oferta, un solo orquestador

Accion: ADD (cercana: INDEX linea 72 "lo toco otro chat", solo cubre pisar HTML, no el arranque).
Recurrencia: 1ra vez de esta causa.

Senal: llega "lanza X" / "modela X" y ya existe _staging/<oferta>/estado.md.
Causa raiz: lanzar-oferta y modelar-oferta arrancan sin mirar si otro chat ya orquesta esa oferta.

## Leccion propuesta: 04-lecciones/2026-11-29-una-oferta-un-solo-orquestador.md
---
type: leccion
created: 2026-11-29
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
---
# Una oferta, un solo orquestador
## Punto clave
La misma orden de lanzar en dos chats a la vez = dos orquestadores sobre la misma tienda y staging:
se pisan, duplican piezas y ninguno cierra. Antes de arrancar se mira estado.md.
## Accion
Al recibir lanza/modela X: si _staging/<oferta>/estado.md existe y se toco en las ultimas 6 h, no arrancar
otro orquestador. Decirle a Franco en una linea "ya lo esta armando otro chat, sigo uno solo" y continuar
desde estado.md (retomar, no rehacer). Al arrancar, anotar en estado.md el CHAT id y la hora.
Ejemplo: oferta de comic biblico 2026-11-29: landing pisada, pixel duplicado, ebook hecho 2 veces, campana sin armar.

## Linea de INDEX (productos-digitales)
- **Recibis lanza/modela X y ya existe _staging/<oferta>/estado.md** -> tocado <6 h = otro chat orquesta: no arrancar otro, seguir desde estado.md. [[2026-11-29-una-oferta-un-solo-orquestador]]

## Linea de checklist (lanzar-oferta y modelar-oferta)
2026-11-29 | lanzar-oferta, modelar-oferta | Antes de orquestar, mira _staging/<oferta>/estado.md: tocado <6 h = no arranques otro; segui ese desde estado.md. [[2026-11-29-una-oferta-un-solo-orquestador]]

## Parche
Skills lanzar-oferta y modelar-oferta, Paso 0, primera linea: "Si _staging/<oferta>/estado.md tiene mtime <6 h: no abrir orquestador nuevo; avisar 1 linea y retomar desde estado.md. Al arrancar, escribir CHAT=<id> y hora en estado.md."

## Pendiente (no es bloqueo del sistema)
Pendiente: hook PreToolUse que niegue Write/Edit/guardar_html en _staging/<oferta> si DUENO.txt es de otro chat (resolver identidad padre vs claude -p).
