# Propuesta aprendiz 2026-12-09: alcance en Meta = solo lo que Franco nombro

Accion: ADD (leccion nueva) + UPDATE moldes. Recurrencia: 2da forma del mismo patron que [[2026-11-19-quitar-elemento-puntual-cambiar-lo-minimo]] (ampliar alcance por inferencia); no es 3er strike aun.

## Senal de deteccion
Orden de Franco sobre Meta con referencia ambigua ("las que ya hiciste", "las renovaciones", "esas campanas") y el conteo de objetivos encontrado es mayor al que se hablo en el chat.

## Causa raiz
Se resolvio la referencia ambigua buscando TODO lo que matchea en la cuenta, en vez del conjunto acotado del que venia hablando Franco (5 paises), y se ejecuto sin listar el conteo antes.

## Leccion (04-lecciones/2026-12-09-meta-alcance-ambiguo-listar-y-ejecutar-solo-lo-nombrado.md)
```
---
type: leccion
created: 2026-12-09
tags: [meta-ads]
status: validada
moc: pendiente
source: "Franco, correccion 2026-12-09"
---
# Meta: alcance ambiguo = listar y ejecutar solo lo nombrado

## Punto clave
Orden de Meta con alcance ambiguo: el alcance es lo que Franco nombro en el chat, nunca todo lo que matchea en la cuenta. Antes de crear, una linea "Voy a tocar N campanas: A, B, C (+X USD/dia)"; si N supera lo nombrado, se ejecuta solo lo nombrado y lo extra va como advertencia (reglas 10 y 14).

## Caso
Franco pidio subir "las renovaciones que ya hiciste" (5 paises de la prueba) dentro de sus campanas. Se crearon 18 conjuntos con 89 anuncios en CP CEREBRO (+180 USD/dia ABO). Esperado: 5.

## Accion
- Antes de crear/duplicar en Meta: contar objetivos y comparar con lo nombrado.
- Conteo > nombrado = solo lo nombrado; el resto se ofrece en una linea, no se hace.
- Suma de presupuesto nuevo informada antes de crear.
```

## Linea de INDEX (04-lecciones/INDEX.md, area meta-ads)
- **Orden de Meta con referencia ambigua ("las que hiciste") y mas objetivos que los hablados** -> ejecutar solo lo nombrado; listar N campanas y +USD/dia antes de crear. [[2026-12-09-meta-alcance-ambiguo-listar-y-ejecutar-solo-lo-nombrado]]

## Linea de checklist (agente meta-armador, Checklist aprendido)
- 2026-12-09 Antes de crear en Meta lista N objetivos y +USD/dia; si N supera lo que Franco nombro, ejecuta solo lo nombrado. [[2026-12-09-meta-alcance-ambiguo-listar-y-ejecutar-solo-lo-nombrado]]

## Moldes a cambiar
(buscado con `propagar-regla.py buscar alcance`; ningun molde dice lo contrario, falta la regla operativa en los que crean en Meta)
1. `.claude/agents/meta-armador.md` linea 25, agregar al final: "ALCANCE (Franco 2026-12-09): antes de crear, una linea 'N campanas/conjuntos: ... (+X USD/dia)'; si N supera lo que Franco nombro en la orden, solo lo nombrado; lo extra se ofrece, no se crea."
2. `02-notas/regla-renovacion-creativos-ofertas-escaladas.md` tras linea 22, agregar: "- Alcance: subir renovaciones solo en los mercados que Franco nombro o que la tarea diaria 01:50 eligio; nunca 'todas las existentes' por inferencia (Franco 2026-12-09)."
3. `CLAUDE.md` regla 10, sin cambio de texto (ya cubre); opcional sumar al final "(Meta: listar N objetivos antes de crear, 2026-12-09)".
Patron viejo para `propagar-regla.py viejo`: no existe.

## Accion correctiva pendiente (para el orquestador, no aprendiz)
Los 13 conjuntos de sobra (+presupuesto) siguen en CP CEREBRO: decidir con Franco cuales quedan (pausar no es borrar; regla 14).
