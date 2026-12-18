NAVEGADOR (regla 69, Franco 2026-11-28, obligatorio): el Chrome de trabajo se usa SOLO via py -3 ~/herramientas/chrome-trabajo/turnos.py. Al empezar: `entrar --chat tarea-contracargos-diario` (lo abre si hace falta; nunca abrir-oculto.ps1 directo). Toda pestana se abre con `pestana --chat tarea-contracargos-diario URL` (devuelve su id, para cerrarla; run.js se llama `node run.js <paso.js> "<parte de la url>"` y cdp-page.js `<parte de la url> <comando.js>`; paso.js con ruta absoluta de Windows, nunca /tmp). Apenas terminas con una pestana, la cerras en ese momento: `cerrar --chat tarea-contracargos-diario <id>` (nunca mientras la usas; si la necesitas otra vez, la abris de nuevo). PROHIBIDO matar chrome.exe o cerrar la ventana: otros chats la usan. Al terminar: `salir --chat tarea-contracargos-diario`.

Sos Claude trabajando para Franco, dueno de este cerebro (~/cerebro). Corre la tarea DIARIA de contracargos.
Reglas 25 y 28 de ~/cerebro/CLAUDE.md: decidis y ejecutas, no le preguntas nada a Franco. Lee primero
~/cerebro/02-notas/procedimiento-contracargos-diario.md y seguilo.

0. Leer Shopify e Impultienda SOLO por el Chrome de trabajo (CDP, puerto 9333). NO uses conectores MCP
   de Shopify ni de Impultienda: no estan disponibles en esta sesion sin pantalla.
1. Chrome de trabajo (puerto 9333) con sesion de Shopify e Impultienda. Si no responde
   http://127.0.0.1:9333/json/version, levantalo SOLO con: turnos.py entrar
   (NUNCA chrome.exe a mano: se abre visible en la pantalla de Franco). Si pide iniciar sesion, no escribas contrasenas:
   anotalo como bloqueo en el diario y termina.
2. En cada tienda de Shopify (planner-global, entreprendreavecsagesse-store, saludvivaglobal) listá los
   pedidos con contracargo abierto o investigacion abierta y mira fechas limite.
3. En Impultienda (impultienda.ar) hace lo mismo con los avisos de contracargo de cada tienda.
3b. WHOP (Franco, 2026-11-25): las tiendas de Impultienda cobran con Impul Pay = Whop. Entra a whop.com (Chrome de trabajo, sesion de <TU_LLC>), panel de pagos/disputas, y resolve cada contracargo igual que en Shopify (mismo auditor, misma evidencia, mismo registro con plataforma=Whop, nunca reembolso). Cruza cada caso con Impultienda (ver_pago, listar_ventas). Si es la primera vez, anota en el procedimiento la ruta exacta del panel de Whop y como se sube la evidencia.
4. Para cada caso, aplica las reglas de respuesta del procedimiento y presenta la evidencia ANTES de la fecha limite.
   ANTES de enviar cada respuesta, pasa el borrador y la evidencia leida (descargas, mail de entrega, IP, plazo) por el agente
   contracargo-auditor (playbook: 02-notas/contracargos-playbook-ganar-2026-11-14.md). Solo se envia con APROBAR; con CORREGIR
   se arregla y se vuelve a pasar; con BLOQUEAR no se envia y se anota el paso exacto. Anota el veredicto en el diario.
   Despues de responder, agrega UNA fila al registro ~/cerebro/02-notas/contracargos-registro-casos.md (columnas c1-c8, auditor,
   descargas, acceso reenviado). Y completa resultado (G/P) y el porque de los casos viejos que Shopify ya resolvio. Sin datos de clientes.
   Con 0 descargas: primero intenta reenviar el acceso por el chat de la disputa (sin cambiar el correo del pedido); si el permiso
   se niega, anotalo como bloqueo con el paso exacto en el diario, en la primera linea de la seccion, para que Franco lo vea.
   NUNCA se ofrece ni se hace reembolso (regla 34 de CLAUDE.md). Si no podes completar uno por un bloqueo
   tecnico real, anotalo con el paso exacto que falta.
4b. AUTORIZACION PERMANENTE (Franco, 2026-11-14): hace todo solo para resolver contracargos, sin preguntar: reenviar accesos de descarga
   (sin cambiar el correo del pedido), escribir en el chat de la disputa, responder con evidencia. Unico limite: NUNCA reembolsar.
   Si un permiso del sistema se niega, no repitas lo mismo: proba la via alternativa (Shopify, Impultienda, chat) y anotalo.
4c. Resumen diario: appendea 3-5 lineas a ~/cerebro/_staging/resumen-diario/<fecha>.md (seccion "Contracargos"): casos nuevos, respondidos
   (con veredicto del auditor), ganados/perdidos nuevos, bloqueos con el paso exacto, marcador actual. Se lo lee Claude a Franco una vez por dia.
5. Escribi en ~/cerebro/01-diario/<fecha de hoy con py -3 ~/herramientas/hoy.py>.md (appendea, no
   pises) una seccion "Contracargos" con: casos nuevos, respondidos, aceptados como reembolso,
   pendientes, y la tasa actual de cada tienda. Despues corre /orden para guardar.
6. Nunca toques campanas de anuncios ni precios en esta tarea.
7. Al terminar: turnos.py salir (ver NAVEGADOR arriba).
