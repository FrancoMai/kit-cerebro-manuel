---
type: leccion
created: 2026-11-08
tags: [ofertas, productos-digitales]
status: activa
recurrencias: 1
validada: 2026-11-08
moc: moc-productos-digitales
source: "yo, sesion 2026-11-07 (voces del pan sin gluten PL)"
---

# Voz polaca: el estilo con acento argentino la deforma; auditar con Whisper

## Punto clave
La instruccion de estilo en espanol argentino hacia leer mal el polaco ("za kalcem") o devolvia sin audio. Con estilo polaco (VOZ_IDIOMA=pl) salio bien. El transcriptor de Gemini parafrasea: para auditar usar tambien Whisper local en polaco.

## Reflexion
- **Que paso:** voces con palabras mal leidas; "nabialu" tras coma sonaba "na bialu"; el oyente de Gemini no lo marcaba con fiabilidad; la clave 1 dio 429 y la herramienta no rotaba.
- **Por que paso:** el estilo estaba escrito para otro idioma y no se audito con un segundo oyente.
- **Como evitar:** estilo en el idioma del mercado; reescribir palabras que fallan (sin tocar la promesa); auditar con Whisper local; rotar claves.
- **Senal de deteccion:** voz en idioma no espanol con palabras raras o sin audio → revisar el prompt de estilo antes de regenerar (la cuota es de 10 pedidos por dia).
