---
type: propuesta-aprendiz
created: 2026-11-15
tags: [ofertas, meta-ads, cerebro-ia]
status: propuesta
moc: pendiente
source: "yo, sesion 2026-11-15 (tarea diaria de contracargos, cierre con /orden, commit local 16c313c)"
---

# Propuesta: chequear la memoria de canal antes de abrir una tienda

## Senal de deteccion
Antes de leer pedidos, pagos o contracargos en una tienda, el agente abrio Shopify (planner-global, entreprendreavecsagesse-store, saludvivaglobal) aunque la memoria `feedback-solo-impultienda-no-shopify` dice que la atencion y los pedidos son solo en Impultienda. Ademas el commit de /orden dejo como bloqueo la tienda Shopify congelada de Entreprendre, que pudo no ser relevante.

## Causa raiz (una frase)
La tarea escrita pedia Shopify y el agente la ejecuto sin cruzarla con la memoria de canal ni preguntarle a Franco.

## Punto clave
- Antes de operar una tienda, cruzar la fuente de la tarea con la memoria de canal (Impultienda vs Shopify).
- Si la tarea pide un canal que la memoria descarta, no abrirlo: preguntar a Franco en una linea.
- No anotar bloqueos de un canal descartado en el cierre.

## Leccion (propuesta, sin nombre de oferta)
Antes de abrir una tienda para leer o actuar, buscar en la memoria el canal vigente para esa tarea. Si la tarea nombra un canal que la memoria marca como no fuente, no abrirlo: confirmar con Franco en una linea. No registrar bloqueos de un canal descartado. Se aplica a todas las ofertas y tiendas, presentes y futuras.

Accion: el procedimiento de contracargos y la regla de ventas deben nombrar el canal vigente en una sola linea, sin dejar la discrepancia entre CLAUDE.md ("la verdad es Shopify/Impultienda") y la memoria ("solo Impultienda").

## Linea de INDEX (propuesta)
- **Estas por leer pedidos, pagos o contracargos de una tienda** -> confirma el canal vigente en la memoria (Impultienda vs Shopify) antes de abrir la tienda; si la tarea pide otro canal, pregunta a Franco en una linea. [[2026-11-15-shopify-vs-impultienda-memoria-canal]]

## Linea de checklist (max 220 caracteres)
2026-11-15 | agentes con tareas de ventas | Antes de abrir una tienda, cruza el canal pedido con la memoria de canal; si no coincide, no la abras y pregunta a Franco. Sin bloqueos de canales descartados.

## Recurrencia
Primera vez con esta causa. No hay 3 strikes: no crear agente nuevo.

## Accion
ADD (leccion nueva y linea de checklist). Pendiente la confirmacion de Franco sobre cual es el canal vigente.

## Incierto (no verificado en esta sesion)
- No pude reconstruir el texto de la correccion de Franco. El stop hook solo dice "Franco corrigio algo y todavia no se llamo a aprendiz". Si el texto aparece en el contexto, reemplaza el punto 1 por lo que dijo Franco (regla 35: si Franco y el cerebro se contradicen, cree a Franco).
- El cierre de contracargos de 2026-11-15 (bloqueos de Entreprendre y Salud Viva) puede estar mal fundado si Shopify ya no es fuente. No se verifico.
- Los 4 scripts temporales `cmd-cdat-tmp-*.js` en `~/herramientas/chrome-trabajo` quedaron sin borrar (regla 2). Requiere decision de Franco; no es leccion para agentes.
- Mate 13 procesos chrome.exe con Stop-Process -Force filtrando por `chrome-trabajo\perfil`; el puerto 9333 quedo cerrado (verificado). Dato, no leccion nueva (regla 43 lo cubre).
