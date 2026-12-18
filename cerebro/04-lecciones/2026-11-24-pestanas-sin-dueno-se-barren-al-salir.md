---
type: leccion
created: 2026-11-24
tags: [cerebro-ia]
status: activa
moc: "[[moc-cerebro-ia]]"
---
# Pestanas sin dueno: abrir por turnos.py y barrer al salir

## Punto clave
Se juntaron 32 pestanas de PDFs de ebooks (links firmados) en el Chrome de trabajo, sin dueno registrado y sin chat que las cerrara. Se abrieron por fuera de `turnos.py pestana`, asi que `cerrar-mias` y `salir` nunca las veian. La regla 69 ya pedia cerrar en el momento; faltaba una red de seguridad.

## Accion
1. Toda pestana (tambien un PDF o ebook para revisar) se abre con `turnos.py pestana --chat ID URL` y se cierra al terminar de mirarla.
2. Si una herramienta o agente abre una pestana por otro medio (CDP, claude-in-chrome), la cierra el mismo en ese turno.
3. `turnos.py salir` ahora tambien corre `barrer`: cierra pestanas SIN dueno que sean PDF o link firmado de ebooks. Gmail, paneles y login no se tocan.
4. Al abrir un chat que usa el navegador, mirar `turnos.py estado`; si hay mas de ~5 pestanas ajenas, `barrer`.
Caso: 36 pestanas abiertas, 32 eran ebooks sin dueno; Franco no sabia que chat las abrio.
