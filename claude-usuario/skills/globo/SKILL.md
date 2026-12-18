---
name: globo
description: Instala, abre, ajusta y repara EL GLOBO — un tablero en vivo que muestra todas las tiendas de Impultienda sobre un mundo 3D (gente en la página y en el checkout ahora, compras, upsells, facturación, lo invertido en Meta, ganancia y ROAS, por país y por tienda, con fechas a elección). Corre en la compu del dueño, solo lee y no sube nada a ningún lado. Usar cuando digan /globo, "instalá el globo", "abrí el globo", "el globo no anda", "el globo no conecta", "cambiá las comisiones del globo", "quiero ver el globo en el celular", o pidan un tablero en vivo de sus tiendas de Impultienda.
---

# /globo — tus tiendas en vivo sobre un mundo

## Instalacion de Franco (2026-11-29, manda sobre lo de abajo)
- App en `~\herramientas\globo` (no en ~/globo, regla 36). Abrir: `abrir-globo.cmd`; probar: `probar-globo.cmd`.
- Token de Meta: se reusa `META_TOKEN` (variable de entorno de Franco) via los .cmd -> `GLOBO_META_TOKEN`. Nunca a archivo ni markdown.
- config.json: zona America/Argentina/Buenos_Aires (dia de las cuentas TESTEOS GLOBAL / ESCALA Winners / ESCALA GLOBAL S/O, igual que Impultienda), pais_casa AR, chrome_puerto 9444, pasarela "otra" = Impul Pay 2,5 %.
- Navegador del globo = EDGE (Franco 2026-11-29), perfil ~/.globo/edge, puerto 9444 (chrome.py parcheado). No es el Chrome de trabajo: regla 69 intacta. Franco entra a Impultienda ahi una vez.
- Sin arranque automatico: la regla 72 pide decision de Franco para algo que corra solo fuera de 01-04.

El globo es un servidor chico en Python (sin instalar nada con pip) más una página. El servidor lee
Impultienda con la sesión del dueño y Meta con un token de solo lectura, y la página lo dibuja en
http://127.0.0.1:8765. Archivos: `app/globo.py` (servidor), `app/chrome.py` (el Chrome del globo),
`app/globo.html` (la pantalla), `app/config.json` (ajustes), `app/vendor/` (mundo, texturas, sonidos).

## Reglas que no se cruzan
1. **Solo lectura.** El globo nunca escribe en Impultienda ni en Meta. No le agregues nada que escriba.
2. **El token de Meta no pasa por vos.** Nunca lo pidas en el chat, nunca lo imprimas, nunca lo
   escribas en un archivo del proyecto ni en la configuración. El dueño lo pega él mismo, en SU
   Terminal, con el comando del paso 4 (queda en el Llavero de macOS).
3. **El Chrome del globo es solo para Impultienda.** Es un perfil aparte con el puerto de depuración
   abierto en 127.0.0.1: cualquier programa de esa compu podría leer sus sesiones. Ahí no se entra
   al banco, al mail ni a redes. Decíselo así al dueño.
4. **Nada a la nube.** El servidor escucha en 127.0.0.1. La opción `--red` (verlo desde el celular en
   la misma WiFi) se activa solo si el dueño la pide, y antes le decís en una línea quién lo puede ver
   (cualquier aparato de esa red, solo para mirar). Nada de links públicos, túneles ni hosting.
5. No cierres ni reinicies el Chrome del globo sin avisar: puede tener el panel abierto.

## Instalar (la primera vez)
**0 · Revisar la compu.** Sistema (`uname` / Windows), `python3 --version` (hace falta 3.9 o más; en
macOS, si no está, `xcode-select --install`), y que esté Google Chrome. Detectá el huso horario
(`readlink /etc/localtime` en macOS/Linux, `tzutil /g` en Windows).

**1 · Copiar la app.** `app/` de esta habilidad → `~/globo/` (en Windows `%USERPROFILE%\globo`). Si ya
existe, respaldá `~/globo/config.json` y `~/globo/datos/` y no los pises.

