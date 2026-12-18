# Propuesta aprendiz: oferta a modelar con angulo de dinero = riesgo Meta

Accion: ADD (grep "dinero/ingresos/politica" en INDEX: sin match). Origen: criterio de Franco, 2026-11-20 (no es error de agente).

## Senal de deteccion
Al recomendar una oferta para modelar, su promesa o angulo habla de ganar plata ("gana tus primeros 1000 USD", ingresos, negocio desde casa).

## Causa raiz
La recomendacion mide demanda y producto, pero no el riesgo de politicas de Meta del angulo (promesas de ingresos = rechazos y frases prohibidas).

## Leccion propuesta (04-lecciones/2026-11-20-oferta-a-modelar-angulo-de-dinero-riesgo-meta.md)
---
type: leccion
created: 2026-11-20
tags: [ofertas, meta-ads]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-20"
---
# Oferta a modelar con angulo de dinero: marcar riesgo Meta y dar el angulo sin dinero

## Punto clave
Toda oferta recomendada para modelar se marca si su angulo promete dinero o ingresos: en Meta esos anuncios se rechazan
seguido y no dejan decir ciertas cosas (experiencia de Franco). Junto a ella se propone el MISMO producto con un angulo sin dinero.

Ejemplo: planos de soldadura con promesa "gana tus primeros 1000 USD". Angulo sin dinero: "construilo vos en lugar de comprarlo"
(ahorro, orgullo, hobby, hacerlo con tus manos).

Accion: en cada recomendacion, una linea "Riesgo Meta: angulo de dinero SI/NO"; si es SI, otra linea "Angulo sin dinero: <promesa>".
No se descarta la oferta: se reencuadra.

## Linea de INDEX (area ofertas)
- Oferta a modelar promete ganar dinero/ingresos -> marcar "Riesgo Meta" y proponer el mismo producto con angulo sin dinero (ej. "construilo vos"). [[2026-11-20-oferta-a-modelar-angulo-de-dinero-riesgo-meta]]

## Linea de checklist aprendido
- 2026-11-20 | espia-ofertas | Marca si el angulo de la oferta promete dinero (riesgo Meta) y propone el mismo producto con angulo sin dinero. [[2026-11-20-oferta-a-modelar-angulo-de-dinero-riesgo-meta]]

## Parche al agente
Agente espia-ofertas, seccion de formato de la recomendacion (no se encontro el archivo en cerebro/.claude/agents ni ~/.claude/agents: ubicarlo antes de aplicar). Agregar al bloque de cada oferta recomendada:
"Riesgo Meta (angulo de dinero/ingresos): SI/NO. Si SI: Angulo sin dinero: <misma oferta reencuadrada: ahorro, hacerlo vos, hobby, resultado concreto>."
