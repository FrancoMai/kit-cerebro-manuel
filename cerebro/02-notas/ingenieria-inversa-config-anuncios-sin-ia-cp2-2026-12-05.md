---
type: nota
created: 2026-12-05
tags: [meta-ads]
status: vigente
moc: moc-meta-ads
source: "yo, sesion 2026-12-05"
---
# Ingenieria inversa: config de anuncios sin IA y rehacer CP CEREBRO 2 (2026-12-05)

## Punto clave
Lo que funciono: anuncio DE CERO por MCP ads_create_ad inline (video del post bajado con token de pagina -> act/advideos), solo inline_comment OPT_IN; "Generacion de texto" tolerada. Rehacer lo vivo = solo anuncios en el mismo conjunto, a las 00:00 AR. Se llego tarde por probar variantes sin medir en la UI y por suposiciones sobre reglas.

## Camino real (resumido)
1. Pedido: todo apagado salvo Comentarios relevantes + Mejorar CTA, post ID vs de cero.
2. Post ID por nuestra API -> "Lo mas destacado del sitio web" prendido (lo vio Franco). Post ID por MCP -> error 3858720. => post ID descartado.
3. De cero por MCP inline -> todo apagado, pero Meta cambia enhance_cta por standard_enhancements. 4+ variantes (metodo de noviembre, update despues de publicar, ads_create_creative) fallaron.
4. Error mio: dije que la regla prohibia navegador; Franco corrigio. Chrome no cargo. Franco prohibio Chrome para esto y sacrifico Mejorar CTA.
5. Franco acepto "Generacion de texto" prendida -> config cerrada.
6. Rehacer 9 campanas: 4 agentes en paralelo, mismo conjunto/nombre, viejos DELETED. 30/30 activos, 0 rechazos, 0 borradores.
7. Se rehizo a las ~14 hs: Meta comprimio el presupuesto del dia (~150 USD en pocas horas). Franco: hacerlo a las 00:00.

## Errores y como evitarlos
- Probar variantes de API sin verificar en la UI: tras 2 variantes iguales, pedir 1 mirada de Franco o leer en draft (object_state=draft muestra website_media_spec) antes de seguir.
- Citar una regla de memoria sin leerla (navegador): leer el texto antes de decir "la regla prohibe".
- Plantilla de agente con "__CAMPANAS__" sin reemplazar: armar el prompt completo antes de lanzar (1 agente perdio una vuelta).
- Rehacer a mitad del dia: programar el cambio a 00:00 AR (propuesta del aprendiz).
- Scratchpad compartido entre agentes: cada agente usa su subcarpeta propia.
- Limite de API (error 17) con 4 agentes: para ~30 anuncios alcanzan 3 agentes, o verificar por el MCP.

## Mejoras de velocidad y tokens
- Ir directo a la receta vigente: [[feedback-mejoras-ia-receta-ui-y-tienda]] (memoria) y el molde aprobado.
- Rehacer lo vivo: script que tome un anuncio viejo y arme el inline del molde (falta: hoy lo hizo cada agente a mano).
- Chat largo: pasar a chat nuevo despues de cerrar la config (este llego a ~175k).

## Estado de cierre (verificado 2026-12-05)
- 10 campanas CP CEREBRO 2 con 30/30 anuncios ACTIVE (Graph), 0 borradores (vigia).
- Psihologia apagada por Franco, no tocada. Campanas viejas pausadas: no tocadas.
- Mejorar CTA apagada (sacrificada). "Lo mas destacado" en los 29 nuevos: sin ver en la UI (la API no lo lee); el mismo metodo lo dejo apagado en Italia BIDCAP.