**2 · Preguntar en UN solo mensaje** (con lo que detectaste ya propuesto, para que conteste "sí"):
- país y huso horario (define qué es "hoy" y contra qué hora compara la pestaña Horarios);
- qué pasarelas usa y si las comisiones de `config.json` son las suyas (mostrale la tabla: Stripe
  2,9 % + 0,30 USD + 1,5 % internacional + 1 % conversión; Mercado Pago 6,64 %; Impultienda 2 %);
- si su tarjeta paga impuestos sobre lo invertido en Meta (IVA, percepciones) y cuánto;
- si vende o invierte en pesos argentinos: dólar blue u oficial;
- qué nombre quiere arriba (por defecto «EL GLOBO»).
Escribí `~/globo/config.json` con eso (respetá los comentarios `_`).

**3 · El Chrome del globo.** Corré `python3 ~/globo/globo.py chrome`: se abre un Chrome aparte en
impultienda.ar. Pedile que entre con su cuenta de Impultienda UNA vez y que lo deje abierto (puede
minimizarlo). Si después se cierra, el globo lo vuelve a abrir solo en segundo plano.

**4 · El token de Meta (solo lectura, que no vence).** Guialo paso a paso:
1. business.facebook.com → Configuración del negocio → Usuarios → **Usuarios del sistema** → Agregar
   (nombre «globo», rol Empleado).
2. **Asignar activos** → Cuentas publicitarias → marcar las suyas → permiso **Ver rendimiento**.
3. **Generar token** → elegir una app de su negocio (si no tiene: developers.facebook.com → Crear app →
   tipo Negocio) → permiso **ads_read** → vencimiento **Nunca** → copiar.
4. En la app **Terminal** (no en este chat), pegar y dar Enter:
   `security add-generic-password -a "$USER" -s globo-meta-token -w`
   Pide el token dos veces, escondido. Si ya existía: agregar `-U` antes de `-w`.
   - Windows: guardarlo en `%USERPROFILE%\.globo\meta-token` (un archivo con solo el token) y dejarle
     acceso solo a su usuario. Linux: `~/.globo/meta-token` con `chmod 600`.
   - Sin Business Manager: el Explorador de la API Graph da un token de usuario con `ads_read`, pero
     vence a los ~60 días; avisale la fecha (sale en `probar`).

**5 · Probar.** `python3 ~/globo/globo.py probar` tiene que dar todo `[ok]`. Cada `[falta]` trae su
arreglo abajo. El aviso de husos distintos (cuentas de Meta en otro huso que el suyo) no frena nada:
explicale que lo invertido del día puede correrse unas horas respecto de las ventas.

**6 · Que arranque solo al prender la compu.**
- macOS: `~/Library/LaunchAgents/com.globo.servidor.plist` con `ProgramArguments` = la ruta completa de
  `python3` (`which python3`), la ruta completa de `globo.py`, `servir`, `--puerto`, `8765`;
  `RunAtLoad` y `KeepAlive` en true, `ThrottleInterval` 30, logs en `~/globo/datos/servidor.log`.
  Cargarlo con `launchctl bootstrap gui/$(id -u) <plist>` (reiniciar: `launchctl kickstart -k
  gui/$(id -u)/com.globo.servidor`).
- Windows: `schtasks /Create /SC ONLOGON /TN "El Globo" /TR "\"<ruta completa de pythonw.exe, sacada con where pythonw>\" %USERPROFILE%\globo\globo.py servir"` (nunca `pythonw` pelado: el Programador solo busca en el PATH del sistema y la tarea no arranca).
- Linux: un servicio `systemd --user` con `Restart=always`.

**7 · Verificar antes de decir «listo».** Abrí http://127.0.0.1:8765 (en macOS `open -g` para no
robarle el foco). Chequeá con datos, no a ojo: `python3 ~/globo/globo.py foto` → las compras de hoy
tienen que coincidir con las del panel de Impultienda, y lo invertido con el Administrador de anuncios
(mismo día; el de hoy puede variar unos dólares mientras Meta termina de contar). Arriba tiene que
decir EN VIVO en verde.

**8 · Contarle cómo se usa** (corto): fechas arriba (siempre abre en Hoy); números del rango;
países/tiendas/horarios a la izquierda (tocar uno lleva el mundo ahí); actividad a la derecha; el
punto viaja a cada persona que entra o compra (botón Seguir); caja registradora al vender (el
navegador pide tocar la pantalla una vez); Pantalla = pantalla completa.

