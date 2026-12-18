---
type: leccion
created: 2026-11-04
tags: [ofertas]
status: activa
recurrencias: 1
validada: 2026-11-04
moc: moc-productos-digitales
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
---

# Los efectos que se repiten van bajos y sin agudos

## Punto clave
Efecto que se repite más de 5 veces: arrancar al 10 % y sin agudos. Para verificar no alcanza el pico de la ventana (lo marca la voz): medir la banda aguda antes y después (`highpass=5000` + `volumedetect`). Bajó entre 10 y 17 dB. Si solo cambia el audio, se regenera sin volver a renderizar. Pedirle al dueño que lo oiga en el celular.


## Qué pasó
El sonido de pasar página y el del marcador del pack sonaban unas 25 veces en 34 s al 40 % de volumen. El dueño: "EXAGERADAMENTE ALTO, insoportable". El video estaba aprobado en todo lo demás. Aprobó la versión con los dos al 10 %, con pasabajos (4,5 a 5 kHz) y fundidos.

## Por qué pasó
Se les puso el mismo volumen que a golpes y whooshes sueltos, sin medir. Un sonido agudo y repetido cansa aunque su pico sea más bajo que la voz. Además, no se puede oír desde acá.

## Cómo evitar
Efecto que se repite más de 5 veces: arrancar al 10 % y sin agudos. Para verificar no alcanza el pico de la ventana (lo marca la voz): medir la banda aguda antes y después (`highpass=5000` + `volumedetect`). Bajó entre 10 y 17 dB. Si solo cambia el audio, se regenera sin volver a renderizar. Pedirle al dueño que lo oiga en el celular.

## Señal de detección
Estás por poner un efecto de sonido que se repite muchas veces → arrancá al 10 % y sin agudos, y medí la banda aguda, no el pico.
