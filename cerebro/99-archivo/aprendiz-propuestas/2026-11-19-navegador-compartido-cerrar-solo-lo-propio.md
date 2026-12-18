# Propuesta aprendiz 2026-11-19: navegador compartido, cerrar solo lo propio
Accion: ADD leccion + UPDATE INDEX linea 71 (decia "matar chrome con chrome-trabajo\perfil, ver 9333 cerrado").
Senal: estas por cerrar el Chrome de trabajo, matar chrome.exe o comprobar que 9333 ya no responde.
Causa raiz: la regla 43 vieja y el prompt del orquestador ordenaban matar el proceso, sin contemplar que otro chat/tarea comparte la misma ventana.
Recurrencia: 1ra vez de esta causa.

## Leccion (04-lecciones/2026-11-19-navegador-compartido-cerrar-solo-pestanas-propias.md)
---
type: leccion
created: 2026-11-19
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-19"
---
# Navegador compartido: cerrar solo las pestanas propias
## Punto clave
El Chrome de trabajo (9333) lo comparten varios chats y tareas. Cada tarea cierra SOLO las pestanas que abrio. Prohibido matar chrome.exe o cerrar la ventana si otra tarea la usa; se cierra recien cuando no queda nadie.
Caso: un agente que preparaba cobro y postcompra mato todos los chrome.exe del perfil y corto pestanas de Gmail de otra tarea.
## Accion
Al abrir: anotar los ids de pestana propios (ojos.py pestanias antes/despues). Al terminar: cerrar solo esos ids. Si quedan pestanas ajenas, NO matar el proceso. Prompts a subagentes: "cerra solo tus pestanas", nunca "cerra el navegador".

## Linea INDEX (reemplaza linea 71)
- **Estas por cerrar el Chrome de trabajo o matar chrome.exe** -> cerra solo las pestanas que abrio tu tarea; con pestanas ajenas abiertas no mates el proceso ni la ventana. [[2026-11-19-navegador-compartido-cerrar-solo-pestanas-propias]]

## Linea checklist (reglas-de-franco-para-agentes.md)
- 2026-11-19 | todos los agentes con navegador | Cerra solo tus pestanas del Chrome de trabajo; nunca mates chrome.exe ni cierres la ventana si otra tarea la usa. [[2026-11-19-navegador-compartido-cerrar-solo-pestanas-propias]]

## Parche
Archivos que aun ordenan matar chrome / 9333 cerrado: ver informe del aprendiz; reemplazar esa instruccion por la linea del checklist.
