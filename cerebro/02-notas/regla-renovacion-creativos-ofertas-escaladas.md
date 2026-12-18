---
type: nota
created: 2026-12-08
tags: [meta-ads, ofertas]
source: "yo, sesion 2026-12-08 (Franco)"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Renovacion de creativos en ofertas escaladas"]
---

# Renovacion de creativos en ofertas escaladas

## Punto clave
- Oferta escalada = la misma oferta activa en 5+ mercados (hoy: Sabiduria Oculta).
- Se renueva un mercado con 6+ dias y ROAS real desde el lanzamiento por encima de break even (o 15+ ventas). Solo NO se renueva si esta en break even o pierde.
- Renovacion = campana NUEVA, 25 USD, 1-1-5. Nunca repetir en un mercado un anuncio ya subido ahi. NUNCA como conjunto dentro de la campana original (Franco 2026-12-10: duplica el gasto y el bot mide por campana).

## Regla (Franco, 2026-12-08)
- Cuando: mercado con 6+ dias corriendo o que ya corrio (activo, pausado o apagado por el bot: cuenta igual, Franco 2026-12-08). LO QUE MAS PESA: 15+ ventas desde el lanzamiento = se renueva. ROAS real (Impultienda) medido DESDE EL DIA DE LANZAMIENTO de la campana, nunca solo los ultimos dias. Mira el ROAS 1,80+ como referencia, pero renueva tambien con 15+ ventas; la unica razon para no renovar es ROAS en break even (~1,06-1,12) o abajo.
- Mercado ya renovado: se vuelve a renovar ANTES de que su campana llegue a break even (mirando el maximo de tiempo): programar la renovacion cuando el ROAS acumulado viene bajando hacia break even.
- Como: campana nueva (nombre "<Pais> <Oferta> - RENOVACIONES - dd/mm/aa", ej. "Japón S/O - RENOVACIONES - 09/12/26" (Franco 2026-12-08)), presupuesto 25 USD en la campana (CBO), 1 conjunto, 5 anuncios.
- Cuenta (Franco 2026-12-18): la campana de renovacion se CREA en ESCALA Winners act_<CUENTA_META> (S/O: ESCALA GLOBAL S/O act_<CUENTA_META>), aunque el mercado haya corrido en CP CEREBRO / CP CEREBRO 2 (deshabilitadas).
- Que anuncios: analizar TODAS las renovaciones y clones de la oferta (historial de francia, CP CEREBRO y CP CEREBRO 2 + las 3 cuentas nuevas); elegir los 5 con mas ventas y mejor ROAS, traducidos al mercado. Si no hay 5 validos, completar con nuevos en el mismo angulo/coherencia de lo que ya vendio.
- NUNCA repetir en un mismo mercado un anuncio ya subido en ese mercado (ni el ganador): en ese mercado tiene que cambiar el angulo o al menos las palabras. Entre mercados SI se reusa (ganador de Grecia traducido a Rumania), asi no hay que volver a validarlo.
- APRENDER DE CADA RENOVACION (Franco, 2026-12-11, regla dura): antes de armar una renovacion (o modelar, clonar o hacer la tanda de una oferta), mirar en TODOS los mercados y las 3 cuentas que videos y angulos vendieron y cuales no (Impultienda manda). Se hacen mas de los angulos que funcionaron y se evitan los que no. Lo que funciona en un mercado muy probablemente funciona en otro. El resultado por angulo se anota en el ranking de la oferta (ej. _staging/oferta-renovacion-so-*/datos/ -> destilar a [[aprendizajes-creativos-sabiduria-oculta]]).
- SIN DESENFOQUE EN EL LIBRO (Franco, 2026-12-11, regla dura): en los videos se ve el libro y sus paginas, aunque esten en otro idioma (no se leen y la caja dice "disponible en <idioma/pais>"; vale sobre CERO INGLES para el hojeo). El UNICO desenfoque permitido es el nombre del autor en la tapa del final. Error del 09/12: se desenfoco el hojeo de 0-4 s en ~54 videos S/O y se rehicieron. Grecia y Bulgaria (paginas reales del ebook en su idioma) quedan como formato en prueba.
- La campana vieja: decide el bot Luca (regla 45) con sus parametros; la renovacion no la apaga.

## Primera tanda (pedida 2026-12-08, arranque 2026-12-09 00:00 AR)
Idioma Portugues BR, Suecia, Idioma Checo, Eslovaquia, Corea del Sur, Ucrania, Portugal, Francia, Chequia.

## Automatizacion
Tarea Cerebro-Renovacion-Diaria, 01:50 AR, herramientas/renovacion-diaria.ps1 (trabajador hibrido, despierta la PC).

- REEMPLAZOS VISIBLES Y CONTROLADOS (Franco 2026-12-11, error grave): (1) el anuncio de reemplazo lleva en el nombre ' - NUEVO dd/mm' (nunca el mismo nombre que el viejo); (2) el informe abre con 'AHORA siguen prendidos los VIEJOS; el cambio es a las HH:MM' o 'YA prendidos los NUEVOS'; (3) despues de todo cambio (00:00 o inmediato) se verifica por API par por par: nuevo ACTIVE y viejo DELETED; si falla, se reintenta y va URGENTE. Nunca decir 'cambiado' sin esa lectura.

- RECHAZADO NUNCA SE BORRA SIN REEMPLAZO (Franco 2026-12-11, regla dura): 1 apelacion (de dia, Claude in Chrome) y si vuelve a rechazar, REEMPLAZO nuevo (otro video del mismo angulo e idioma, o el de otro mercado de la misma oferta con voz/subtitulos del idioma); el rechazado se borra SOLO con el reemplazo ya creado. Al copiar/clonar/renovar se copian TODOS los anuncios de la ficha (los rechazados se reemplazan, no se omiten). Nunca una campana con menos anuncios de los que debe (ficha; vieja contando rechazados; renovaciones 5). El reemplazo NUNCA reusa el video/creativo rechazado (ni en otro mercado): cambia el contenido que Meta objeto (politica de dinero/salud: promesa, cifras, palabras) o usa otro creativo ya aprobado; se hace el mismo dia, no 'apelar manana'. Resuelto = reemplazo aprobado en vivo verificado; antes, 'en revision'. [[2026-12-11-rechazado-se-reemplaza-no-se-borra]] [[feedback-rechazado-se-reemplaza-no-se-borra]]
