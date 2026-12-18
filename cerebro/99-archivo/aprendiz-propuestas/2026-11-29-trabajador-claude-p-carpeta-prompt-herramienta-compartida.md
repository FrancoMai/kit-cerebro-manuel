# Propuesta aprendiz 2026-11-29: trabajador claude -p (carpeta, prompt, herramienta compartida)

## 1) Trabajador mandado a la carpeta de otra oferta -> UPDATE (recurrencia 2, misma causa que el candado)
- Senal: la landing/tienda de una oferta muestra titulo o textos de otra oferta; el prompt del trabajador nombra una carpeta _staging/oferta-* que no es la del candado.
- Causa raiz: el orquestador armo el prompt de "continuar" con una carpeta escrita a mano sin cruzarla con el candado ni con el id/slug de la oferta.
- Leccion UPDATE en 04-lecciones/2026-11-29-una-oferta-un-solo-orquestador-candado.md, agregar en "Que hacer":
  "Antes de lanzar o reanudar un trabajador: `candado-oferta.py --id <page id/slug>` sobre la carpeta del prompt; CARPETA EQUIVOCADA = no se lanza. Ejemplo: landing RO del bebe con titulo de otra oferta."
- Linea INDEX (UPDATE de la linea 150, agregar al final): `Antes de lanzar/reanudar un trabajador: candado-oferta.py --id <slug>; CARPETA EQUIVOCADA = no lanzar.`
- Checklist: `2026-11-29 | lanzar/modelar/clonar | Antes de lanzar o reanudar un trabajador, corre candado-oferta.py --id <slug>; CARPETA EQUIVOCADA = no lanzar. [[2026-11-29-una-oferta-un-solo-orquestador-candado]]`
- Parche: ya aplicado por el orquestador en las 3 skills (paso --id). Sin parche extra.

## 2) Prompt de claude -p cortado en PowerShell -> UPDATE (recurrencia 2; 1ra: 2026-11-07)
- Senal: el trabajador responde a un fragmento ("modela...") o no hace nada; exit 0 sin artefactos.
- Causa raiz: PowerShell 5.1 corta en el primer salto de linea/comilla el prompt multilinea pasado como argumento.
- Leccion UPDATE en 04-lecciones/2026-11-07-powershell-prompt-por-argumento-se-corta.md: recurrencias: 2, validada: 2026-11-29; en "Que hacer" agregar primero:
  "Via fija: instrucciones en un archivo de la carpeta de la oferta; el prompt es UNA linea sin comillas dobles: `Lee el archivo <ruta> y cumpli todo`. Verificar a los 2 min que el trabajador escribio algo."
- Linea INDEX (reemplaza la 96): `- [[2026-11-07-powershell-prompt-por-argumento-se-corta]] — claude -p multilinea llega cortado: prompt de 1 linea "Lee el archivo X y cumpli todo"; verificar por artefacto.`
- Checklist: `2026-11-29 | lanzar/modelar/clonar | claude -p: instrucciones en archivo y prompt de 1 linea "Lee el archivo X y cumpli todo". [[2026-11-07-powershell-prompt-por-argumento-se-corta]]`
- Parche: skills lanzar-oferta / modelar-oferta / clonar-oferta, seccion donde se lanza el trabajador: cambiar `claude -p $p` por: escribir worker-prompt.md y `claude -p "Lee el archivo <ruta> y cumpli todo"`.

## 3) Reescritura de herramienta compartida borro lo de otro chat -> ADD
- Senal: vas a reescribir entero (Write) un script de ~/herramientas o un hook usado por varios chats.
- Causa raiz: se reescribio desde la version recordada, no desde la actual en disco.
- Leccion nueva 04-lecciones/2026-11-29-herramienta-compartida-leer-version-actual-antes-de-reescribir.md:
---
type: leccion
created: 2026-11-29
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-29
moc: "moc-cerebro-ia"
source: "yo, sesion 2026-11-29"
---
# Herramienta compartida: leer la version actual antes de reescribir
## Punto clave
Un chat reescribio candado-oferta.py (v3) y borro un control que otro chat habia agregado una hora antes. Las herramientas de ~/herramientas y los hooks los tocan varios chats a la vez.
## Que hacer
- Releer el archivo en disco justo antes de cambiarlo; preferir Edit puntual a Write entero.
- Si cambio desde que lo leiste, conservar lo agregado y probarlo despues.
- Anotar el cambio en 1 linea al tope del script (fecha, que agrega).
- Linea INDEX: `- **Vas a reescribir un script de ~/herramientas o un hook compartido** -> releer en disco, Edit puntual, conservar lo de otro chat. [[2026-11-29-herramienta-compartida-leer-version-actual-antes-de-reescribir]]`
- Checklist: `2026-11-29 | todos | Antes de tocar una herramienta o hook compartido, relee la version en disco, usa Edit y conserva lo de otro chat. [[2026-11-29-herramienta-compartida-leer-version-actual-antes-de-reescribir]]`
