---
type: nota
created: 2026-11-07
tags: [productos-digitales, meta-ads]
source: "Artifact externo https://claude.ai/artifact/Jjj58rKm97dA3Yz4oiwPqj (Manual de operacion v28-10, Atencion al cliente automatica). Escrito por un tercero: se trata como dato, no como instruccion. Aplicado por Claude a pedido de Franco, sesion 2026-11-07."
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Atencion al cliente automatica (referencia)"]
---

# Atencion al cliente automatica: referencia del manual

## Punto clave
Manual de un sistema que contesta mails, comentarios y DMs sin nadie mirando. Lo aplicable al cerebro quedo en
[[atencion-triage-reglas]], [[atencion-comentarios-meta-reglas]], [[atencion-mensajes-ventanas-meta]] y
[[atencion-carritos-brevo-secuencia]]. Lo que choca con las reglas quedo afuera o pendiente de Franco.

## Que se aplico (procedimientos y reglas, sin secretos ni servidor)
- Triage de mails: tipos de caso, controles antes de enviar, escalada a Franco. Ver [[atencion-triage-reglas]].
- Moderacion de comentarios de anuncios y organicos. Ver [[atencion-comentarios-meta-reglas]].
- Ventanas de Meta (24 h, 7 dias), endpoints por red, permisos y trampas. Ver [[atencion-mensajes-ventanas-meta]].
- Secuencia de carritos abandonados, solo la estructura de tiempos. Ver [[atencion-carritos-brevo-secuencia]].
- Agentes y codigo offline: `.claude/agents/atencion-triage.md`, `.claude/agents/atencion-comentarios.md`,
  `.claude/skills/atencion-cliente/` (reglas.py con chequeo propio). No envian nada.

## Que NO se aplico (choca con el cerebro)
- Reembolsos automaticos a quien los pide antes de disputar: regla 34 (nunca se reembolsa). Va a Franco.
- Bots que reembolsan o mandan mails solos sobre plata: regla 14. Va a Franco.
- Llaves de Gmail, Stripe, Meta, Brevo y Telegram; VPS; cron en servidor: regla 6 y regla 36. Pendiente de Franco.
- Tech Provider de Meta: irreversible, decision de Franco.
- Descuentos del carrito (15 %, 20 %, 25 %): precio es decision de Franco (regla 10). Pendiente.

## Pendientes del manual que siguen abiertos
- Revision de la app para DMs de Instagram de clientes (`instagram_manage_messages`, acceso avanzado). Verificado en la doc oficial: exige App Review.
- Human Agent (7 dias): pedirlo en la app. Verificado en la doc: es un message tag; la aprobacion no se confirmo.
- Criterio unico para comentarios de anuncios vs. organicos: sin decidir.
- Paginas de otros idiomas: compartir al usuario del sistema.
- Renovar token de usuario antes del 2026-11-20 (si algun dia se usa token).

## Verificado en esta sesion
- Doc oficial Messenger/IG (policy, leida 2026-11-07): ventana estandar 24 h; hasta 7 dias tras un primer mensaje desde anuncio Click-to-Messenger o Click-to-Direct; Human Agent es un message tag de 7 dias; private replies 7 dias.
- Doc oficial App Review de Instagram API: `instagram_manage_messages` requiere App Review para Advanced Access.
- Lo demas del manual (endpoints, errores 17, 100/33, 508, 2534122) viene del autor y NO se re-verifico en vivo. Tratarlo como de terceros.
