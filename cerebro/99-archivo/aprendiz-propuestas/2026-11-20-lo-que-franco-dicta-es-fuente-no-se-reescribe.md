## Propuesta aprendiz 2026-11-20: texto dictado por Franco = fuente literal (UPDATE)

Accion: UPDATE de 2026-11-19-nombre-del-producto-es-el-que-dio-franco (ya cubre nombre/promesa). Se agrega la generalizacion y 3 parches. No es agente nuevo.

Senal de deteccion: una pieza publicada (H1, portada, ebook, anuncio, upsell) tiene un nombre, plazo, numero o precio que Franco no escribio; o el auditor aprueba porque las piezas coinciden entre si.

Causa raiz (una frase): los auditores validaban coherencia entre piezas en vez de contra la orden cruda de Franco, y una regla vieja ("optimizar") quedo viva en varios archivos tras la decision nueva.

Recurrencia: 2 ofertas (bebe IT, menopausia IT). A la 3ra: checklist ya esta en los 11 agentes; no agente nuevo.

### Leccion (UPDATE, agregar al final de la existente, <=1.500 car.)
## Punto clave (adicional)
Todo dato que Franco dicta (nombre, promesa, precio, plazo, orden de pasos) es la fuente. Un auditor compara contra la orden cruda guardada, nunca solo entre piezas: piezas coherentes entre si pero distintas de la fuente = CORREGIR. Cuando Franco cambia una regla, se hace grep de la frase vieja en agentes, skills y notas y se corrige en el mismo paso; una regla vieja viva reaparece en la proxima oferta.
## Accion
1. Al recibir un cambio de regla: grep de 3 palabras de la frase vieja en .claude/agents, ~/.claude/skills y 02-notas; reemplazar o marcar SUPERSEDE en todas.
2. Cada auditor lista que fuente usa (brief-franco.md) en su informe.

### Parches exactos (los aplica el orquestador, no yo)
- ebook-auditor-previo.md y ebook-auditor.md, seccion de compuertas, 1 linea nueva: "Compuerta nombre y promesa de Franco: titulo y subtitulo de tapa y portada de seccion = nombre_franco/promesa_franco de brief-franco.md, literal; sin numero/plazo inventado. Distinto = CORREGIR."
- postcompra-auditor.md, seccion de compuertas, 1 linea: "Si el HTML nombra el producto principal, el nombre = nombre_franco literal (brief-franco.md)."
- Verificado: estos 3 son los unicos agentes de produccion/auditoria de oferta sin la compuerta (los clon-* copian el original: el original manda, regla 70).

### Linea de INDEX (UPDATE de linea 37, anexar)
... Cambio de regla de Franco = grep de la frase vieja en agentes/skills/notas y corregir todo en el mismo paso. [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]]

### Linea de checklist (<=220 car.)
2026-11-20 | auditores | Compara cada pieza contra la orden cruda de Franco (brief-franco.md), no solo entre piezas; regla nueva = grep y corrige la vieja en todo | [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]]
(largo medido ~195)

### Registro de pruebas Meta
No aplica (no es prueba de Meta).
