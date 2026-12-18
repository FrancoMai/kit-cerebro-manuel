# Propuesta aprendiz: cambios masivos en Meta de a uno, leyendo medidores

Accion: ADD (grep "80004", "usage", "limite de llamadas" en INDEX, reglas-de-franco-para-agentes y CLAUDE.md: sin match)
Recurrencia: 1ra vez de esta causa. Sin checklist de agente.

## Senal de deteccion
Hay que editar/crear/borrar muchos anuncios, conjuntos o campanas en Meta por API (>10 objetos), o aparece error 80004 / "too many calls".

## Causa raiz
Se fijo el ritmo de llamadas a ojo (pausas de 20-55 s) sin leer los medidores de uso que Meta devuelve en cada respuesta.

## Leccion (04-lecciones/2026-12-02-meta-cambios-masivos-de-a-uno-con-medidores.md)
---
type: leccion
created: 2026-12-02
tags: [meta-ads, cerebro-ia]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-12-02"
---
# Cambios masivos en Meta: de a uno, leyendo medidores, como tarea que retoma sola

## Punto clave
Corregir 263 anuncios con pausas de 20-55 s hizo que Meta frenara la cuenta (80004). Franco: "que sea imposible que Meta te frene, tardate lo que sea, terminalo solo".

## Accion
- Mas de 10 objetos a cambiar = nunca un bucle en el chat. Se usa `~/herramientas/fix-multianunciante.py` como molde.
- Leer x-business-use-case-usage y x-ad-account-usage en cada respuesta; con cualquier medidor >=25% pausar hasta que baje.
- 1 objeto cada 4-8 min (max ~10/h); nada entre 00:30 y 03:00 (bots de madrugada).
- Candado + estado en disco: retoma donde quedo. Tarea programada horaria que se borra sola al terminar (regla 75).
- Error 80004 = parar y esperar, nunca reintentar enseguida.

## Linea de INDEX (area meta-ads)
- Cambio masivo en Meta (>10 objetos) o error 80004 -> de a uno cada 4-8 min, medidores de uso <25%, tarea que retoma sola: [[2026-12-02-meta-cambios-masivos-de-a-uno-con-medidores]]

## Linea de checklist (reglas-de-franco-para-agentes)
- 2026-12-02 | meta-armador, meta-vigia | Cambio masivo en Meta: de a uno cada 4-8 min, pausa si un medidor pasa 25%, tarea programada que retoma sola [[2026-12-02-meta-cambios-masivos-de-a-uno-con-medidores]]

## Parche sugerido (no aplicado)
meta-armador y meta-vigia, seccion de reglas de API: agregar la linea de checklist tal cual.
