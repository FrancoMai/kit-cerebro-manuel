# Propuesta aprendiz 2026-11-17: anuncio Meta se verifica en la UI real, no en el readback (UPDATE)

- Senal: armador/auditor dice "listo/APROBAR" leyendo solo la respuesta del conector, y Franco en el Administrador ve anuncio flexible, URL del sitio vacia, mejoras IA prendidas (ej. "Revelar detalles con el tiempo") o "Selecciona una cuenta de Instagram".
- Causa raiz: se verifico por proxy (readback de la API, que mostraba degrees_of_freedom_spec correcto) y no por artefacto (pantalla del editor); Meta prende Advantage+ por defecto a nivel anuncio y eso no se apaga solo con el creativo.
- Recurrencia: 4ta vez de la familia "anuncio flexible / sin link / IA de mas" (ver propuesta 2026-11-17-verificar-borrador-meta-por-script). Ya 3 strikes: checklist dentro de meta-armador, meta-auditor y skill lanzar-oferta. No agente nuevo.
- Accion: UPDATE leccion [[2026-11-17-meta-anuncios-simples-nunca-flexibles]] (agregar seccion abajo) + UPDATE linea 87 de 04-lecciones/INDEX.md.

## Seccion a agregar a la leccion
## Arreglo verificado en la UI (2026-11-17, 2da correccion de Franco)
Por anuncio, 3 llamadas SEPARADAS a ads_update_entity (juntas no pegan):
1. {"advantage_plus_creative_defaults":"OFF","advantage_plus_creative_features":["enhance_cta","inline_comment"]} -> UI "Contenido multimedia unico".
2. {"advantage_plus_creative_opt_out_features":["reveal_details_over_time"]}.
3. Creativo inline completo: link en el CTA, url_tags, titulo en idioma del mercado, degrees_of_freedom_spec con enhance_cta + inline_comment OPT_IN y todo lo demas OPT_OUT (reveal_details_over_time, image_animation, video_filtering, description_automation, multi_photo_to_video...) + contextual_multi_ads OPT_OUT.
Antes de armar: ads_get_ig_accounts de la cuenta debe listar el Instagram de la identidad; si no, autorizarlo primero.
Despues: leer la pantalla del editor (ver.js en Chrome de trabajo, grep "Activadas|Instagram|no se entregara"). Readback de API solo = no esta listo.

## Linea INDEX (reemplaza la 87)
- **Creas o apruebas un anuncio en Meta** -> 3 updates separados (advantage_plus defaults OFF; opt-out reveal_details; creativo inline con link, url_tags y todo OPT_OUT salvo enhance_cta/inline_comment), IG listado en ads_get_ig_accounts, y verificar en la pantalla del editor; readback solo no aprueba. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Checklist (2026-11-17, meta-armador / meta-auditor / skill lanzar-oferta)
Apagar Advantage+ del anuncio en 3 updates separados, confirmar IG en ads_get_ig_accounts y aprobar solo tras leer la pantalla del editor (sin flexible, link lleno, IA apagada). [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Parches (no aplicados)
- meta-armador, seccion armado de anuncios: agregar los 3 ads_update_entity en orden y el chequeo previo de ads_get_ig_accounts.
- meta-auditor, seccion veredicto: "APROBAR exige salida de ver.js del editor por anuncio sin 'Activadas' de IA extra, con Instagram elegido y sin 'no se entregara'. Readback de API solo = CORREGIR."
- skill lanzar-oferta, paso subir a Meta: mismo checklist; IG no autorizado en la cuenta se resuelve antes de crear anuncios.

APRENDIZAJE: un anuncio de Meta no esta listo hasta verlo como lo ve el dueno en el editor; la respuesta de la API no prueba lo que muestra la pantalla.
