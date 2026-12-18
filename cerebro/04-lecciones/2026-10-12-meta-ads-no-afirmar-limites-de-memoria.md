---
type: leccion
created: 2026-10-12
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-12, recurrencias hasta 2026-10-18), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 7
validada: 2026-10-18
moc: moc-meta-ads
---

# No afirmar de memoria lo que el conector o Meta pueden hacer, ni lo que van a hacer

## Punto clave
Cargar el esquema de la herramienta (ToolSearch) y leer su descripcion antes de decir que algo no se puede; marcar la procedencia. - Lo que Meta va a hacer con un cambio (presupuesto, puja) se dice como hipotesis y se mide en la vuelta siguiente; nunca como afirmacion. - Saber si la cuenta tiene borrador: `ads_get_ad_entities` con `object_state=draft`; si responde "being gradually rolled out", NO tiene.


## Qué pasó
Se le dijo a Lautaro que por la API no habia borradores; el conector tenia "DRAFT MODE"
habilitado y creaba borradores reales.

Recurrencia 2026-10-17: (a) se afirmo que subir una CBO ~20 % no la iba a hacer gastar mas
porque gastaba la mitad de su presupuesto; gasto mas del doble que el dia anterior. (b) El modo
borrador no es por conector sino por cuenta: en una cuenta el update queda en borrador y se
publica sin pausar; en otras (sin borrador) cada `ads_update_entity` de puja o presupuesto PAUSO
el conjunto o la campana (`status_forced_to_paused: true`). La descripcion de la herramienta lo
dice; se vio recien en la respuesta del primer cambio.

Recurrencia 2026-10-18: (a) `ads_activate_entity` rechazo `entity_type:"adset"` con VALIDATION:
para ACTIVAR el tipo es `ad_set`/`ad`/`campaign` (guion bajo), al reves de `ads_get_ad_entities`,
que LEE con `adset`; se perdio una tanda de 14 llamadas. (b) En cuenta CON borrador, activar SOLO
la campana devolvio `status: PUBLISHING` y publico el arbol entero (campana + 7 conjuntos + 35
anuncios) a ACTIVE de una. En cuenta SIN borrador activar la campana NO cascadea: hubo que activar
campana + cada conjunto + cada anuncio (los hijos nacen PAUSED).

Recurrencia 2026-10-18 (cuenta CON borrador): se publico con `entity_id` = un conjunto y
`object_ids` = los objetos buenos, creyendo que `object_ids` limitaba lo publicado. Meta publico
ademas 4 anuncios ROTOS (error de WhatsApp) que colgaban de ese conjunto en el borrador: salieron
ACTIVE y entraron a revision, convirtiendo la 1-1-1 en 1-1-5. La verificacion miro solo los ids
mandados (proxy) y no los vio; aparecieron al listar la campana entera.

Recurrencia 2026-10-18 (UTM por el ADMINISTRADOR): editando 45 anuncios seleccionados por ID, al
apretar "Publicar" de la barra el dialogo "Revisar borradores" mostro "47 de 51": ademas de los
45 traia TILDADOS dos borradores NUEVOS de otro chat en la misma campana (una prueba de WhatsApp
ajena). Se evito recorriendo la lista entera (Meta la dibuja de a 13 filas) y destildando todo lo
que no era "ACTUALIZADO" propio.

Recurrencia 2026-10-18 (conector): se mando `{"status":"ARCHIVED"}` a 4 anuncios rotos sin
releer su estado; ya estaban DELETED y, como ARCHIVED no es una pausa, el cambio quedo en el
BORRADOR (`is_draft: true`, error 3858760): 4 borradores basura mas.

## Por qué pasó
Se respondio antes de cargar y leer la descripcion de la herramienta.

## Cómo evitar
Cargar el esquema de la herramienta (ToolSearch) y leer su descripcion antes de decir que algo no
se puede; marcar la procedencia.
- Lo que Meta va a hacer con un cambio (presupuesto, puja) se dice como hipotesis y se mide en la
  vuelta siguiente; nunca como afirmacion.
- Saber si la cuenta tiene borrador: `ads_get_ad_entities` con `object_state=draft`; si responde
  "being gradually rolled out", NO tiene. Ahi cada update pausa: reactivar enseguida con
  `ads_activate_entity` y verificar `bid_amount`/`daily_budget` y ACTIVE en vivo. De a uno o dos,
  nunca en tanda: pausar y reactivar mucho de golpe es lo que mira el sistema de riesgo de Meta.
- Con borrador: `object_ids` NO acota lo publicado: se publica el subarbol del `entity_id` con TODO
  lo que tenga en el borrador, rotos incluidos. Antes de publicar, descartar los borradores rotos
  (el conector no borra borradores) o apuntar `entity_id` a un objeto sin hijos rotos; los
  anuncios que fallen se crean en un conjunto aparte, nunca junto a los buenos.
- Con borrador, SOLO `{"status":"PAUSED"}` va directo a vivo; ARCHIVED, DELETED o cualquier otro
  cambio queda en el borrador. Releer el estado en vivo justo antes de escribir. Limpiezas masivas
  las hace una persona en el Administrador con filtro + seleccionar todo.
- Despues de publicar, listar TODOS los anuncios de la campana en vivo (no solo los ids que
  mandaste) y contar uno por conjunto.
- En el Administrador pasa lo mismo: "Publicar" puede traer tildados borradores NUEVOS ajenos de
  la misma campana. Antes de apretar el Publicar del dialogo: el contador "N de M" tiene que dar
  tus N exactos; recorrer la lista entera y destildar todo lo que no sea tuyo.
- Tipos segun la herramienta: `ads_activate_entity` y `ads_update_entity` usan `ad_set`, `ad`,
  `campaign`; `ads_get_ad_entities` LEE con `adset`. No mezclarlos.
- Activar un arbol: en cuenta CON borrador alcanza con activar la campana (`status: PUBLISHING`
  es asincrono, NO confirma nada: verificar en `object_state=live`). En cuenta SIN borrador,
  activar campana + cada conjunto + cada anuncio y verificar `effective_status` ACTIVE en vivo.

## Señal de detección
Estás por decir "por la API / el conector no se puede X", o qué va a pasar con un cambio →
detente: leé la descripción de la herramienta y marcalo como hipótesis.
Estás por editar puja o presupuesto por el MCP → fijate si la cuenta tiene borrador; si no, el
update pausa y hay que reactivar y verificar uno por uno.
Estás por activar objetos por el MCP → el tipo es `ad_set`/`ad`/`campaign`; con borrador activá
solo la campaña, sin borrador activá cada hijo; verificá en vivo.
Estás por publicar un borrador con anuncios rotos → `object_ids` no los deja afuera; después
listá la campaña entera, no tus ids.
Estás por apretar Publicar en el Administrador → el contador "N de M" tiene que ser exactamente
lo tuyo; destildá los borradores NUEVOS ajenos.
Estás por archivar o eliminar por el MCP en una cuenta con borrador → solo PAUSED va a vivo.

Recurrencia 2026-10-24 (TESTEOS FRANCIA): editar bid_amount de un conjunto activo devolvio status_forced_to_paused=true; se reactivo con ads_activate_entity y se leyo el bid de vuelta (14 USD). Tambien: el filtro omni_purchase GREATER_THAN de ads_get_ad_entities no filtro (devolvio todo): ordenar y leer a mano. En cuentas con borrador, editar presupuesto de un conjunto vivo queda staged: publicarlo con ads_activate_entity object_ids=[id], publish_as_active=false.
