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
- PASO 0 (Franco 2026-12-02): cambio masivo sobre anuncios PUBLICADOS = avisar a Franco antes (reinicia aprendizaje) y esperar su si; despues probar en 1 anuncio y mirarlo en el Administrador; recien ahi el lote. [[2026-12-02-meta-avisar-antes-de-editar-anuncios-publicados]]
- Candado + estado en disco: retoma donde quedo. Tarea programada horaria que se borra sola al terminar (regla 75).
- Error 80004 = parar y esperar, nunca reintentar enseguida.

