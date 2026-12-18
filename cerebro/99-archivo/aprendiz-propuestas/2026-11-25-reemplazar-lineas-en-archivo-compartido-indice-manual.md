# Propuesta aprendiz 2026-11-25: reemplazar lineas en archivo compartido

Accion: UPDATE de [[2026-11-18-git-stagear-solo-archivos-propios-no-carpetas]] (misma familia: commit con arbol sucio). Recurrencia: 2da vez de la familia "commit mete/deja trabajo ajeno"; la 3ra = checklist dentro de /orden.

## Senal de deteccion
Vas a commitear un archivo que otro chat tambien edito (CLAUDE.md, un agente, HOT.md) y tu cambio REEMPLAZA lineas (no solo agrega).

## Causa raiz
stage-mio.py sube solo lineas agregadas y no las borradas: el commit queda con la linea nueva y la vieja (duplicada o contradictoria). Ademas hash-object con autocrlf normaliza CRLF y ensucia el diff.

## Leccion propuesta (archivo 04-lecciones/2026-11-25-reemplazar-lineas-archivo-compartido-indice-manual.md)
---
type: leccion
created: 2026-11-25
tags: [cerebro-ia]
status: activa
moc: pendiente
---
# Reemplazar lineas en archivo compartido: indice manual, no stage-mio

## Punto clave
stage-mio y git add no sirven cuando REEMPLAZAS lineas en un archivo que otro chat tambien toca: dejan la vieja junto a la nueva. Las lineas ajenas no se tocan ni se pisan.

## Accion
1. Solo agregas lineas: stage-mio. Reemplazas o borras: indice manual.
2. Indice manual: git show HEAD:ruta, quitar en bytes SOLO tus lineas viejas, git hash-object --no-filters -w, git update-index --cacheinfo.
3. Verifica por artefacto: compara lineas HEAD vs indice; tu linea vieja no debe quedar y ninguna ajena debe cambiar.
4. Numeracion (D<n>, reglas): antes de asignar un numero, grep ese numero en la nota; otro chat pudo tomarlo (choque D50).

## Linea de INDEX
- **Vas a commitear un archivo compartido donde REEMPLAZAS lineas** -> no stage-mio ni git add: indice manual (hash-object --no-filters) y verifica que HEAD no conserve la linea vieja. [[2026-11-25-reemplazar-lineas-archivo-compartido-indice-manual]]

## Linea de checklist (<=220)
- 2026-11-25 /orden: Al reemplazar lineas en archivo compartido no uses stage-mio: indice manual --no-filters y verifica que HEAD no tenga la linea vieja. [[2026-11-25-reemplazar-lineas-indice-manual]]

## Parche de procedimiento
Skill/comando /orden (orden.md), paso 6 (uso de stage-mio): agregar "solo para lineas AGREGADAS; si reemplazas lineas, indice manual segun la leccion".
