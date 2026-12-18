---
type: leccion
created: 2026-11-11
tags: [ofertas]
status: activa
recurrencias: 2
validada: 2026-11-11
moc: "moc-productos-digitales"
---

# Investigación de mercado: cada dato sale de una fuente leída, nunca de la IA

## Punto clave
- Una cita sale de la página completa y pasa `verbatim.py check` contra esa página. Lo que devuelve WebSearch o WebFetch es solo para encontrar URLs o leer contexto, nunca es la cita. - Si una ruta de fuente de la skill no existe, buscar la fuente real (Biblioteca de Anuncios por conector, otra fuente de la skill) antes de inventar o reconstruir contenido.


## Qué pasó
Recurrencia 1: al probar WebFetch sobre una página polaca de nuggets, pedí 3 frases textuales. WebFetch devolvió 3 frases: 2 existían en la página, 1 no (era un resumen o paráfrasis del modelo). `verbatim.py check` la marcó [error]. Además, la skill investigar-mercado apuntaba a `~/fuentes/creativos/`, que no existe: el paso no tenía fuente real y podía haberse completado inventándola.
Recurrencia 2 (Franco, 2026-11-11): la investigación de mercado estaba dejando pasar datos que no salían de una fuente leída. Franco pidió que jamás se invente nada: citas, cifras, URLs, comentarios, competidores, avatar y segmento tienen que ser reales de páginas, foros o YouTube.

## Por qué pasó
WebFetch devuelve un resumen procesado por el modelo, no el texto de la página. Tratar esa salida como cita es el error de fondo. Y ante una ruta de fuente inexistente, la tentación es llenar el hueco en vez de buscar la fuente real.

## Cómo evitar
- Una cita sale de la página completa y pasa `verbatim.py check` contra esa página. Lo que devuelve WebSearch o WebFetch es solo para encontrar URLs o leer contexto, nunca es la cita.
- Si una ruta de fuente de la skill no existe, buscar la fuente real (Biblioteca de Anuncios por conector, otra fuente de la skill) antes de inventar o reconstruir contenido.
- Un [error] de verbatim.py se trata como frase no encontrada: se descarta o se busca el texto exacto, no se corrige a mano.
- Cada dato del archivo (cita, cifra, URL, comentario, competidor, avatar, segmento) sale de una fuente que se leyó. Lo no encontrado va a "Preguntas abiertas" y nunca se completa de memoria ni por IA. Un [I] inferido no sostiene el avatar ni el banco de citas.

## Señal de detección
Estás por usar un resumen de WebFetch o WebSearch como cita, por completar una ruta de fuente que no existe, o por escribir en una investigación de mercado un dato que no leíste en una fuente → detente: valida con verbatim.py contra la página completa, busca la fuente real, y si no aparece déjalo en "Preguntas abiertas".
