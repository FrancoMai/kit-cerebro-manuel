# Propuesta aprendiz: "lanza X" cerrado sin lanzar (3ra recurrencia)
Accion: UPDATE leccion [[2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente]] (recurrencias: 3) + UPDATE INDEX linea 80 + ADD checklist en la skill lanzar-oferta.
Recurrencia: 3 strikes (2026-11-12, 2026-11-14 [[2026-11-14-lanzamiento-nunca-a-medias]], 2026-11-15). Causa raiz + checklist en el orquestador lanzar-oferta. No agente nuevo.

## Senal de deteccion
Orden "lanza X" y la sesion cierra con bumps, portadas o memoria guardados, pero sin campana publicada en Meta, sin landing publicada o sin pasarela verificada. Tambien: "listo" o cierre sin verificar por artefacto.

## Causa raiz
El orquestador tomo las tareas intermedias como fin de la orden. No verifico por artefacto el estado final (campana, landing, pasarela) antes de cerrar, y trato la ausencia de Franco como pausa en vez de como orden a ejecutar de punta a punta (reglas 25, 28, 41).

## Leccion (update de 04-lecciones/2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente.md)
---
type: leccion
created: 2026-11-12
tags: [ofertas, meta-ads]
status: activa
recurrencias: 3
moc: moc-meta-ads
source: "yo, sesiones 2026-11-12, 2026-11-14 y 2026-11-15 (Franco: 'Te dije que vos tenias que encargarte de hacer todo... no lanzaste')"
---
# "lanza X" se cierra solo con la campana publicada
## Punto clave
Lanzar = ejecutar hasta el final sin Franco presente. Bumps, portadas o memoria no son lanzar. Tercera vez que se cierra a medias.
## Accion
1. Antes de decir "listo" o cerrar la sesion: verificar por artefacto la campana (1 campana, 1 conjunto, 5 anuncios publicados o en revision), la landing publicada, la pasarela del pais, UTM y token CAPI.
2. Si queda un bloqueo: resolverlo o dejar escrito el bloqueo exacto con el paso siguiente. Nunca cerrar con pendiente implicito.
3. Franco ausente no es pausa: la orden con fecha se ejecuta (regla 28).

## Linea INDEX (UPDATE linea 80)
"... Lanzar = campana 1-1-5 publicada y landing con pasarela verificadas por artefacto; bumps y portadas no cuentan; con Franco ausente se ejecuta entero [[2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente]]"

## Linea checklist (reglas-de-franco-para-agentes.md, skill lanzar-oferta)
2026-11-15 | orquestador lanzar-oferta | Antes de decir listo: campana 1-1-5, landing y pasarela verificadas por artefacto; bumps o portadas no cuentan. [[2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente]]

## Parche de procedimiento
Skill lanzar-oferta, seccion de cierre o entrega (la ultima seccion antes de reportar): agregar paso "verificar por artefacto campana publicada, landing publicada, pasarela del pais; si falta algo, ejecutarlo o dejar el bloqueo exacto". Linea exacta: a confirmar por el auditor al aplicar, la skill no esta leida en esta propuesta.
