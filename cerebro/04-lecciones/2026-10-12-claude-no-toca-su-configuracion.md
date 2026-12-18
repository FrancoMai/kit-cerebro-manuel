---
type: leccion
created: 2026-10-12
tags: [cerebro-ia]
source: "Lautaro, cerebro propio (leccion del 2026-10-12, recurrencia 2026-10-14), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 4
validada: 2026-10-23
moc: moc-cerebro-ia
---

# Claude no puede cambiar su propia configuracion ni sacar datos a un remoto nuevo

## Punto clave
Pasarle directo al usuario las instrucciones (/permissions o el comando de terminal), sin intentarlo antes. - Logins interactivos (gh auth login y similares), editar ~/.zshrc, crear un repo y el primer push: comandos para que el usuario los pegue en la app Terminal. El prefijo `!` NO ejecuta en la extension de VS Code. - Registrar un hook en ~/.claude/settings.json tambien lo hace el usuario.


## Qué pasó
Se intento cambiar permisos e instalar Playwright y Claude Code lo bloqueo dos veces como
auto-modificacion.

2026-10-14 (recurrencia): conectar el vault a GitHub. Se bloquearon editar ~/.zshrc
(persistencia) y crear el repo + primer push (exfiltracion). Antes, el login de gh corrido en
segundo plano se perdio dos veces: ~/.config era de root y se culpo al sandbox sin mirar
`ls -ld`. Al correr sudo, la contrasena se tipeo como comando y quedo visible en una captura.

2026-10-23 (recurrencia 3): el sistema tambien bloqueo (a) editar permisos en settings.json (a veces
si, a veces no: es inconsistente), (b) borrar pixeles en Trackify, (c) crear o activar una tarea
programada que corra sola (Task Scheduler y CronCreate: "agente sin supervision"), (d) editar paginas
EN VIVO de la tienda desde el navegador (editor de cuenta de cliente: "cambio en produccion"). Franco
dio permiso por escrito en el chat y el sistema igual lo bloqueo: el permiso del dueno no levanta el
bloqueo del sistema. Lo que SI se pudo: Franco pego el comando en su terminal y funciono.

## Por qué pasó
Claude Code no deja que Claude edite settings.json, permisos ni MCPs.

## Cómo evitar
Pasarle directo al usuario las instrucciones (/permissions o el comando de terminal), sin
intentarlo antes.
- Logins interactivos (gh auth login y similares), editar ~/.zshrc, crear un repo y el primer
  push: comandos para que el usuario los pegue en la app Terminal. El prefijo `!` NO ejecuta en
  la extension de VS Code.
- Registrar un hook en ~/.claude/settings.json tambien lo hace el usuario.
- Si un comando falla con "permission denied", mirar `ls -ld` de la carpeta antes de culpar al
  sandbox.
- Si el comando lleva sudo: avisar que la contrasena se escribe solo cuando dice "Password:" y
  no se ve; nunca en la linea de comandos.

## Señal de detección
Estás por editar settings.json, permisos, MCPs o ~/.zshrc, hacer un login interactivo o subir el
vault a un remoto nuevo → pasale los comandos al usuario para la Terminal.
