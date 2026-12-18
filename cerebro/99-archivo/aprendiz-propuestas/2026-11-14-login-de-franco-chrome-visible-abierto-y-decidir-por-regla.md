# Propuesta aprendiz 2026-11-14: login de Franco = Chrome visible y abierto; decidir por la regla

Accion: UPDATE (lecciones INDEX linea 49 "Estás por navegar o abrir el Chrome de trabajo" + regla 43 matiz) + ADD leccion nueva. Recurrencia: 1ra vez la causa (no 3 strikes); el matiz de pregunta-en-vez-de-decidir ya esta en 2026-11-09-resolver-solo-sin-preguntar (2da vez, vigilar).

## Senal
Falta un login de Franco (Whop, Impultienda, Meta, etc.) o decir "hace falta que entres"; o por preguntarle a Franco una decision que una regla ya resuelve.

## Causa raiz
Se aplico la regla 43 (cerrar) sin distinguir "termine de usarlo" de "Franco debe operar en el"; y se pregunto una decision cubierta por una regla.

## Leccion (archivo: 04-lecciones/2026-11-14-login-de-franco-chrome-visible-y-abierto.md)
---
type: leccion
created: 2026-11-14
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
# Login de Franco: Chrome de trabajo visible, en la URL, abierto hasta terminar
## Punto clave
Si la tarea necesita que Franco inicie sesion, Claude abre el Chrome de trabajo VISIBLE en la URL de login, lo deja abierto hasta que la tarea termine y recien ahi lo cierra (regla 43). Nunca "no pude, hace falta login" con el navegador cerrado.
## Accion
1. Abrir (Windows; abrir.sh es de Mac y no anda): `Start-Process chrome.exe -ArgumentList '--user-data-dir=~\herramientas\chrome-trabajo\perfil','--remote-debugging-port=9333','<URL de login>'`
2. Avisar en una linea que paso le toca a Franco; esperar; verificar por artefacto que la sesion quedo.
3. Terminada la tarea: cerrar y comprobar 9333 caido.
4. Si una regla ya decide (ej: Impul Pay solo en paises donde Whop trae medio local sin activar nada extra; esperar en los demas), decidir y ejecutar, no preguntar.
Whop: soporte = whop.com/support (avatar > Ayuda y soporte); el icono sparkle es IA, no soporte; "Hablar con una persona" escala al equipo (<20 min).

## Linea de INDEX (agregar a la linea 49)
‖ [Falta un login de Franco o estas por pedirle que abra el navegador] abrilo vos VISIBLE en la URL de login con Start-Process (puerto 9333), dejalo abierto hasta terminar la tarea y despues cerralo. [[2026-11-14-login-de-franco-chrome-visible-y-abierto]]

## Checklist (<=220 car.)
2026-11-14 | todos los agentes | Si falta un login del dueno, abri el Chrome de trabajo visible en la URL de login y dejalo abierto hasta terminar; cerralo recien despues. Decidi por regla, no preguntes. [[2026-11-14-login-de-franco-chrome-visible-y-abierto]]

## Parche
- CLAUDE.md regla 43: agregar al final "Excepcion: si Franco debe iniciar sesion, abrirlo visible en la URL de login (Start-Process, no abrir.sh) y dejarlo abierto hasta cumplir la tarea; despues cerrar." (el orquestador/Franco decide edicion de CLAUDE.md).
- Documentar el comando Windows en la nota/herramienta chrome-trabajo (abrir.sh solo Mac): hacer abrir-visible.ps1 con ese comando.
