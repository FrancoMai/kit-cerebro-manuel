# Propuesta 2026-11-19: "lanza X" = campana activada y programada, nunca apagada ni "te aviso"

## Senal de deteccion
El cierre de un turno de lanzamiento dice "te aviso cuando quede prendida", "queda pendiente activar" o lista pasos que faltan, con la campana en PAUSED.

## Causa raiz (una frase)
El orquestador trato "activar la campana" como un paso aparte que espera aviso, en vez de parte de "lanza"; la unica excepcion es la frase explicita "lanza pero no publiques".

## Accion: UPDATE (no ADD)
Ya existen [[2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente]] y [[2026-11-14-lanzamiento-nunca-a-medias]] (INDEX lineas 15 y 81). Se agrega esta nueva sub-regla a la leccion 2026-11-12 y se extiende la linea 81 del INDEX. Recurrencia: 3ra variante del mismo fallo (cierre a medias) -> la prevencion va como checklist dentro de la skill lanzar-oferta, no como agente nuevo.

## Leccion (texto para anexar a 2026-11-12, tag meta-ads)
---
type: leccion
created: 2026-11-19
tags: [meta-ads, productos-digitales]
status: activa
moc: moc-meta-ads
source: "Franco, 2026-11-19"
---
# "Lanza X" incluye prender la campana (programada para manana 00:00)
## Punto clave
"Lanza X" ya es la orden de activar en Meta Ads. La campana se deja ACTIVA con inicio programado manana 00:00 (hora de la cuenta). Solo queda apagada si Franco dice textualmente "lanza pero no publiques". Cerrar un turno con "te aviso cuando quede prendida" o con pasos pendientes es fallo.
## Accion
1. Con "lanza X": al terminar el chequeo-lanzamiento en verde, activar (ads_activate_entity) con start_time manana 00:00 sin preguntar.
2. Verificar por artefacto (ads_get_ad_entities): status ACTIVE y fecha de inicio correcta; registrar el id en estado.md.
3. Si algo falla, volver a la etapa y corregir en el mismo turno (regla 67); no cerrar con pendientes.
Ejemplo: S/O Paises Bajos, 2026-11-19, se cerro el turno prometiendo avisar.

## Linea de INDEX (reemplaza el inicio de la linea 81)
- **Estás por cerrar un "lanza X"** -> "lanza" ya incluye activar la campana con inicio manana 00:00; solo queda apagada con "lanza pero no publiques"; prohibido cerrar con "te aviso" o pasos pendientes. [[2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente]]

## Linea de checklist (<=220 caracteres, sin oferta)
2026-11-19 | orquestador/lanzar-oferta | Con "lanza X": activa la campana con inicio manana 00:00 y verificala ACTIVE; solo pausa si dice "no publiques"; jamas cierres con "te aviso" ni pendientes. [[2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente]]

## Parche exacto
Skill lanzar-oferta, seccion de cierre (donde esta "PROHIBIDO PARCIAL"): agregar linea "Ultimo paso obligatorio: ads_activate_entity con inicio manana 00:00 y verificar ACTIVE; sin esa verificacion no se cierra. Excepcion unica: Franco dijo 'lanza pero no publiques'." Mismo texto en el cierre del orquestador.

## Recurrencia
Si, 3ra vez del patron "lanzamiento cerrado a medias": causa raiz + checklist en la skill.
