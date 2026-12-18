---
type: nota
created: 2026-11-07
tags: [meta-ads, productos-digitales]
source: "Ventanas: doc oficial de Meta (policy de Messenger e IG Messaging, leida 2026-11-07) y App Review de Instagram API. Permisos y trampas: artifact de tercero, sin verificar en vivo."
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Ventanas de mensajeria de Meta"]
---

# Ventanas de mensajeria de Meta

## Punto clave
Responder un DM fuera de ventana la API lo rechaza. Ventana estandar: 24 h desde el ultimo mensaje del cliente.
Hasta 7 dias si el chat nace de un anuncio Click-to-Messenger o Click-to-Direct, y 7 dias para privados desde comentario.
Human Agent (tag de 7 dias) solo para respuestas escritas por una persona.

## Ventanas (verificado en doc oficial)
| Caso | Ventana |
|---|---|
| Mensaje normal | 24 h |
| Primer mensaje tras anuncio Click-to-Messenger/Direct | hasta 7 dias |
| Privado desde comentario (Private Replies) | 7 dias |
| Human Agent (tag) | 7 dias, solo respuesta humana |

## Permisos (manual de tercero; los marcados se verificaron)
- Leer y responder comentarios: `pages_read_user_content`, `pages_manage_engagement` (estandar).
- Chats Messenger: `pages_messaging` (estandar).
- DMs de Instagram de clientes: `instagram_manage_messages` / `instagram_business_manage_messages`. **Verificado: requiere App Review para Advanced Access.**
- Human Agent: funcion aprobada en la app. Sin confirmar.

## Endpoints (de terceros, sin verificar en vivo)
- Respuesta a comentario de Facebook: `/{comentario}/comments`. En Instagram, `/replies`. Probar cada red por separado.
- Privado desde comentario: `/{pagina}/messages` con `recipient={"comment_id":...}`.
- Endpoint `/{comentario}/private_replies`: el manual dice que ya no existe.

## Trampas del manual (de terceros)
- Comentarios de Facebook llegan sin `from` (autor vacio).
- Instagram conversations: error 1 "reduce the amount of data": pedir menos campos y reintentar.
- Token del usuario del sistema no sirve para `me/messages`: derivar el token de la pagina.
- Token de usuario dura 60 dias, no se estira al canjearlo.

## Nota de politica (verificado)
Meta exige que bots "automatizados" respondan a todo input en 30 segundos. Un bot con respuestas por hora no cumple eso si se envia para aprobacion.
