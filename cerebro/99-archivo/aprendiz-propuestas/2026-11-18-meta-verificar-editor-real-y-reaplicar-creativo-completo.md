# Propuesta 2026-11-18: UPDATE de 2026-11-17-meta-anuncios-simples-nunca-flexibles

Accion: UPDATE (no duplicar; 5a vez de la misma causa = checklist dentro de meta-armador, sin agente nuevo).

## Senal
Franco ve en el Administrador anuncios flexibles, sin link/destino o sin perfil de Instagram, aunque el readback de la API dijo OK.

## Causa raiz
Se aprobo leyendo solo la API; la verdad es el editor real (verificar-borrador-meta.py) y se hicieron updates sueltos y contradictorios sobre el mismo anuncio.

## Lineas a AGREGAR a la leccion (seccion "Arreglo verificado", despues de la linea 37)
- Update de video_data SIEMPRE con image_url: omitirlo da error 1443226. Reaplicar el creativo inline COMPLETO, nunca parcial.
- Elegir "Usar pagina de Facebook" como cuenta IG reactiva Tienda: despues de elegirlo, verificar que Tienda siga apagada.
- Perfil IG por anuncio: correr `meta-ui/usar-pagina-ig.js` y luego verificar-borrador-meta.py.
- No encadenar updates contradictorios en un anuncio: 1 creativo inline completo, luego verificar; si falla, rehacer completo.
- Ejemplo (Fegato IT, 3 anuncios): arreglado con ese orden, verificador OK en los 3.

## Linea de INDEX (reemplaza la linea 87)
- **Creas o apruebas anuncio Meta** -> patron fijo Advantage+ OFF; creativo completo con image_url; usar-pagina-ig.js; verificar-borrador-meta.py OK en TODOS antes de "listo"; readback solo no aprueba. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Linea de checklist (<=220)
2026-11-18 meta-armador: Tras crear o editar anuncios, reaplica el creativo completo (con image_url), fija el perfil IG y corre verificar-borrador-meta.py hasta OK en todos; la API sola no aprueba. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Parche exacto
- meta-armador, seccion de verificacion final: agregar paso "correr verificar-borrador-meta.py <ad_ids>; sin OK en cada uno no se entrega".
- meta-armador, seccion de updates: "un update de video_data lleva image_url y el creativo inline completo; prohibido updates parciales".
- meta-auditor: exigir salida OK del verificador como evidencia, no el readback.
