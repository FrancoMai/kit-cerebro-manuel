# Propuesta aprendiz 2026-12-03: copias de Meta por API = por partes, con reintento y retomables

Accion: UPDATE de [[2026-11-26-bidcap-copiar-por-partes-no-campana-entera]] (ya cubre 1885194 solo para BIDCAP; se generaliza a TODA copia por API y se suman 2446079 y la asignacion de usuario de sistema). Recurrencia: 2da vez de la misma causa (1885194: 2026-11-26 y 2026-12-03). No llega a 3 strikes.

## Senal de deteccion
Vas a duplicar campanas/conjuntos/anuncios por Graph (POST /{id}/copies), en lote, o a operar una cuenta publicitaria nueva con el usuario de sistema.

## Causa raiz
Se trato la copia por API como una llamada unica e instantanea: sin partir por objetos, sin manejar el limite de llamadas por cuenta y sin poder retomar a mitad.

## Leccion (texto nuevo del cuerpo, reemplaza el parrafo actual; <1.500 car.)
---
type: leccion
created: 2026-11-26
tags: [meta-ads]
status: validada
moc: moc-meta-ads
source: "Franco, sesiones 2026-11-26 y 2026-12-03; errores 1885194 y 2446079 en vivo"
validada: 2026-12-03
---
## Punto clave
Toda copia por API (BIDCAP, plan B, replica) va POR PARTES: campana (deep_copy=false) -> cada conjunto -> cada anuncio. Entre copias, pausa; si da code 17 subcode 2446079 (limite por cuenta) esperar 60 s y reintentar. Antes de cada paso, listar lo que ya existe en la copia: se retoma, nunca se duplica.

Casos: 2026-11-26 la BIDCAP de Italia fallo con deep_copy de 3+ objetos (1885194, maximo 2). 2026-12-03 en el plan B de duplicar campanas programadas, el lote disparo 2446079 y una campana quedo vacia a mitad. Ademas, el usuario de sistema LEIA una cuenta nueva pero no estaba asignado: antes de crear, POST /act_<id>/assigned_users con business=<portfolio> y tasks de anunciante.

Accion: copiar por partes; reintento con espera 60 s (maximo 3, despues otra via); retomar contando hijos de la copia; al final contar que la copia tenga los mismos conjuntos y anuncios que el original y descartar copias vacias (regla 65). Elegir anuncios por ID, no por nombre. Pasos BIDCAP: [[procedimiento-armar-bidcap-copia-campana]]

## Linea de INDEX (reemplaza la linea 159)
- [meta-ads] **Copias por API** -> por partes (1885194), espera 60 s si 2446079, retomable; cuenta nueva: assigned_users [[2026-11-26-bidcap-copiar-por-partes-no-campana-entera]]

## Linea de checklist (reglas-de-franco-para-agentes, Checklist aprendido)
- 2026-12-03 | meta-armador | Copia por API siempre por partes, con espera de 60 s ante limite 2446079 y retomando sin duplicar; contar al final. [[2026-11-26-bidcap-copiar-por-partes-no-campana-entera]]

## Moldes a cambiar
(`propagar-regla.py buscar copies` no da ningun molde de Meta que diga otra cosa; ninguno documenta la copia por API. Se agrega donde se ejecuta:)
1. `.claude/agents/meta-armador.md`, despues de la linea 26 (BARRIDO DE CIERRE), agregar:
   "COPIAS POR API (2026-12-03): POST /{id}/copies siempre por partes (campana deep_copy=false -> conjunto -> anuncios; 3+ objetos = 1885194). Code 17/2446079 = esperar 60 s y reintentar (max 3). Antes de cada paso listar la copia y seguir desde lo que falta; al final contar igual que el original. Cuenta nueva: POST /act_<id>/assigned_users business=<ID> al usuario de sistema antes de crear."
2. `02-notas/procedimiento-armar-bidcap-copia-campana.md`: en los pasos de copia sumar "si 2446079: espera 60 s y reintento; retomar contando hijos de la copia".
3. `02-notas/reglas-armado-campanas-meta.md`: una linea con el mismo texto de checklist.
Patron viejo para `propagar-regla.py viejo`: no hay (no existe version contraria escrita).

## Nota de alcance
El plan B de Franco (duplicar programadas sin gasto, 03:00 migrar a CP CEREBRO 2 si <3 DUP con spend>0, CP2 solo configurada) es una decision operativa del dia, no leccion: va al diario/HOT, no a 04-lecciones.
