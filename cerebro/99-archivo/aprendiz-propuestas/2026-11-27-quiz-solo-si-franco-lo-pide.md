# Propuesta aprendiz 2026-11-27: quiz solo si Franco lo pide

Accion: ADD (INDEX sin match de "quiz"; CLAUDE.md Vigentes linea QUIZ ya corregida = no tocar; skill quiz-landing y modelar-oferta ya corregidas). Recurrencia: 1ra vez.

Senal de deteccion: "lanza X" o "modela X" sin la palabra "con quiz", o skill opcional cuya descripcion se dispara con un pedido generico.
Causa raiz: la descripcion de una skill opcional nueva se disparaba con el pedido generico ("lanza X") en vez de exigir la palabra que la activa.

## Leccion propuesta: 04-lecciones/2026-11-27-skill-opcional-solo-con-su-palabra-de-activacion.md
---
type: leccion
created: 2026-11-27
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-27"
---
# Una skill opcional se activa solo con su palabra exacta

## Punto clave
Un formato opcional (ej. quiz) se usa SOLO si Franco lo dice en el pedido ("lanza X con quiz", "modela X con quiz"). Sin esa palabra, oferta normal.
La descripcion de toda skill opcional nombra su palabra de activacion y nunca se dispara con "lanza X" a secas.

## Caso
Se creo quiz-landing con una descripcion que saltaba con "lanza X": riesgo de meter quiz en ofertas que no lo pidieron. Franco: "el quiz solo aplica si yo te lo aclaro".
Excepcion declarada por Franco: SOLO en ofertas con quiz valen "X personas haciendo el test", "oferta hasta hoy", testimonios y "quedan X cupos" (sobre la regla 44 solo ahi). Fuera del quiz sigue la regla 44.

## Accion
Al crear o editar una skill opcional: en su description, "Usar SOLO si el pedido dice <palabra>". Al recibir "lanza/modela X": buscar la palabra; si no esta, flujo normal.

## Linea de INDEX (productos-digitales)
- Skill/formato opcional (quiz u otro) se activa solo con su palabra exacta en el pedido; sin ella, flujo normal -> [[2026-11-27-skill-opcional-solo-con-su-palabra-de-activacion]]

## Linea de checklist (lanzar-oferta / modelar-oferta)
- 2026-11-27 lanzar-oferta: usa un formato opcional (quiz) solo si el pedido lo nombra; la description de skill opcional exige su palabra [[2026-11-27-skill-opcional-solo-con-su-palabra-de-activacion]]
