# Propuesta aprendiz 2026-11-24: rodear es temporal, nada se entrega rodeado o a medias

Accion: UPDATE de [[2026-11-14-lanzamiento-nunca-a-medias]] (y refuerzo de [[2026-11-20-lanzar-nunca-terminar-turno-con-pasos-pendientes]]). Recurrencia: 3ra vez de la misma causa (11-14, 11-20, 11-24) = causa raiz + checklist dentro de agentes/skills, NO agente nuevo.

## Senal de deteccion
Un conector cae, algo falla o un auditor no puede leer; Claude "lo rodea" (via alternativa, parche, dato provisorio) y cierra con "listo" o frena con parte rodeada o pendiente.

## Causa raiz
Las reglas 37, 41 y "nunca bloqueado" dicen "rodear" y se leen como permiso de dejar el parche como solucion final, sin volver a arreglar la causa original.

## Leccion (para 04-lecciones; reemplaza o suma a la existente)
```
---
type: leccion
created: 2026-11-24
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
# Rodear un bloqueo es temporal: nada se entrega rodeado, parcial o provisorio
## Punto clave
Rodear sirve para seguir avanzando, no para cerrar. Antes de decir "listo", se vuelve a la causa original, se arregla y se verifica por artefacto. (Franco, 2026-11-24)
## Accion
1. Al rodear, anota en estado.md: "RODEO: <que> -> causa a arreglar: <cual>".
2. Antes de cerrar, lista los RODEO abiertos; cada uno se arregla de raiz (reconectar, otra via, reintento con enfoque distinto) y se verifica por artefacto.
3. Prohibido entregar con parche, dato provisorio o paso pendiente. Tampoco frenar a mitad: si la causa no se arregla ahora, se sigue con otra via hasta cerrarla.
4. Solo se le pide a Franco lo que es de su cuenta (login, plata, marca), en palabras simples.
Caso: regla de rodear conector caido leida como "dejar parche".
```

## Linea de INDEX (area cerebro-ia / agentes)
- **Estas por rodear un bloqueo (conector caido, error, auditor que no puede leer) o por cerrar con "listo"** -> rodear es solo temporal: anota el RODEO, vuelve a la causa, arreglala y verifica por artefacto antes de cerrar; nada rodeado, parcial ni provisorio. [[2026-11-24-rodear-es-temporal-no-se-entrega-a-medias]]

## Linea de checklist (medida con len, enlace incluido, medida con len)
2026-11-24 | todo agente y orquestador | Rodear es temporal: antes de cerrar arregla la causa y verifica por artefacto; nada rodeado ni parcial. [[2026-11-24-rodear-es-temporal-no-se-entrega-a-medias]]

## Parches exactos propuestos (no aplicados)
- CLAUDE.md regla 37, al final: "Rodear es temporal: se vuelve a arreglar la causa y se verifica antes de cerrar (2026-11-24)."
- CLAUDE.md regla 41, al final: "Nada rodeado, parcial ni provisorio al decir listo."
- feedback-nunca-bloqueado-seguir-solo.md: agregar misma frase.
- Skill lanzar-oferta, cierre/estado.md: agregar linea "RODEO abiertos = 0" como condicion de LANZADA.
- Auditores (meta-auditor, clon-auditor, landing-auditor): CORREGIR si el estado muestra un RODEO sin cerrar.
