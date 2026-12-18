PROPUESTA aprendiz 2026-11-10. Accion: UPDATE de 04-lecciones/2026-11-10-meta-ads-checklist-fijo-de-anuncio-fecha-identidad-destino-copy.md (no leccion nueva). Recurrencia: 2da vez en el dia que el checklist de anuncio sale incompleto tras "listo" (1ra: borrador sin copy/fecha/destino). Aun no es 3 strikes: la causa raiz va como checklist dentro de meta-armador/meta-auditor (ya aplicado), no agente nuevo.

SENAL: anuncio publicado/vivo y se dice "listo" habiendo verificado solo borrador y estado; o Meta rechaza un anuncio (ej. error 2446603 "Invalid Image In Ad").

CAUSA RAIZ: se verifico un proxy (borrador vacio + estado) en vez del artefacto; el conector no lee degrees_of_freedom_spec, solo el eco de ads_update_entity, y las mejoras de IA se perdieron al publicar.

## Parche a la leccion (UPDATE)
1. Frontmatter: agregar al source "; correccion 2 (publicacion de 5 anuncios, mejoras de IA)".
2. En "Causa raiz" agregar: "Dar por listo mirando solo borrador y estado: el conector no expone degrees_of_freedom_spec en lectura; el eco de ads_update_entity es la unica prueba."
3. Reemplazar regla 6 por: "Descripcion: 1 sola entrada en asset_feed_spec.descriptions (Franco 2026-11-10, reemplaza las 3)."
4. Reemplazar regla 8 por: "IA de Meta: SOLO enhance_cta e inline_comment OPT_IN; el resto OPT_OUT. Van SIEMPRE y se verifican DESPUES de publicar."
5. Agregar seccion "## Post-publicacion y rechazos":
   - Al publicar, la IA puede resetearse: por CADA anuncio vivo reenviar el creativo completo con ads_update_entity (con degrees_of_freedom_spec) + ads_activate_entity; leer el eco y confirmar enhance_cta/inline_comment OPT_IN y el resto OPT_OUT; verificar borrador vacio y estado vivo ACTIVE/IN_PROCESS.
   - Si Meta rechaza un anuncio: avisar a Franco, diagnosticar la causa, corregir, republicar y verificar que quede vivo. No dejarlo rechazado ni en pendiente.
   - Nunca retipear un image_url/video_url largo (causo 2446603 "Invalid Image In Ad"): copiarlo del archivo payload.

## Linea INDEX (reemplaza la linea 68, misma leccion)
- **Armas, publicas o revisas anuncios de Meta, el conector rechaza uno, o estas por decir "listo" o "el conector no puede"** -> [[2026-11-10-meta-ads-checklist-fijo-de-anuncio-fecha-identidad-destino-copy]]: checklist de cada anuncio (inicio, destino, copy, 1 descripcion, CTA, IA enhance_cta+inline_comment). Tras publicar reenviar creativo + activar y verificar el eco; si Meta rechaza: avisar, diagnosticar, corregir, republicar; copiar URLs del payload, nunca retipear.

## Linea de checklist (<=220 caracteres, sin oferta)
2026-11-10 | meta-armador/auditor | Tras publicar, reenvia creativo con las 2 mejoras de IA por anuncio y verifica el eco; si Meta rechaza, avisa, corrige y republica; URLs desde payload. [[2026-11-10-meta-ads-checklist-fijo-de-anuncio-fecha-identidad-destino-copy]]

## Parches a agentes
Ya aplicados por el orquestador (meta-armador.md, meta-auditor.md compuerta 13, reglas-armado-campanas-meta.md). Sin parche adicional.

## Registro de pruebas Meta
No aplica (no es prueba de embudo).

APRENDIZAJE: Un "listo" en Meta se verifica por el artefacto que Meta guarda, no por borrador o estado; si el conector no lee un campo, el eco del update post-publicacion es la prueba, y un rechazo se diagnostica y republica hasta quedar vivo.
