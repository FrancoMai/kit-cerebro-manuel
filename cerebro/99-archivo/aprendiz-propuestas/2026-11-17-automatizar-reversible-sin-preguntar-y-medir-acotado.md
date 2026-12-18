---
tipo: propuesta-aprendiz
created: 2026-11-17
tags: [cerebro-ia, meta-ads, productos-digitales]
status: propuesta
moc: moc-cerebro-ia
accion: UPDATE
---

# Propuesta: pedido de "la mejor forma automatica" se disena y prueba solo; medir con comando acotado

**Senal de deteccion:** Franco pide "decime la mejor forma de hacer esto automatico sin que yo tenga que decirte nada". Claude responde con un proceso y cierra con preguntas (borrado permanente o OK por tanda, cual es la lista de ofertas) que podia resolver solo. Ademas mide con `du -sh` masivo sobre `_staging`, que pasa el timeout de 120 s, y no reintenta con un metodo acotado. La verificacion del rclone se queda en `which` y `listremotes`, sin subir ni comparar.

**Causa raiz:** el agente trata una pregunta de "como" como si fuera una decision de Franco, cuando lo reversible (diseno, prueba en seco, medicion, subida a Drive sin borrar) es suyo por la regla 12; y no mide el estado real antes de proponer.

## Punto clave

- Ante "la mejor forma automatica": disenar, probar en seco y ejecutar lo reversible sin pedir permiso. Cerrar con el resultado y el paso que falta, no con preguntas.
- Medir tamanos por carpeta con timeout (ej. `timeout 60 du -sh <carpeta>` una a una, o PowerShell con `Get-ChildItem -Recurse` acotado). Nunca un `du` masivo sobre toda la raiz.
- Un timeout se reintenta con un metodo mas chico, nunca con el mismo comando.

## Leccion (propuesta, para 04-lecciones/2026-11-17-automatizar-reversible-sin-preguntar-y-medir-acotado.md)

Cuando Franco pide "la mejor forma automatica" de una tarea, Claude la disena y la prueba sin pedir permiso: lo reversible (subir a Drive sin borrar, medir, generar la lista, hacer un dry-run) se hace; lo irreversible (borrar local) se condiciona a verificacion por artefacto que Claude corre sola, no a un OK de Franco por tanda. No cierra con preguntas que podia resolver; si una pregunta queda, es una sola y de decision real. Antes de proponer, mide el estado real: lista de ofertas apagadas (leer el registro o el panel) y tamano de cada carpeta con comando acotado, por carpeta y con timeout. Un `du -sh` masivo que excede el timeout no se reintenta igual: se pasa a medicion por carpeta. Verificar el rclone por artefacto: listar el archivo subido en `gdrive:` con tamano y hash igual al local antes de borrar; `which` y `listremotes` solo prueban que la herramienta existe.

## Punto clave (cierre)
Automatizar lo reversible sin pedir permiso; medir con comandos acotados; borrar solo tras verificar en Drive.

## Linea de INDEX (UPDATE de la linea de "Estas por preguntarle a Franco..." en 04-lecciones/INDEX.md, linea 51, agregando al final)

Agregar: `[Franco pide "la mejor forma automatica" de una tarea] disenar y probar lo reversible sin preguntar; cerrar con resultado, no con preguntas; medir tamano por carpeta con timeout, nunca du masivo; borrar local solo tras verificar en Drive por tamano y hash. [[2026-11-17-automatizar-reversible-sin-preguntar-y-medir-acotado]]`

Recurrencia: 2 (2026-11-09 resolver-solo, y 2026-11-17). Al tercer caso: causa raiz + checklist dentro del agente/skill que falla (lanzar-oferta o el agente de limpieza), no agente nuevo.

## Linea de checklist (02-notas/reglas-de-franco-para-agentes.md, seccion "Checklist aprendido")

`- 2026-11-17 | todos los agentes | Ante "la mejor forma automatica", disena y prueba lo reversible sin preguntar; mide tamanos por carpeta con timeout (nunca du masivo) y borra local solo tras verificar en Drive por tamano y hash. [[2026-11-17-automatizar-reversible-sin-preguntar-y-medir-acotado]]`

(Largo: menos de 220 caracteres. Sin nombre de oferta: vale para todas.)

## Parche de procedimiento
No aplica a agentes ni skills existentes en esta entrada. Si Franco aprueba, el parche va en la skill de limpieza de staging (si se crea) con el paso "medir por carpeta con timeout".

## Recurrencia
Segunda vez de la misma causa (resolver solo sin preguntar). No es agente nuevo.

APRENDIZAJE: ante "la mejor forma automatica", disenar y probar lo reversible sin preguntar; medir con comandos acotados y verificar por artefacto antes de borrar.
