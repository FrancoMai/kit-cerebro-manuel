---
type: leccion
created: 2026-10-13
tags: [cerebro-ia]
source: "Lautaro, cerebro propio (leccion del 2026-10-13, recurrencias hasta 2026-10-18), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 7
validada: 2026-10-18
moc: moc-cerebro-ia
---

# Navegador compartido y admin de Shopify desde Chrome: perfil propio, pestana nueva, leer con JS

## Punto clave
- Dos chats en tiendas o cuentas distintas = dos PERFILES de Chrome, cada uno con la extension. - Varios Chrome conectados: list_connected_browsers (el recien abierto es el de connectedAt mas reciente) y verificar la cuenta de cada uno con una URL que la nombre (facebook.com/me, la URL de la tienda) antes de actuar. Lo que es a nombre de Lautaro, nunca desde el perfil de Nahue, y al reves.


## Qué pasó
- 2026-10-12: los desplegables de Configuracion de Shopify no respondian a clic ni a flechas; un
  clic por coordenadas abrio otro desplegable. Quedaron ~8 pestanas abiertas en la ventana del
  usuario (ojos.py sin --cerrar).
- 2026-10-13: habia 4-5 Chrome conectados y se trabajo en el que estaba "en uso", que tenia otra
  cuenta de Shopify. Iniciar sesion ahi con otra cuenta le cerraba la sesion al otro chat.
  get_page_text fallaba seguido en el admin. Una app embebida (LDT, iframe de otro dominio) no
  recibio clics ni teclado. Playwright navego la pestana activa del usuario.
- 2026-10-16: 3 Chrome conectados, dos con la cuenta de Facebook de Nahue. Se eligio el correcto
  verificando facebook.com/me en cada uno. Despues el usuario saco pestanas del grupo para tildar
  captchas y el grupo de Claude se borro entero, incluida la pestana que se estaba cargando.
- 2026-10-18 (Chrome por CDP): la pestana del Administrador de anuncios cambio sola de cuenta y
  de pantalla entre dos lecturas seguidas: era el usuario trabajando en esa ventana. El script la
  navego 8 segundos despues.

## Por qué pasó
Las pestanas de un mismo perfil de Chrome comparten cookies: una sola cuenta por perfil. Los
nombres "Browser 1..5" no dicen cual es cual. El navegador es compartido con el usuario y con
otros chats. El admin carga lento y por partes, y los selects de Configuracion viven en un iframe
de otro origen.

## Cómo evitar
- Dos chats en tiendas o cuentas distintas = dos PERFILES de Chrome, cada uno con la extension.
- Varios Chrome conectados: list_connected_browsers (el recien abierto es el de connectedAt mas
  reciente) y verificar la cuenta de cada uno con una URL que la nombre (facebook.com/me, la URL
  de la tienda) antes de actuar. Lo que es a nombre de Lautaro, nunca desde el perfil de Nahue, y
  al reves.
- Siempre pestana nueva (browser_tabs new / tabs_create), nunca la activa; cerrarla al final.
  Leer la URL de la pestana dos veces antes de usarla: si cambio sin que la tocaras, hay alguien:
  no la navegues.
- Si el usuario va a tocar pestanas (captcha, Enviar), que espere al final: sacar una pestana del
  grupo borra el grupo de Claude.
- Leer el admin: esperar 8-10 s y usar javascript_tool con document.querySelector('main').innerText
  (por tramos) cuando get_page_text falle. Desplegables: enfocar, escribir la opcion, guardar y
  recargar para verificar.
- Apps embebidas de Shopify (LDT, Digital Products): la extension NO las opera. No insistir mas
  de una vez: pasar los pasos exactos al usuario, o resolver por pantallas nativas del admin.
  Playwright por CDP si entra a iframes de otro dominio (frameLocator).
- La pantalla de login la maneja solo el usuario; Claude no escribe contrasenas.

## Señal de detección
Estás por navegar con ojos.py, Playwright, Chrome o CDP, o por operar el admin de Shopify →
pestaña nueva y cerrala al final; confirmá la cuenta del perfil y que no la usa otro chat ni el
usuario (si la URL cambia sola, es él); apps embebidas no se operan con la extensión.


## Recurrencia 2026-10-23 (Franco)
Dejé ~21 pestañas abiertas en el Chrome de trabajo, 15 de ellas la misma carpeta de Drive: cada script que falló no cerró la suya. Franco: no dejar duplicadas ni sin uso; ir cerrándolas para cuidar la RAM de la PC. El cierre de CDP es lento si Chrome está cargado: cerrar de a pocas con `PUT /json/close/<id>`.
Compuerta: todo script de navegador abre la pestaña dentro de `try/finally` y la cierra; al terminar la tarea corré `~/herramientas/chrome-trabajo/limpiar.sh <urls a conservar>`. Máximo 5 pestañas abiertas; una pestaña sin uso se cierra en el momento.

## Actualizacion 2026-10-26 (Franco): el navegador de trabajo tambien se cierra
Lance el Chrome de trabajo (puerto 9333, 28 procesos) para analizar Shopify con ShopifyQL por URL y lo deje abierto cuando termine. Franco: "si no lo usas lo cerras, asi como haces con las pestanas". Al terminar de usarlo: matar todos los chrome.exe cuya linea de comando contenga `chrome-trabajo\perfil` y comprobar que http://127.0.0.1:9333 ya no responde. Es la regla 43 de CLAUDE.md. Playwright connectOverCDP puede colgarse con muchas pestañas: hablar CDP crudo (WebSocket a /json/list) sirve igual.
