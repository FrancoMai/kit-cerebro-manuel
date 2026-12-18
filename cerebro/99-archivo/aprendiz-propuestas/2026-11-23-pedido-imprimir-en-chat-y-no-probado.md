---
type: leccion-propuesta
created: 2026-11-23
tags:
  - cerebro-ia
  - meta-ads
status: propuesta
moc: moc-cerebro-ia
---

# Pedido de imprimir en el chat: el archivo no reemplaza la tabla

## Senal
Franco pide "imprimi en el chat" una tabla o lista, y el agente la deja solo en un archivo o resume solo una parte.

## Causa raiz
El agente tomo el archivo como entrega completa y no releyo el pedido literal antes de responder; ademas dio por probada una afirmacion (que borrar no rompe algo) mirando datos y no haciendo la prueba.

## Punto clave
- Lo que Franco pide "en el chat" va en el chat, completo y corto. El archivo es un extra, nunca el sustituto.
- Afirmar que algo "no rompe" o "funciona" solo con datos sin probarlo: decir "no probado" o probar en vivo.

## Accion
- Antes de responder, releer el pedido literal y chequear que cada item pedido este en el chat.
- Si no se pudo probar, decir "no probado" con el motivo en una linea.

## Linea de INDEX (propuesta)
`cerebro-ia | pedido "imprimi en el chat" y la respuesta deja solo el archivo, o se afirma sin probar | releer el pedido, imprimirlo en el chat y marcar "no probado"`

## Linea de checklist (propuesta, sin nombre de oferta)
`2026-11-23 | agente principal | Si el pedido dice imprimir o mostrar en el chat, va completo en el chat; el archivo es extra. Lo no probado se declara "no probado". Ver [[2026-11-23-pedido-imprimir-en-chat-y-no-probado]]`

## Accion del aprendiz
ADD. No hay leccion igual en INDEX, CLAUDE.md ni en la busqueda de "imprimi / tabla / lo pedido". Primer caso: no es 3 strikes, no hace falta checklist en otro agente.

## Franco
No hay correccion concreta de Franco en el material. El hook de parada dice que corrigio algo, pero no hay texto de correccion en esta sesion. La falla visible es: no se imprimio el arbol completo en el chat. Hay que confirmarlo con Franco antes de darla por su correccion.
