---
type: leccion
created: 2026-10-16
tags: [cerebro-ia]
source: "Lautaro, cerebro propio (leccion del 2026-10-16), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 3
validada: 2026-10-23
moc: moc-cerebro-ia
---

# Lo hecho en otros chats se busca antes de decir que no esta

## Punto clave
Cuando el usuario dice "esto ya lo hice / ya lo hable en otro chat" y el vault no lo tiene: 1. grep en los transcripts de ~/.claude/projects/<carpeta del cerebro>/*.jsonl. 2. Gmail: enviados (in:sent) y acuses de la plataforma (Meta "Reporte de propiedad intelectual", "Verifica", mails de Shopify, abuse), que suelen traer el formulario entero. 3. Recien despues decir que no esta.


## Qué pasó
Lautaro pregunto si estaba la informacion de unas denuncias que habia hecho "en otros chats de
Claude". El vault no la tenia. Estaba en Gmail: decenas de acuses de Meta (con el formulario
completo adentro), mails enviados y las respuestas. Los transcripts de Claude Code no tenian
nada: esos chats habian sido en claude.ai o sin /orden.

2026-10-23 (recurrencia, Franco): el mismo hueco al reves. Le pregunte a Franco "que es Impultienda" y dije
que no habia libros en polaco, cuando el cerebro ya lo tenia (05-proyectos/lanzamiento-sabiduria-oculta-polonia.md,
guardado por otro chat). Este chat no releyo el cerebro. Regla: antes de preguntar o de decir "no existe/no hay"
sobre algo del negocio, buscar en 05-proyectos/, 02-notas/, HOT.md y los transcripts. Si Franco y el cerebro
se contradicen, creerle a Franco y corregir el cerebro.

## Por qué pasó
Lo que se hace en un chat sin /orden no entra al cerebro, y los chats de claude.ai no dejan
transcript en la Mac. Pero casi todo lo que sale hacia afuera deja rastro en el mail.

## Cómo evitar
Cuando el usuario dice "esto ya lo hice / ya lo hable en otro chat" y el vault no lo tiene:
1. grep en los transcripts de ~/.claude/projects/<carpeta del cerebro>/*.jsonl.
2. Gmail: enviados (in:sent) y acuses de la plataforma (Meta "Reporte de propiedad
   intelectual", "Verifica", mails de Shopify, abuse), que suelen traer el formulario entero.
3. Recien despues decir que no esta. Lo encontrado se resume y se destila con /orden.

## Señal de detección
El usuario dice "en otro chat ya hice/vimos X" y el vault no lo tiene → buscá en los transcripts
de ~/.claude/projects y en Gmail (enviados y acuses) antes de decir que no está.

Recurrencia 2026-11-10: diseñe un indice de enrutado sin buscar antes. consultar-cerebro.py y los hooks de plata ya existian. Lo detecte en la auditoria, no antes.
