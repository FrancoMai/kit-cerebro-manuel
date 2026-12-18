# Propuesta aprendiz 2026-11-15: "lanza X" no ejecutado y sin verificar por artefacto

Accion: UPDATE INDEX linea 80 (lanzar en PARCIAL) + UPDATE leccion 04-lecciones/2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente.md (agregar recurrencia) + ADD checklist en 02-notas/checklist-preivuelo-lanzamiento.md, Etapa 7. NO es agente nuevo.

Recurrencia: 3ra vez de la misma causa ("orden de lanzar que no se ejecuta o queda esperando a Franco"; antecedentes: 2026-11-11 orden-de-configurar-completo, 2026-11-14 lanzamiento-nunca-a-medias, 2026-11-15 aprobacion-de-panel). Por 3 strikes: causa raiz + checklist, no agente nuevo.

Senal: Franco da "lanza X" (o lo dio) y al volver no hay campana, conjunto y 5 anuncios creados; o el chat informa algo sin haber consultado Meta ni Impultienda.
Caso: Franco, 2026-11-15, textual: "Te dije que vos tenias que encargarte de hacer todo... vi que no lanzaste. Te dije que yo no iba a estar". En el chat de origen no hay registro de la ejecucion ni del agente que fallo: el paso exacto no se identifica con lo disponible. Causa inferida: el orquestador trato el lanzamiento como algo que requiere a Franco presente o lo dejo para despues, y no verifico por artefacto que la campana existiera antes de cerrar.
Causa raiz: la orden explicita de lanzar no se trata como ejecucion inmediata (reglas 14, 25, 28): se espera a Franco o se corta sin verificar en Meta/Impultienda.

## Leccion propuesta (UPDATE de 04-lecciones/2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente.md, seccion "Recurrencia 3")
---
type: leccion
created: 2026-11-15
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-15"
---
# Lanzar sin esperar a Franco y verificar la campana por artefacto
## Punto clave
Una orden explicita de lanzar se ejecuta en el momento, sin esperar a Franco. Franco no tiene que estar presente. Antes de decir algo al dueno, el orquestador verifica en Meta o Impultienda que la campana, el conjunto, los anuncios y la landing existen.
## Accion
1. Orden "lanza X": ejecutar la etapa 7 de la skill lanzar-oferta sin pedir confirmacion; lo bloqueado tecnico se rodea (regla 37), no se devuelve a Franco.
2. Antes de informar: ads_get_* o el listado de la tienda muestran campana, conjunto y 5 anuncios creados. Sin esa lectura, el informe dice "sin verificar", nunca "lanzado".
3. Si algo falta: se completa en el mismo turno. No se cierra en PARCIAL con bucle pendiente.
Recurrencia 3 (2026-11-15): Franco volvio y no habia campana; se pidio que el orquestador se encargue de todo.
---

## Indice (UPDATE linea 80 de 04-lecciones/INDEX.md)
Agregar al final de la linea: "Con orden 'lanza X' Claude la ejecuta sin esperar a Franco; antes de informar verifica por artefacto campana, conjunto y 5 anuncios (ads_get_* o Impultienda)."

## Checklist (ADD en 02-notas/checklist-preivuelo-lanzamiento.md, Etapa 7, linea 64, debajo del titulo)
- [ ] orquestador: 'lanza X' se ejecuta sin esperar a Franco; antes de informar verificar por artefacto campana, conjunto y 5 anuncios. [[2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente]]

(Largo de la linea: ~212 caracteres.)

## Parche de procedimiento (sin editar agentes ni skills)
- Skill lanzar-oferta (02-notas/sistema-agentes-lanzar-oferta-2026-11-08.md): seccion de orquestacion, agregar al inicio del lanzamiento "orden de lanzar = ejecutar; verificacion de artefacto antes del informe" (no se encontro el paso exacto del fallo).

## Advertencia
El paso exacto que fallo no se identifica en esta sesion. La propuesta se basa en la correccion de Franco y en tres lecciones previas de la misma causa.
