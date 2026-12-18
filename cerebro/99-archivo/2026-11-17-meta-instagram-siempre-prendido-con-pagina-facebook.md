---
type: leccion
created: 2026-11-17
tags: [meta-ads]
status: activa
moc: "[[moc-meta-ads]]"
source: "yo, sesion 2026-11-17"
---

> Reemplazada por [[payload-dorado-anuncio-meta]] (nota unica) y [[2026-11-17-meta-anuncios-simples-nunca-flexibles]] (leccion viva) el 2026-11-18. Contenido absorbido.

# Meta: Instagram SIEMPRE prendido, con la pagina de Facebook como identidad

## Punto clave
"No usamos Instagram" quiere decir "no usamos una CUENTA de Instagram". La ubicacion Instagram queda PRENDIDA en todo conjunto y el anuncio sale en Instagram con la pagina de Facebook Good Living Today. Prohibido mandar publisher_platforms o *_positions (ubicaciones automaticas), ni instagram_user_id.

Error (2026-11-17): se leyo "el Instagram no va" como "sin ubicacion Instagram" y se dejo publisher_platforms=["facebook"] en un conjunto; se escribio una leccion, checklists, un mensaje de hook y una excepcion del verificador que ocultaban el aviso "no se entregara en 1 ubicacion" (= Instagram apagado). Franco lo detecto: causa perdida de entrega en Instagram.

Accion: (1) nunca restringir ubicaciones; el hook-armado-meta niega ad_set con publisher_platforms sin instagram. (2) verificar-borrador-meta falla ante cualquier "no se entregara". (3) Ante una frase ambigua de Franco, se elige la lectura que no apaga nada y no se amplia a cambios de ubicacion. (4) Si una memoria nueva choca con AGENTS.md regla 18, se verifica antes de obedecer.

Reemplaza a [[2026-11-17-meta-anuncios-solo-pagina-facebook-ig-nunca-falla]]. Relacionada: [[2026-10-12-meta-ads-instagram-sin-cuenta]].

Actualizacion 2026-11-18 (Fegato IT): en el editor, elegir IG = "Usar pagina de Facebook" vuelve a prender Tienda (destino WEBSITE_AND_SHOP). Despues de elegirlo: reapagar Tienda en Editar > Destinos personalizados y verificar por API shop OPT_OUT, link, copys y 3 anuncios. El aviso "no se entregara en 1 ubicacion" solo es falla si nombra Instagram; si nombra Columna derecha de Facebook es advertencia menor (verificado en vivo en el editor; que sea inocua no esta probado por entrega real).
