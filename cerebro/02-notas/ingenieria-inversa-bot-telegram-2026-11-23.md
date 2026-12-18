---
type: nota
created: 2026-11-23
tags:
  - cerebro-ia
status: vigente
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-23 (ingenieria inversa del bot de Telegram pedida por Franco)"
---

# Ingenieria inversa: bot de Telegram (2026-11-23)

## Punto clave
El bot (texto + audio + reporte de las 06:00) quedo andando en un dia, pero dio 3 tropiezos evitables: declare "funciona" sin probar el audio, el mensaje de error no decia la causa, y describi mal el bot de campanas por leer scripts viejos. Mejora de proceso: probar CADA via (texto y audio) con un caso real antes de decir "listo", y que toda falla diga su causa.

## Que se armo
- `~/herramientas/telegram-escucha.py`: escucha solo a Franco, texto y voz (faster-whisper local), contesta con `claude -p` en solo lectura (Sonnet, sesion propia de 25 mensajes). `--reporte` arma el reporte diario.
- Tareas: Cerebro-Telegram-Escucha (al iniciar sesion, reinicia sola) y Cerebro-Reporte-Diario-0600.

## Errores y causa raiz
| Error | Costo | Causa raiz | Arreglo |
|---|---|---|---|
| Audio fallaba con "algo fallo" | Franco probo 2 veces sin respuesta | faster-whisper llama `av.open(metadata_errors=...)`; av 19 lo rechaza | Decodificar con av directo (`decodificar`) |
| Dije "funciona" con solo texto probado | Franco se entero al usar audio | Probe una via, no las dos | Autotest de voz al arrancar y `--probar-voz` |
| Mensaje de error sin causa | Diagnostico a ciegas | Texto generico en el except | Ahora incluye el tipo de error |
| Dije que el bot de campanas no existia | 1 ida y vuelta | Lei scripts viejos y la regla 45 vieja, sin mirar la tarea programada | Mirar la tarea y el ultimo log antes de describir un bot |
| "Hola" sin respuesta al inicio | Confusion | Nadie escuchaba: sin listener, el mensaje solo espera | Listener siempre prendido |
| Reporte con avisos de Shopify | Ruido | Prompt sin la preferencia | Prompt: nunca facturas de Shopify |
| Token pegado en el chat | Queda en el historial | BotFather lo entrega en el mensaje | Franco decidio no rotarlo; no escribirlo en markdown |

## Mejoras para la proxima vez (calidad, velocidad, tokens)
- Calidad: probar texto Y audio de punta a punta antes de avisar; el autotest de voz corre solo cada vez que arranca el bot y avisa a Franco si falla.
- Velocidad: nada por reloj salvo el reporte; el listener no gasta mientras Franco no escribe.
- Tokens: Sonnet, solo herramientas de lectura, sesion reutilizada hasta 25 mensajes (`--resume`) y reporte en sesion aparte. Pendiente a medir: bajar el modelo de voz a "small" si la PC va lenta.
- Cuando se actualice av o faster-whisper, correr `py -3 ~/herramientas/telegram-escucha.py --probar-voz`.
