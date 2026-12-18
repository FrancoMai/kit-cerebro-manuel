# Propuesta aprendiz 2026-12-04: VERDE de API sobre mejoras IA no prueba lo que muestra el Administrador

Accion: UPDATE (el tema ya existe en meta-armador/auditor/vigia, payload-meta.py, blindaje_meta.py; se corrige, no se agrega regla nueva). Recurrencia: 3ra vez de la causa "mejoras IA prendidas pese al control" (2026-12-02 multianunciante, 2026-12-02 secuencia/destacado, 2026-12-04) = checklist dentro de meta-auditor + chequeo mecanico, no agente nuevo.

## Senal de deteccion
payload-meta.py vivo da VERDE pero en el Administrador > Mejoras figura ACTIVADA "Lo mas destacado del sitio web" o "Coleccion"; creativo con asset_feed_spec.onsite_destinations [{auto_optimization: OPT_IN}].

## Causa raiz
El control lee campos de API sin mapeo validado contra la UI: Meta prende onsite_destinations.auto_optimization solo (la API no acepta OPT_OUT) y eso es lo que el Administrador muestra.

## Leccion (04-lecciones/2026-12-04-meta-verde-api-no-prueba-mejoras-ia-en-la-ui.md)
---
type: leccion
created: 2026-12-04
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Un VERDE de API sobre mejoras IA no prueba lo que muestra el Administrador
## Punto clave
Los campos OPT_OUT del creativo (contextual_multi_ads, destination_screenshot_spec, format_transformation_spec) pueden estar bien y el Administrador igual mostrar "Lo mas destacado del sitio web" y "Coleccion" ACTIVADAS. Meta agrega solo asset_feed_spec.onsite_destinations con auto_optimization OPT_IN y la API no deja ponerlo en OPT_OUT.
## Accion
- onsite_destinations con auto_optimization OPT_IN = ROJO en blindaje y payload-meta vivo; crear el creativo sin onsite_destinations (o quitarlo) y releer.
- Una vez por cuenta publicitaria nueva y ante todo VERDE dudoso: abrir 1 anuncio por campana en el Administrador (Claude in Chrome, SEGURIDAD META) y comparar Mejoras con la API; si difieren, aprender el campo real y sumarlo al chequeo.
- Nunca decirle a Franco "apagado" solo con la API (regla 9).
Ejemplo: cuenta CP CEREBRO 2, 2026-12-04.

## Linea de INDEX (meta-ads)
- payload-meta vivo VERDE pero Administrador muestra Destacado del sitio/Coleccion activados -> onsite_destinations OPT_IN = ROJO; validar 1 anuncio por campana en la UI [[2026-12-04-meta-verde-api-no-prueba-mejoras-ia-en-la-ui]]

## Linea de checklist (meta-auditor, meta-vigia)
- 2026-12-04 | meta-auditor, meta-vigia | Rojo si onsite_destinations trae OPT_IN; VERDE de API no basta: comparar Mejoras de 1 anuncio por campana en la UI [[2026-12-04-meta-verde-api-no-prueba-mejoras-ia-en-la-ui]]

## Moldes a cambiar (propagar-regla.py buscar "destacado del sitio")
1. ~\herramientas\blindaje_meta.py (cabecera ~l.22 + funcion de limpieza): quitar asset_feed_spec.onsite_destinations del creativo antes de crear; si Meta lo devuelve con auto_optimization OPT_IN, frenar con ROJO "onsite_destinations OPT_IN = Lo mas destacado del sitio/Coleccion prendidos (UI)".
2. ~\herramientas\payload-meta.py vivo (~l.97-99, junto a los rojos de format_transformation_spec): agregar `rojos.append(f"{cid}: asset_feed_spec.onsite_destinations auto_optimization OPT_IN (Administrador muestra Destacado del sitio/Coleccion ACTIVADOS)")`; y en el resumen VERDE agregar "VERDE de API; UI sin validar en esta cuenta" hasta que exista marca de validacion por cuenta.
3. ~\cerebro\.claude\agents\meta-armador.md l.101, meta-auditor.md l.95, meta-vigia.md l.41: sumar al final "+ sin asset_feed_spec.onsite_destinations (Meta lo agrega con auto_optimization OPT_IN y eso es lo que el Administrador muestra como Destacado del sitio/Coleccion; la API no acepta OPT_OUT). VERDE de API no basta: 1 anuncio por campana comparado en la UI (Claude in Chrome) antes de decir apagado (2026-12-04)."
4. ~\cerebro\02-notas\ficha-lanzamiento-vigente.md l.34 y payload-dorado-anuncio-meta.md l.109: misma frase corta.
5. ~\herramientas\arreglar-mejoras-ia.py: incluir quitar onsite_destinations (si Meta no deja editar el creativo: creativo nuevo sin el campo; cambio masivo = avisar a Franco antes).
6. CLAUDE.md Vigentes "CAMBIO MASIVO...": tras "se verifican en CADA campana" agregar "(API + onsite_destinations sin OPT_IN; la UI manda si difieren)".
Patron viejo para `propagar-regla.py viejo`: ninguno (se agrega, no reemplaza).

## Pendiente tecnico (no regla)
Probar si crear el creativo sin onsite_destinations evita que Meta lo agregue; si lo agrega igual, la unica via es apagarlo en la UI por Claude in Chrome (pocas acciones) y anotar el resultado.

APRENDIZAJE: un VERDE de API sobre mejoras IA no prueba lo que muestra el Administrador; validar contra la UI una vez por cuenta antes de afirmarlo.
