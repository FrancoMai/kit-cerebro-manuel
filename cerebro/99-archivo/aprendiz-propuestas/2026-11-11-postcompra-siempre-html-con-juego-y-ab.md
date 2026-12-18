# Propuesta aprendiz 2026-11-11: postcompra siempre HTML con juego y A/B

Accion: ADD (leccion nueva) + UPDATE de `procedimiento-postcompra-impultienda-juegos-y-ab` (marcar el bloque trivia/oferta comun como NO APLICAR y remitir a `procedimiento-postcompra-html-juegos-ab-obligatorio`). Recurrencia: 1ra vez de esta causa (no hay 3 strikes); la regla 54 y los agentes ya cubren el checklist, no hace falta otro agente.

## Senal de deteccion
Estas por armar, revisar o copiar un upsell/downsell de postcompra en Impultienda, o ves un postcompra con oferta comun/diseno de plantilla, trivia o multiple choice.

## Causa raiz
El procedimiento viejo permitia oferta comun con trivia y tomaba una oferta ya armada como molde, y no existia un agente dedicado que construyera y auditara postcompras.

## Leccion (para 04-lecciones/2026-11-11-postcompra-siempre-html-con-juego-y-ab.md)
```
---
type: leccion
created: 2026-11-11
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
validada: 2026-11-11
---
# Postcompra: siempre HTML propio con juego imposible de fallar y A/B

## Punto clave
Toda oferta postcompra (upsell y downsell) es HTML propio con un juego dopaminico que no puede fallar. Trivia, multiple choice y juegos donde se escribe quedan prohibidos. Ninguna oferta existente es molde.

## Que paso
Los postcompra usaban oferta comun/diseno con trivia. Franco lo rechazo (2026-11-11). Hallazgo: una oferta tiene A/B solo en la oferta 1; otra tiene 3 ofertas sin A/B ni downsell; otra no tiene funnel postcompra.

## Accion
1. Construir con guardar_html_postcompra y alternar_html_postcompra (via postcompra-constructor); auditar con postcompra-auditor.
2. Juego: ruleta, cartas, raspadita, tragamonedas, caja o dado; el cliente siempre gana.
3. Estructura plantilla 01: promesa, 2-3 dolores, 2-3 beneficios, para generar NECESIDAD.
4. Downsell: rebaja real (ej. -50%) con titulo "si fue el precio".
5. A/B siempre, con una sola variable logica (2 upsells o 2 formas de mostrarlo).
6. Revisar que cada oferta del funnel tenga A/B y downsell antes de decir "listo".
Ver [[procedimiento-postcompra-html-juegos-ab-obligatorio]] y regla 54.
```

## Linea de INDEX
- **Estas por crear o revisar un upsell/downsell postcompra** -> HTML propio con juego imposible de fallar (sin trivia ni escribir), estructura plantilla 01, downsell -50% "si fue el precio", A/B con una variable; ninguna oferta es molde. [[2026-11-11-postcompra-siempre-html-con-juego-y-ab]]

## Linea de checklist (<=220 car.)
- 2026-11-11 | postcompra-constructor/auditor | Todo postcompra es HTML propio con juego imposible de fallar, promesa+dolores+beneficios, downsell con rebaja real y A/B; nunca trivia. [[2026-11-11-postcompra-siempre-html-con-juego-y-ab]]

## Parche de procedimiento
- Nota `procedimiento-postcompra-impultienda-juegos-y-ab`, al tope: "Parcialmente reemplazada por [[procedimiento-postcompra-html-juegos-ab-obligatorio]] el 2026-11-11: trivia y oferta comun NO APLICAR". Requiere confirmacion de Franco para archivar (regla 5), solo marcar.
- Agentes: sin cambio (ya creados con la regla).

## Pendientes detectados (accion, no leccion)
Reconstruir con los agentes: oferta con 3 postcompras sin A/B ni downsell, oferta sin funnel postcompra, y revisar el A/B de la oferta 1 de Nuggetsy (Nuggets no es molde).

APRENDIZAJE: todo postcompra de toda oferta es HTML propio con juego imposible de fallar (nunca trivia), estructura promesa-dolores-beneficios, downsell con rebaja real y A/B con una variable; ninguna oferta existente es molde.
