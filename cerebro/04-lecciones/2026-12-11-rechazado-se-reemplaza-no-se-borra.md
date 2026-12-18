---
type: leccion
created: 2026-12-11
tags: [meta-ads]
status: validada
moc: pendiente
---
# Rechazado se apela 1 vez y se REEMPLAZA; nunca se borra a secas
## Punto clave
Un anuncio rechazado no se resuelve borrandolo. Orden: 1 apelacion. Si vuelve a rechazar, se crea uno NUEVO que lo reemplace, cambiando lo que dispara el rechazo. Recien con el nuevo creado se borra el viejo. La campana nunca queda con menos anuncios de los que debe tener.
## Senal
Campana con menos anuncios que su ficha (ej. 3 de 5, o 2 de 4 en un clon). O un script o tarea que borra DISAPPROVED sin crear el reemplazo.
## Causa
Para cortar un bucle del vigia ("SIN VIDEO" en relanzar.py reparar) se borraron rechazados en vez de rehacerlos. Ademas el relanzamiento omitio los rechazados al copiar.
## Accion
- Antes de borrar un rechazado, contar los anuncios de la ficha. El borrado va emparejado con el reemplazo ya creado.
- Si el arreglo automatico se traba, pasarlo a otro agente tras el tope. Nunca "resolver" bajando el conteo.
- Al relanzar o clonar, copiar TODOS los anuncios de la ficha, con los rechazados rehechos, no solo los aprobados.
- Cierre: anuncios vivos = ficha.
## Ampliacion 2026-12-12: el reemplazo nunca reusa el creativo rechazado
- Antes de crear: leer el motivo (ads_get_errors) y los creativos ya rechazados de la oferta en cualquier mercado.
- Prohibido reusar el video/imagen/copy rechazado (comparar video_id). Usar otro creativo ya APROBADO de la oferta (mismo angulo e idioma) o rehacer quitando lo que la politica objeta.
- Motivo de politica (servicios financieros, salud): cambiar promesa, cifras y palabras de dinero/salud en guion, subtitulos y texto; no apelar lo que es de contenido.
- Se reemplaza el mismo dia; la apelacion (max 1) corre en paralelo, nunca "apelar manana".
- Resuelto = reemplazo aprobado/ACTIVE verificado con ads_get_ad_entities; antes, "en revision". Caso: 4 reemplazos (Estonia, Idioma Rumano) con los mismos videos rechazados, rechazados al instante.
## Ejemplo
Renovacion Idioma Rumano con 3 de 5 anuncios; relanzamiento Estonia con 2 de 4 (los 2 "rechazados" ya estaban aprobados tras apelar). Repuestos 2026-12-11.
Fuente: regla dura de Franco, 2026-12-11.

- Alcance 2026-12-14 (Franco): solo rechazados PRENDIDOS (anuncio, conjunto y campana ACTIVE); un rechazado apagado no se apela ni se reemplaza (vigia-rechazos.py lo filtra).