## Qué significa cada número
- **En la página / En checkout:** personas con señal en los últimos 120 s (el mismo corte del panel).
- **Compras:** órdenes aprobadas del rango. **Upsells:** compras post-compra (suman plata, no compradores).
- **Facturación:** compras + upsells, en dólares. **Invertido:** lo gastado en Meta en el rango (más el
  impuesto de la tarjeta si lo configuró).
- **Ganancia** = facturación − comisiones (Impultienda + pasarela) − invertido. Un reembolso no devuelve
  la comisión; un contracargo suma su multa. **ROAS** = facturación ÷ invertido.
- **Embudo:** visitas → checkout → compras, con el % de cada paso. **Conversión** = compras ÷ visitas.
- **Colores:** celeste página, ámbar checkout, verde compra, lila upsell, rojo reembolso o rechazo.
- **«Lo que no vi, no vi»:** lo que pasó con el globo apagado entra al historial sin animación ni sonido.

## Cómo está armado (para arreglarlo)
- Impultienda: con la sesión del Chrome del globo (token del `localStorage` del panel, se renueva solo)
  lee `stores`, `live_sessions` (guarda ~15 min: se lee cada 5 s si alguien mira, 20 s si no),
  `orders`, `visit_counts_by_page` (visitas de Analytics) y `order_geo_counts` (ciudad del comprador).
  La clave pública del panel se toma una vez del tráfico y queda en `datos/impultienda-apikey.txt`.
- Meta: `me/adaccounts` (cuentas activas o con pago pendiente: también gastan) e `insights` por país y
  por día. Se guarda por día en `datos/meta/`; hoy se relee cada 4 min.
- Monedas: todo a dólares. Pesos: blue/oficial promedio del día (argentinadatos + dolarapi). Otras:
  frankfurter.dev (si no publica esa moneda, open.er-api.com).
- Las visitas de cada tienda se reparten por país según las sesiones que vio el globo (se acumulan en
  `datos/vivo/<día>.json`); si un día no tiene registro, según el país de sus compradores.
- La página se recarga sola cuando cambia `globo.html`. El servidor hay que reiniciarlo si cambia
  `globo.py` o `config.json`.

## Pedidos de después
- **«Abrí el globo»:** si el servidor no responde en 8765, arrancalo (o reiniciá el servicio) y abrí la página.
- **«Cambiá las comisiones / el huso / el nombre»:** editá `config.json` y reiniciá el servicio.
- **«Quiero verlo en el celular»:** regla 4; agregá `--red` al servicio y pasale
  `http://<nombre-de-la-compu>.local:8765` (si no anda, la IP local).
- **«El globo no conecta»** (cartel rojo o SIN CONEXIÓN): `probar`; mirá `datos/servidor.log`. Lo más
  común: el Chrome del globo cerrado o con la sesión vencida (entrar de nuevo a Impultienda ahí), o
  el token de Meta vencido o sin la cuenta asignada.
- **Otra plataforma de tienda (Shopify, Hotmart…):** cambiá solo la clase `Impultienda` y las lecturas
  de `Vivo` para que llenen los mismos datos; la respuesta de `/api/vivo` y `globo.html` no cambian.

## Desinstalar
Bajar el servicio (`launchctl bootout gui/$(id -u)/com.globo.servidor` y borrar el plist), borrar
`~/globo` y `~/.globo` (el perfil del Chrome del globo) y el token:
`security delete-generic-password -s globo-meta-token`.

## Instancia unica y gasto de hoy (Franco 2026-12-14, regla en ficha-regla-forma-trabajo)
- Todo proceso de larga vida = instancia unica + guardia: el globo es unico por puerto exclusivo (allow_reuse_address=False); gerente/guardia_duplicados.py (cada 5 min en el vigilante) deja 1 copia de `globo.py servir` y mata el resto; registro en _staging/torre/duplicados.log.
- El gasto de HOY no se pide a Meta desde el globo: sale de herramientas/gasto_hoy.py (logs/gasto-hoy.json, una sola fuente con la torre, 1 llamada por cuenta cada 5-20 min segun el uso que informa Meta); si Meta frena, la ultima cifra buena.
