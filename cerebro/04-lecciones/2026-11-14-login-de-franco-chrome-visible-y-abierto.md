---
type: leccion
created: 2026-11-14
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
recurrencias: 2
---
# Login de Franco: Chrome de trabajo visible, en la URL, abierto hasta terminar

## Punto clave
CLI (gh y similares, 2026-12-03): Claude corre el login por codigo de dispositivo en segundo plano, lee el codigo y le pasa a Franco solo link + codigo; nunca le pide tipear un comando; verifica con gh auth status antes de seguir.
Si la tarea necesita que Franco inicie sesion, Claude abre el Chrome de trabajo VISIBLE en la URL de login y lo deja abierto hasta que la tarea termine; recien ahi lo cierra (regla 43). Nunca "hace falta login" con el navegador cerrado.

## Que paso
Se cerro el Chrome (regla 43) y se le dijo a Franco que se loguee sin dejarselo abierto; ademas se le pregunto que tiendas prender cuando una regla ya lo decidia. Franco corrigio las dos.

## Como evitarlo
1. Windows (abrir.sh es de Mac): `& 'C:\Program Files\Google\Chrome\Application\chrome.exe' --user-data-dir="~\herramientas\chrome-trabajo\perfil" --remote-debugging-port=9333 --no-first-run <URL de login>`.
2. Avisar en una linea que paso le toca a Franco; verificar por artefacto que la sesion quedo.
3. Terminada la tarea: matar chrome.exe con `chrome-trabajo\perfil` y comprobar 9333 caido.
4. Si una regla ya decide, decidir y ejecutar; no preguntar.

## Senal
Estas por decir "hace falta que entres" o por cerrar el Chrome mientras Franco debe operar en el → abrilo visible y dejalo abierto.

## Que paso (2026-12-03)
Se le pidio a Franco escribir `! gh auth login --web`; lo pego en un mensaje normal, creyo estar conectado y no se ejecuto nada. Arreglo: Claude arranco el login en segundo plano y le paso link + codigo.
