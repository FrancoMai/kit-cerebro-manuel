---
type: nota
created: 2026-12-09
tags: [cerebro-ia]
source: "yo, sesion 2026-12-09 (guardian de guardado; criterios que dio Franco en el chat cerebro-82 'Limpieza de disco duro', 2026-12-05)"
status: activa
moc: "[[moc-cerebro-ia]]"
aliases: ["Espacio en disco de la PC", "Que va a iCloud y que queda en la PC"]
---

# Criterio de espacio en disco de la PC y iCloud

## Punto clave
Meta de Franco: maximo ~500 GB usados en el disco de 1 TB, sin andar con disco externo. Lo que "guarda pero casi no abre" va a iCloud (plan de 2 TB), ordenado para no mezclar PC con iPhone (piensa sumar una MacBook). Lo que usa a mano queda en la PC. Nada se borra sin preguntarle; nunca aconsejar borrar algo que se usa.

## Reglas que dio (Franco, 2026-12-05)
- NUNCA BORRAR SOLO: todo se le pregunta antes ("no borres nada solo, decime que harias y ahi decidimos"); antes de proponer, verificar que no se este usando (regla 2).
- OFERTAS APAGADAS: se borra lo regenerable y lo intermedio que mas pesa; lo demas se guarda comprimido (.zip) en la PC (despues se propuso subir los .zip a iCloud/Respaldos/Ofertas apagadas). Se guardan los videos finales y las imagenes de como se hicieron. Los clips de TikTok NO se guardan: si se rehace la oferta, se bajan de nuevo (aunque clonar despues cueste mas).
- OFERTAS ACTIVAS: todo intacto. Activa = gasto en CP CEREBRO o CP CEREBRO 2 hoy + ultimos 7 dias (regla 60 ACTIVIDAD; la cuenta francia no cuenta).
- Se conservan: packs y herramientas de videos (pack Enzo, paquete-fran, jurado), zips de Drive y paquete-fran entre los "instaladores"; Edge, iTunes e hibernacion como estan; Spotify lo limpia el.
- Se puede borrar: instaladores de programas conocidos (Obsidian, VS Code...), cache de Python de mas de 7 dias que no se use, lo de earshot sin uso en 3 semanas (salvo lo que use el cerebro), modelos viejos de Hugging Face (queda el turbo).

## Que va a iCloud y que queda (Franco, 2026-12-05)
- A iCloud: Videos (grabaciones de pantalla), Descargas > Icon Digital, Documentos > Apple, Documentos > Claude (proyectos viejos, si no interfiere con nada actual), iCloudDrive viejo (antes comparar con el iCloud actual: lo repetido no se sube; verificar que no se pierda nada), Desktop > videos editados e imagenes SOLO si no son del cerebro.
- Queda en la PC: musica y produccion (Studio One, Native Instruments), Descargas sin clasificar, documentos personales, Screenshots, lo que use el cerebro.
- Primero lo de "casi no abro"; el resto no se sube por ahora.

## Pendiente al 05/12
Franco tenia que decidir: videos editados (iCloud o PC) y subir los .zip de ofertas apagadas + lo suelto de Descargas. La subida del iPhone seguia en curso.

## Actualizacion 2026-12-13 (Franco, chats cerebro-82 y cerebro-a0)
- LIBERAR LO YA SUBIDO A iCLOUD: automatizacion diaria Cerebro-iCloud-Liberar (03:55, `~/herramientas/icloud-liberar.ps1`, log `logs/icloud-liberar.log`): solo dentro de lo que se sube a iCloud Drive, nada afuera; antes de liberar verifica que iCloud lo marque como subido; usa "Liberar espacio" de Windows, nunca borra. Por que: dejar espacio en la PC sin perder nada.
- NUNCA borrar nada DENTRO de ~\iCloudDrive: se borra tambien de la nube. Los .zip de ofertas apagadas se MUEVEN (no copian) a iCloud Drive\Respaldos\Ofertas apagadas.
- "En armado" (no se toca) = carpeta de _staging con DUENO.txt de menos de 72 h, sesion de trabajador viva o en la cola de ofertas. Ante la duda, no se toca.
- Limpieza: primero tabla (que es, GB, ultimo uso, por que se puede borrar, que pasa si se borra) y Franco aprueba fila por fila; medir espacio libre antes y despues de cada cosa. Tampoco se tocan carpetas operativas (contracargos, aov, auditor, aprendiz-propuestas) ni ebook-muestra-*. Videos editados quedan en la PC.

## Limpieza segunda parte 2026-12-13 (Franco, chat Limpieza de disco C:)
- Criterio nuevo de Franco: "nada que afecte al cerebro, a otras ofertas ni que no sea reversible". Por eso las ofertas apagadas se comprimen ENTERAS (sin borrar clips) y van a iCloud Respaldos/Ofertas apagadas; solo se borra cache que se regenera sola.
- Resultado medido: libre C: 41,5 -> 71,8 GB. earshot/decoded sin uso >21 dias (10,7 GB, cache que earshot regenera), whisper large-v3/small/tiny (ningun script los carga; quedan turbo, medium, base), npm cache, VS Code claude-code 339-341. 7 apagadas a zip: tarot RO, iesle RO, apego ansioso RO, angelicales RO, psihologia RO, dinamici terapeutice RO, somn bebe RO.
- Causa del crecimiento: ~20 ofertas nuevas 08-13/12 (1-7 GB c/u, casi todo clips y fotogramas) y earshot decodifica cada cancion que evalua musica_congruente.py.
- Pendiente: intermedios de ofertas ACTIVAS (~30 GB estimado) esperan lista detallada y OK; Cerebro-iCloud-Liberar corre por primera vez 14/12 03:55 (sin log aun). zipfile necesita strict_timestamps=False (hay archivos con fecha anterior a 1980).
