# Propuesta 2026-11-24 | UPDATE de 2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco

Senal: el hook marca "Franco corrigio algo" cuando Franco pega en la sesion el prompt de un worker (ej. "Trabajas en ... Tarea: terminar la traduccion..."); no hubo correccion.
Causa raiz: hook-garantias-agentes.py trata como correccion cualquier mensaje de usuario con verbos de tarea, sin distinguir un prompt pegado de un reclamo.
Accion: UPDATE de la leccion existente (no leccion nueva). Parche: hook-garantias-agentes.py, deteccion de correccion: ignorar mensajes que empiecen con "Trabajas en" / "Tarea:" o que sean un prompt de claude -p; exigir verbo de reclamo (mal, error, no es, corregi, otra vez) dirigido a Franco.
INDEX (linea 82, anexar): "tambien si pega un prompt de worker ('Trabajas en... Tarea:') sin reclamo: no es correccion."
Checklist (<=220): "2026-11-24 | hook-garantias | Mensaje con prompt de worker pegado no es correccion de Franco: exigir reclamo explicito antes de proponer leccion. [[2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco]]"
