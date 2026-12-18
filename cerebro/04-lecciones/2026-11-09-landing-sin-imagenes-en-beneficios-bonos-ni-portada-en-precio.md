---
type: leccion
created: 2026-11-09
tags: [ofertas]
status: activa
recurrencias: 1
validada: 2026-11-09
moc: moc-productos-digitales
source: "yo, sesion 2026-11-09 (correccion de Franco sobre la landing rehecha de Pan PL)"
---

# Landing con 0 imagenes en beneficios y bonos, y sin portada en el precio

## Punto clave
La landing de Pan PL salio y fue auditada con 0 imagenes en 4 beneficios, 0 en 3 bonos, sin bloque de imagen entre dolores y beneficios y con la portada solo en el hero (no en #presentacion). Ninguna compuerta lo exigia. Regla para TODAS las landings. Nuggets PL es ejemplo de calidad para medir conteo y ubicacion; NO es molde, ni fuente de colores o tipografia (correccion de Franco 2026-11-09, ver [[2026-11-09-landing-generica-sin-integracion-visual-ni-comparacion-con-modelo]]).

## Reflexion
- **Que paso:** gen.py armo las secciones con texto; la estructura fija (decisiones-landings-franco-2026-10-31), evaluar-landing y landing-auditor no median imagenes por seccion.
- **Causa raiz:** regla de Franco sin compuerta medible; el auditor miraba precio y texto, no el conteo de img por seccion.
- **Regla:** (1) una imagen en cada beneficio; (2) un bloque de imagen entre dolores y beneficios; (3) la misma portada del hero (la de la promesa) dentro de presentacion/precio/reloj; (4) una imagen por bono, sin excepcion.
- **Compuerta:** contar `img` por seccion (beneficios = N items, bonos = N bonos, presentacion >= 1 con la portada del hero, bloque dolores-beneficios >= 1). Falta uno = BLOQUEA.
- **Aparte:** el pie legal queda vacio a proposito en Pan PL; no volver a preguntarlo.
- **Senal de deteccion:** vas a decir "landing lista" o auditarla sin haber contado imagenes por seccion (conteo propio de la oferta; Nuggets PL solo como referencia de calidad) → detente y cuenta.
- **Correccion 2026-11-09 (Franco, Pan PL, recurrencia 2):** la imagen entre dolores y beneficios NO puede ser panes sueltos. Tiene que mostrar el producto principal + los bonos + el texto de la oferta (la promesa). Las imagenes de contexto de otro tipo no cuentan para ese bloque.
- **Correccion 2026-11-09 (Franco, pan-pl v2, recurrencia 3) - imagenes ESTIRADAS, olas y congruencia:**
  - Causa raiz del estiramiento: atributo `height` del `<img>` sin `height:auto` en CSS (puente, beneficios con aspect-ratio + object-fit cover, portada en precio). Regla: todo `<img>` con `height:auto`, sin `object-fit` que agrande, width/height = medidas reales del archivo, nunca escalar mas del natural. Jamas estirar. Compuerta: landing-auditor mide ratio mostrado vs natural de cada img; distinto = BLOQUEA.
  - Divisores de ola SVG bajo secciones: a Franco no le gustan; sacados de toda la web. No usar.
  - La PROMESA es textualmente igual en portada del libro, landing y anuncios. congruencia-auditor existe como archivo pero NO esta cargado como tipo de agente ('not found'), asi que nunca corria: invocarlo via general-purpose con el contenido del archivo como instruccion, o registrarlo.
  - Los auditores (landing-auditor, congruencia-auditor, portada-auditor) corren SIEMPRE antes de mostrar la landing a Franco.

Relacionado: [[decisiones-landings-franco-2026-10-31]], [[2026-10-31-precio-usd-base-desde-pln-del-mercado]].
