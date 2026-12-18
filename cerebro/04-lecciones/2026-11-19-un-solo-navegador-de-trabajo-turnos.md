---
type: leccion
created: 2026-11-19
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-19
source: "yo, sesion 2026-11-19 (Franco pidio regla dura de un solo navegador y chats que no se pisen)"
moc: moc-cerebro-ia
---

# Un solo navegador de trabajo: entrar, pestanas a mi nombre, candados y salir

## Punto clave
Con varios chats a la vez, "cerrar mis pestanas" por antes/despues borra las de otros, y dos chats que abren a la vez crean dos ventanas. Se resuelve con `turnos.py` (regla 69): un registro de quien usa el Chrome 9333, pestanas con dueno, candados por recurso y salida que solo avisa de cerrar la ventana si nadie mas la usa.

## Que se encontro
- `ojos.py` apuntaba al puerto 9222 y perfil chrome-ojos (otro Chrome); la regla decia 9333. Un `ojos.py abrir` levantaba un segundo navegador.
- `abrir-oculto.ps1` chequea el puerto y despues lanza: si dos chats corren a la vez, los dos lanzan y Chrome abre una ventana extra.
- `limpiar.sh` cerraba TODAS las pestanas no listadas, incluidas las de otros chats y de Franco.

## Como evitar
- Antes de tocar el navegador: `turnos.py entrar`; guardar el CHAT=<id>.
- Abrir con `pestana`, cerrar con `cerrar-mias`; nunca tocar una pestana sin dueno propio.
- Login, cuenta, teclado o escritura en un recurso compartido: `candado` / `liberar`.
- Cerrar con `salir`; la ventana se cierra solo si dice "NADIE MAS lo usa".

## Senal de deteccion
Estas por usar el Chrome de trabajo, Playwright, claude-in-chrome o `ojos.py abrir` → corre `turnos.py entrar` primero y trabaja solo con tus pestanas.

## Recaida 2026-12-12 (Franco: "abrias muchos Chrome distintos en varios chats y me pedian login")
- Causa: /actualizar piso `~/herramientas/ojos.py` con el del kit (puerto 9222, perfil vacio `chrome-ojos`, abre claude.ai). Todo chat que usaba ojos.py/manos.py abria un Chrome NUEVO sin sesion: login de Impultienda, Google y Claude en pantalla.
- Arreglo: ojos.py repuesto a 9333 (perfil chrome-trabajo, abre via turnos.py); copia `ojos.py.blindado`; `reponer-blindaje.py` (corre en /actualizar) la repone si vuelve `PUERTO = 9222` (probado con caso real).
- Regla: un solo Chrome = 9333. Si ves un chrome.exe con `chrome-ojos` o puerto 9222, es la recaida: correr `py -3 ~/herramientas/reponer-blindaje.py` y cerrar ese Chrome suelto (solo si tiene puras pantallas de login). Nunca pedirle login a Franco por un navegador nuevo. Playwright MCP y el Edge del globo (9444) tienen perfil propio: nunca para Impultienda.
- Segunda causa: la skill del kit `montar-impultienda` mandaba abrir Chrome nuevo y pedirle login a Franco. Corregida; copia `~/herramientas/montar-impultienda-SKILL.blindado.md`, repuesta por `reponer-blindaje.py`.
- Varios chats en Impultienda a la vez = cada uno con sus pestanas en el MISMO Chrome 9333 (turnos.py), nunca otro navegador (Franco 2026-12-12). Si vuelve una 3ra vez: chequeo en el cierre de /actualizar.
