---
type: leccion
created: 2026-11-23
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-23"
validada: 2026-11-23
---
# Probar CADA via de una herramienta antes de decir "funciona"

## Punto clave
Si una herramienta acepta varias entradas (texto y audio), se prueba cada una con un caso real antes de avisar "listo". Y todo error al usuario lleva su causa, no un "algo fallo".

## Que paso
Bot de Telegram: probe el texto y avise "funciona". El audio fallaba (av 19 rechazaba `metadata_errors` de faster-whisper) y el mensaje solo decia "algo fallo". Franco lo sufrio dos veces.

## Como se evita
- Autotest de cada via al arrancar (`--probar-voz`) y tras actualizar librerias.
- Error con tipo de excepcion; el detalle va al log.
- No depender de funciones internas de otra libreria cuando se puede llamar directo a la de base.
