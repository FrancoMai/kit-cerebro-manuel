# Propuesta aprendiz 2026-11-18: ficha maestra con verificador por artefacto vivo (ADD + UPDATE linea 77)

Accion: ADD leccion nueva + UPDATE de la linea 77 del INDEX (anuncio Meta) con una frase. Grep en INDEX/checklist: hay checklist fijo de anuncio (2026-11-10) y verificar-borrador-meta (propuesta 2026-11-17), pero nada que obligue a verificar lo VIVO ni todos los campos de la ficha.
Recurrencia: SI. Anuncios sin texto/CTA ya fueron corregidos el 2026-11-10 y 2026-11-17 (borrar y rehacer). 3 strikes = causa raiz + compuerta dentro de verificar-ficha.py y meta-auditor, NO agente nuevo.

## Senal de deteccion
Franco abre el Administrador y ve anuncios sin texto principal y sin boton "Ver detalles". O: un auditor dice APROBAR y lo publicado no coincide con la ficha.

## Causa raiz (1 frase)
El verificador solo compara promesa y plazo en archivos locales; nada lee la pieza VIVA (libro, landing, video, anuncio en Meta) contra todos los campos bloqueados de la ficha, y el template de ficha ni trae las claves que el script exige.

## Leccion (archivo: 04-lecciones/2026-11-18-ficha-maestra-verificar-cada-pieza-viva-todos-los-campos.md)
```
---
type: leccion
created: 2026-11-18
tags: [meta-ads, ofertas, cerebro-ia]
status: activa
moc: moc-meta-ads
source: "Franco, correccion 2026-11-18"
---
# Ficha maestra: cada pieza viva se verifica contra TODOS los campos bloqueados
## Punto clave
Un "APROBAR" que mira solo promesa y plazo en archivos locales no prueba que lo publicado este bien. Cada pieza (libro, landing, video, anuncio en Meta) se lee en su lugar VIVO y se compara contra todos los campos de la ficha.
## Que paso
Franco vio en Meta anuncios sin texto principal y sin boton Ver detalles. verificar-ficha.py no comparaba garantia, precio, tachado, paginas ni 3 bumps; no miraba el ebook, el audio/subtitulos del video, ni Impultienda y Meta vivos. El template de ficha no traia las claves landing y anuncios_copy.
## Accion
1. Template ficha-maestra: incluir TODAS las claves que el script lee.
2. verificar-ficha.py: por pieza viva, comparar promesa, nombre, plazo, garantia, precio, tachado, paginas, 3 bumps. Libro: texto del PDF. Video: transcripcion de audio y subtitulos. Landing/tienda: Impultienda en vivo. Anuncio: ads_get_ad_entities (texto principal, titulo, descripcion, CTA Ver detalles, url_tags).
3. Campo que no se pudo leer = SIN VERIFICAR = no se publica ni se dice "listo".
4. Correr el script sobre lo vivo despues de publicar; Meta-auditor exige su salida OK.
```

## Linea de INDEX (UPDATE linea 77, agregar al final)
... Antes de decir "anuncio listo": `verificar-ficha.py` sobre lo VIVO (texto principal, titulo, CTA Ver detalles, url_tags, y precio/garantia/bumps contra la ficha); campo no leido = SIN VERIFICAR. [[2026-11-18-ficha-maestra-verificar-cada-pieza-viva-todos-los-campos]]

## Linea de checklist (<=220 caracteres)
2026-11-18, meta-armador/meta-auditor: Despues de publicar, corre verificar-ficha.py sobre lo VIVO (libro, landing, video, anuncio) con todos los campos de la ficha; campo sin leer = SIN VERIFICAR, no se aprueba. [[2026-11-18-ficha-maestra-verificar-cada-pieza-viva-todos-los-campos]]

## Parches exactos (los aplica el orquestador, no yo)
- `_plantillas/ficha-maestra.md`: agregar las claves `landing` y `anuncios_copy` (y las de garantia, precio, tachado, paginas, bumps) que el script exige.
- `~/herramientas/verificar-ficha.py`: ampliar a los campos y piezas vivas del punto 2 de la leccion.
- Agente meta-armador, paso final tras cada ads_create_ad / publicacion: correr el script vivo.
- Agente meta-auditor, seccion de veredicto: sin salida OK del script sobre lo vivo = CORREGIR (regla 67: vuelve al armador).
