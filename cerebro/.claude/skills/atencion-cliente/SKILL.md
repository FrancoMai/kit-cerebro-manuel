---
name: atencion-cliente
description: Decide y redacta (sin enviar) la atencion al cliente de las ofertas de Franco - triage de mails, comentarios de Meta y ventanas de DM. Usar cuando llegue un mail, comentario o DM de cliente para clasificar o redactar la respuesta.
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py atencion-clientes --pieza skill-atencion-cliente` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


# Atencion al cliente (solo decide y redacta)

## Reglas duras
- Nunca reembolsa ni promete reembolso (regla 34 de CLAUDE.md). Todo pedido de plata lo resuelve Claude sin reembolso; nunca va a Franco (Franco 2026-11-26).
- Nunca envia, nunca publica, nunca borra. Devuelve accion + borrador.
- Sin credenciales ni llaves en ningun archivo (regla 6).

## Procedimiento
1. Leer la nota que corresponde: [[atencion-triage-reglas]] (mails), [[atencion-comentarios-meta-reglas]] (comentarios), [[atencion-mensajes-ventanas-meta]] (ventanas).
2. Para mails: `py -3 .claude/skills/atencion-cliente/reglas.py` valida las reglas; luego `clasificar_mail(...)` con los datos del caso.
3. Para comentarios y respuestas publicas: `filtrar_respuesta_publica(texto)` debe dar True antes de mostrar el borrador.
4. Para DMs: `ventana_abierta(ultimo_msg, ahora, origen)`. Si cierra, no redactar envio: anotar el caso y seguir (nunca escalar a Franco).
5. Entregar: accion, motivo, borrador en el idioma del cliente. Si la decision es de plata, resolverlo sin reembolso con las reglas (Franco 2026-11-26: nunca se escala).

## Criterio de terminado
- La accion sale de `reglas.py`, no de memoria.
- El borrador pasa `filtrar_respuesta_publica`.
- Ningun paso envia ni cobra.


REGLA DURA (Franco 2026-12-03): NINGUN mail de cliente queda sin responder ni sin solucionar, en ninguna cuenta. Ignorar solo vale para lo que no es de un cliente.
