---
type: leccion
created: 2026-10-12
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-12, recurrencias hasta 2026-10-18), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 3
validada: 2026-10-18
moc: moc-meta-ads
---

> Reemplazada por [[payload-dorado-anuncio-meta]] (nota unica) y [[2026-11-17-meta-anuncios-simples-nunca-flexibles]] (leccion viva) el 2026-11-18. Contenido absorbido.


# Instagram sin cuenta propia: el conector no lo resuelve

## Qué pasó
Lautaro quiere que, sin cuenta de Instagram, los anuncios usen la pagina de Facebook en
Instagram. Hay cuentas sin cuentas de IG (ads_get_ig_accounts vacio) y el conector no acepta
instagram_actor_id.

2026-10-18 (cuenta con pagina creada ese dia): se intento marcar "Usar pagina de Facebook"
desde Chrome con la extension de Claude en la edicion multiple de 10 anuncios. Meta mostro
"Funcionamiento incorrecto de la extension", el campo volvio a "Selecciona una cuenta de
Instagram" y el borrador quedo con el error "No puedes usar imagenes verticales en anuncios
instream" en los 10. Se descarto. En la misma cuenta habia un borrador ajeno.

2026-10-18 (otra cuenta): un chat le dijo a Lautaro que un anuncio de IMAGEN recien aprobado no
tenia Instagram porque effective_instagram_media_id seguia vacio a los 25 min, y le paso el paso
manual. Abierto el editor con Playwright, el campo Perfil de Instagram ya decia "Usar pagina de
Facebook", sin cambios pendientes, y ads_get_ad_preview mostraba Feed, Stories y Reels de IG: no
habia nada que marcar. Ademas el mismo chat dejo 6 borradores rotos (error de WhatsApp) "para que
descartes": Lautaro publico 4 y quedaron 4 anuncios repetidos dentro de un conjunto de test
1-1-1. Se borraron con su orden.

## Por qué pasó
El creativo del conector solo admite instagram_user_id; segun su descripcion, sin identidad IG el
anuncio no entrega en Instagram. Meta igual genera effective_instagram_media_id solo, unos 2
minutos despues de activar, cuando la pagina ya tiene identidad en Instagram. Con una pagina
nueva no aparecio al activar. La extension de Chrome hace fallar ese selector en el
Administrador. El campo de la API es un indicio, no el artefacto: en un anuncio de imagen puede
faltar con la identidad ya puesta (causa sin verificar; quizas aparece al empezar a entregar). Un
borrador que el agente deja "para el dueno" termina publicado tal cual.

## Cómo evitar
- Despues de activar, releer effective_instagram_media_id: si Meta ya lo genero, listo.
- Si falta, no insistir con Chrome + extension: lo marca quien tenga la cuenta (edicion multiple
  -> Identidad -> Instagram -> Usar pagina de Facebook) o Playwright sin extension con sesion de
  Facebook. Si al publicar sale el error de instream: quitar in-stream de Facebook en las
  ubicaciones del conjunto.
- Antes de mandar a alguien a marcarlo: abri el editor del anuncio (Identidad) con Playwright, o
  ads_get_ad_preview con INSTAGRAM_STANDARD. Si ya dice "Usar pagina de Facebook" y la vista
  previa de IG sale, no hay nada que marcar: releer el campo cuando entregue.
- Un borrador roto propio se descarta con "Descartar borrador" DENTRO del editor, con solo esos
  anuncios seleccionados. El "Descartar borradores" de arriba se lleva tambien los borradores
  ajenos de la cuenta. Descartalo en la misma sesion: no se lo dejes a otro.

## Señal de detección
Estás por entregar una campaña de una oferta sin Instagram, o por tocar "Usar página de Facebook"
desde Chrome → activá y releé effective_instagram_media_id; si falta, mirá Identidad en el editor
o la vista previa de IG antes de avisar, y nunca lo fuerces con la extensión. Estás por cerrar
dejando borradores rotos → descartalos vos.
