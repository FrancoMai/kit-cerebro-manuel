# Propuesta aprendiz: login de Franco = Claude arranca el flujo y le pasa link + codigo

Accion: UPDATE (leccion 2026-11-14-login-de-franco-chrome-visible-y-abierto + linea INDEX 80). Recurrencia: 2da vez de "login de Franco mal resuelto" (1ra 2026-11-14, Chrome cerrado). No es 3er strike.

## Senal de deteccion
Estas por pedirle a Franco que escriba, pegue o corra un comando (`! ...`, `gh auth login`, `az login`, `rclone config`, etc.) para iniciar sesion.

## Causa raiz
Se le delego a Franco un paso tecnico (tipear un comando con prefijo `!`) en vez de que Claude arranque el login y le deje solo la accion humana minima; y no se verifico por artefacto que el login quedo.

## Leccion (UPDATE de la existente, texto nuevo a agregar)
---
type: leccion
created: 2026-11-14
tags: [cerebro-ia]
status: validada
moc: moc-cerebro-ia
recurrencias: 2
---
## Punto clave
Login de Franco: Claude arranca el flujo, Franco solo hace la parte humana. Web = Chrome visible en la URL de login. CLI (gh, etc.) = Claude corre el login por codigo de dispositivo en segundo plano, lee el codigo y le pasa link + codigo. Nunca pedirle tipear un comando. Verificar el login antes de seguir.

## Que paso (2026-12-03)
Se le pidio a Franco escribir `! "C:\Program Files\GitHub CLI\gh.exe" auth login --web`. Lo pego en un mensaje normal, creyo estar conectado y no se ejecuto nada (`gh auth status`: not logged in).

## Como evitarlo (CLI)
1. Correr `gh auth login --web` (o el flujo de dispositivo del CLI) con run_in_background.
2. Leer del output el codigo de un solo uso.
3. A Franco solo: "Abri github.com/login/device y escribi el codigo XXXX-XXXX."
4. Verificar con `gh auth status` (o equivalente) antes de seguir; si no quedo, repetir el paso 1.

## Linea de INDEX (reemplaza la de la linea 80, mismo lugar)
[Falta un login de Franco] web: Chrome VISIBLE en la URL; CLI: vos corres el login por codigo en 2do plano y le pasas link+codigo; nunca tipear comandos [[2026-11-14-login-de-franco-chrome-visible-y-abierto]]

## Linea de checklist (reglas-de-franco-para-agentes.md)
- 2026-12-03 | todo chat y agente | Login de Franco: arrancalo vos y pasale solo link + codigo; nunca tipear comandos; verifica. [[2026-11-14-login-de-franco-chrome-visible-y-abierto]]

## Moldes a cambiar
Busqueda: `propagar-regla.py buscar "auth login"`, `"login de Franco"`, `"inicie sesion"` = 0 moldes (ningun agente, skill ni prompt de tarea dice otra cosa). Moldes a tocar:
- `~\cerebro\04-lecciones\INDEX.md`, linea 80, segmento "[Falta un login de Franco] ...": reemplazar por la linea de INDEX de arriba.
- `~\cerebro\04-lecciones\2026-11-14-login-de-franco-chrome-visible-y-abierto.md`: Punto clave por el de arriba; agregar "Que paso (2026-12-03)" y "Como evitarlo (CLI)"; recurrencias: 2.
- `~\cerebro\02-notas\reglas-de-franco-para-agentes.md`, Checklist aprendido (al final, tras la linea 2026-11-28): agregar la linea de checklist.
- `~\cerebro\CLAUDE.md` regla 66 (linea 419), tras "Una pregunta a la vez, con las opciones numeradas.": agregar " Login: Claude lo arranca y le pasa solo link + codigo; nunca le pide tipear un comando (2026-12-03)."
Patron viejo para `propagar-regla.py viejo`: no hay (ningun molde dice "pedile a Franco que corra el comando").
