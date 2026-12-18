# Propuesta 2026-11-19: texto retirado se SACA de CLAUDE.md, no se marca "NO APLICAR"

**Senal de deteccion:** estas por editar CLAUDE.md (o cualquier archivo que se carga en cada chat: MEMORY.md, HOT.md) y una regla, fragmento o decision deja de valer; o ves "NO APLICAR", "DESCARTADO", "DEROGADO" o un "anexo archivado" dentro de ese archivo.

**Causa raiz (1 frase):** se trato el archivo de carga permanente como archivo historico y se conservo el texto muerto marcado, cuando la trazabilidad ya la dan git y una nota en 02-notas.

**Accion:** ADD. Grep en INDEX.md: solo hay una linea cercana (CLAUDE.md se achico por /actualizar), es otro tema. Recurrencia: 1ra vez registrada (no es 3 strikes).

## Leccion propuesta (archivo 04-lecciones/2026-11-19-claude-md-texto-muerto-se-saca-no-se-marca.md)

```
---
type: leccion
created: 2026-11-19
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "Franco, sesion 2026-11-19"
---
# Texto retirado: se saca de CLAUDE.md, no se marca "NO APLICAR"

## Punto clave
CLAUDE.md se carga entero en cada chat. Un fragmento marcado "NO APLICAR", DESCARTADO o DEROGADO igual se lee y se paga en tokens cada vez, y confunde al agente sobre que vale. Marcar no es retirar.

## Que paso
En CLAUDE.md quedaron ~10 fragmentos muertos marcados y un anexo, en vez de sacarlos. Franco: "por que no directamente sacarlas? asi achicamos el CLAUDE.md".

## Como evitar
1. Cuando algo deja de valer en un archivo siempre cargado (CLAUDE.md, MEMORY.md, HOT.md): SACARLO del archivo, no marcarlo.
2. Si el texto tiene valor historico: guardarlo antes en una nota de 02-notas/ (sin wikilink desde CLAUDE.md) y recien despues sacarlo. Git conserva el resto.
3. Dejar a lo sumo una referencia corta a la nota solo si un agente la necesita para actuar distinto; si no, ni eso.
4. Si hay reemplazo, escribir solo la regla vigente, sin "antes decia".
5. Al editar CLAUDE.md, buscar "NO APLICAR|DESCARTADO|DEROGADO|archivad" y limpiar lo que aparezca.
```

## Linea de INDEX (area cerebro-ia)
- **Vas a editar CLAUDE.md/MEMORY.md/HOT.md, o ves "NO APLICAR"/DEROGADO dentro de ellos** -> [[2026-11-19-claude-md-texto-muerto-se-saca-no-se-marca]]: lo retirado se pasa a nota 02-notas + git y se SACA del archivo; nunca se marca.

## Linea de checklist (<=220 caracteres)
2026-11-19 | quien edite CLAUDE.md/MEMORY.md/HOT.md | Al retirar una regla, guardala en una nota de 02-notas y sacala del archivo; nunca la dejes marcada NO APLICAR. [[2026-11-19-claude-md-texto-muerto-se-saca-no-se-marca]]

## Parche a agentes/skills
Ninguno. Opcional: que `sintesis-cerebro.py` avise si CLAUDE.md contiene "NO APLICAR|DEROGAD|DESCARTAD" (decision de Franco).
