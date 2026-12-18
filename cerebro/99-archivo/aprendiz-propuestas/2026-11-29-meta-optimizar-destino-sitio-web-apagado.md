# Propuesta aprendiz 2026-11-29: "Optimizar destino del sitio web" siempre apagado

Accion: ADD leccion + UPDATE linea 112 del INDEX (no linea nueva; la 157 ya la menciona solo para idioma). Recurrencia: 2da vez (157 + esta), no 3 strikes.

Senal: armas, clonas o auditas un anuncio Meta y das verde por advantage_plus_creative_enhancements / destination_spec.
Causa raiz: el chequeo mira campos del conector donde "Destinos personalizados > Optimizar destino del sitio web" no aparece (verificar por proxy, regla 9).

## Leccion propuesta: 04-lecciones/2026-11-29-meta-optimizar-destino-sitio-web-siempre-apagado.md
---
type: leccion
created: 2026-11-29
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-29"
---
# Optimizar destino del sitio web: siempre apagado, verificar donde se ve

## Punto clave
Ningun anuncio lleva "Destinos personalizados > Optimizar destino del sitio web". Unicas mejoras IA: inline_comment y enhance_cta. El conector no muestra esa opcion (creativos daban solo inline_comment+enhance_cta y standard_enhancements OPT_IN heredado; opt-out de standard da error 3858504): verde en esos campos no prueba nada.

Caso: varias ofertas quedaron con la opcion prendida aunque el chequeo daba OK.
Accion: al armar, apagarla de forma explicita; al auditar, leerla en el Administrador del anuncio publicado (Chrome de trabajo, regla 69) y en el payload dorado. No visible = SIN VERIFICAR, nunca APROBAR. Ver [[payload-dorado-anuncio-meta]].

## UPDATE linea 112 INDEX (agregar al final)
 Optimizar destino del sitio web SIEMPRE apagado; el conector no lo muestra: verificar en el Administrador. [[2026-11-29-meta-optimizar-destino-sitio-web-siempre-apagado]]

## Linea de checklist (meta-armador, meta-auditor)
- 2026-11-29 | meta-armador, meta-auditor | Apaga "Optimizar destino del sitio web" y verificalo en el Administrador; sin verlo no se aprueba. [[2026-11-29-meta-optimizar-destino-sitio-web-siempre-apagado]]

## Parches (no aplicados)
- meta-auditor, lista unica de 15 / chequeo de mejoras IA: sumar "Optimizar destino del sitio web = apagado, leido en el Administrador; no visible = SIN VERIFICAR".
- meta-armador, paso de mejoras IA: "solo inline_comment + enhance_cta; apagar Optimizar destino del sitio web".
- payload-meta.py: el autochequeo debe imprimir "destino sitio web: verificar en Administrador" (no dar OK por campos API).
- lanzar-oferta y clonar-oferta, paso de verificacion Meta: remitir al chequeo del meta-auditor.
