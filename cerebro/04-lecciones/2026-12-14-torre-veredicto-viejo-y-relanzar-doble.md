---
type: leccion
created: 2026-12-14
tags: [cerebro-ia]
status: validada
moc: pendiente
source: "Franco, sesion 2026-12-14"
---
# Torre con veredicto viejo, tarjetas que no cierran y relanzar doble

## Punto clave
La torre mostraba replicas "trabadas/frenadas" leyendo el ultimo VEREDICTO de estado.md (17:50) aunque los trabajadores ya habian retomado (23:07). El estado real = trabajador vivo (agentes-vivo.json) + secciones nuevas despues del veredicto. Dos -Retomar en el mismo segundo lanzaron 2 copias de la misma oferta (pesebre FR). Un parche con str.replace sin count rompio otra funcion (ofertas) 20 min.

## Accion
- Estado de una oferta: trabajador working manda; veredicto negativo seguido de "## " nuevo = en curso; veredicto positivo nunca se reabre (torre_vivo.en_curso).
- Aviso de la torre: se cierra solo si la oferta se retomo despues o si la orden lo vuelve obsoleto (clon manual = avisos de tokens fuera) (reconciliar_pendientes.py). Al cambiar una orden de Franco, barrer en el mismo paso las tarjetas y los ESPERA-RECURSO que dependian de la orden vieja.
- lanzar-trabajador.ps1: cerrojo .lanzando por carpeta (3 min).
- Tras parchear un script de la torre: anclas unicas (count=1) y mirar /api/vivo "fallas" vacio, no solo la funcion tocada.
