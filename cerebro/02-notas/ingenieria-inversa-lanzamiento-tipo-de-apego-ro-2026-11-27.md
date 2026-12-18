---
type: nota
created: 2026-11-27
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-26/27 (ingenieria inversa pedida por Franco del lanzamiento modelado Tipo de apego RO, formato QUIZ)"
---

# Ingenieria inversa: lanzamiento modelado Tipo de apego RO, quiz (2026-11-27)

## Punto clave
Salio LANZADA (camp <ID>, 3 de 3 aprobados en 15 min), pero con ~45 agentes y el chat a ~400k tokens.
El 60% del retrabajo vino de 5 causas evitables en el PRIMER prompt: compliance en segunda persona, precios
"deduplicados" a mano, textos agregados que no estaban en la ficha, piezas que nadie tenia asignadas (quiz, pixel,
portadas post-compra) y jurado corrido tarde. Todas se arreglan con lineas fijas en los prompts, no con agentes nuevos.

## Lo que salio bien (se repite)
- Paso M y oferta en 2 agentes; precios con tasa real de S/O (ticket 1,57x) y 5+4+4 a la primera.
- Portada y ebook aprobados con 1 MEJORAR cada uno; ebook 40 pags a 0,40 USD.
- Paralelo B + B2 + D desde la portada; voces adelantadas mientras se hacia el libro.
- Arreglos chicos de texto (sed/python sobre guiones y copys) hechos por el orquestador: 0 agentes.
- Corte de red: retomar el armador con SendMessage funciono sin duplicar nada en Meta.
- Meta: 0 rechazos con copy sin estrellas ni segunda persona.

## Errores y su costo (vueltas extra)
| # | Error | Vueltas | Causa raiz | Regla nueva |
|---|---|---|---|---|
| 1 | Guiones con afirmaciones en 2a persona ("tu lasi telefonul", "tu ceri iertare") | 4 video-auditor + 1 creador | el prompt del creador no lo prohibia; nicho psicologia = atributo personal para Meta | creador: SOLO preguntas o 3a persona sobre el espectador; grep de autochequeo antes del auditor |
| 2 | Jurado corrido recien sobre el render final -> V3 NO ENTRA -> re-render | 1 render + 2 jurados + 2 auditores | se salteo jurado PREVIO sobre guion | jurado sobre guion+tabla en la misma tanda que video-auditor previo |
| 3 | Constructor cambio D2/D3 a 165/122 "para no repetir" el precio del upsell | 1 auditor + 1 constructor + 1 re-auditor | creyo que precios repetidos = falla | 2x1/3x1 "al precio de 1" = EXACTO precio del upsell; nadie deduplica precios fuera de pricing |
| 4 | Armador agrego "🎁 -75% OFF" al titulo y "⭐⭐⭐⭐⭐ 5/5" a la descripcion | 1 meta-auditor + 1 armador + 1 re-auditor | "molde del checklist" pisa la ficha | titulo y descripcion = literal de copy-anuncios.md; estrellas/5/5 = resena inventada, prohibido |
| 5 | Quiz, pixel, Clarity/UTMIFLOW del quiz y portadas post-compra sin dueno | 5 agentes sueltos | landing-constructor no tiene tools de quiz ni Meta; ebook-constructor solo hizo principal | ver "Reparto" abajo |
| 6 | Landing/checkout con "îl primești imediat" y valor de bonos 48/34 vs 79/59 | 1 auditor + 1 constructor | ya estaba en lecciones Ieslea/Tarot pero no en el prompt | copiar el bloque fijo del primer prompt (abajo) |
| 7 | Quiz con "Instrument de reflecție, nu diagnostic" | 1 re-auditor | el investigador lo considero "marco" | "no es diagnostico" = descargo medico, prohibido |
| 8 | Titulo de anuncios y portada del quiz con la promesa a medias | 1 congruencia | se corto en "?" | promesa COMPLETA en titulo de anuncio y pantalla 1 del quiz |
| 9 | Agente escribio el token UTMIFLOW en el campo CAPI | 1 agente para regenerar token | dos tokens en la misma pantalla | UTMIFLOW y CAPI en agentes distintos, nunca en la misma tarea |
| 10 | Tienda creo un bono sola (86adc81b) y el conector no lo desactiva | 1 agente | tienda clasica | al crear la tienda: listar_productos y eliminar por panel lo que no esta en productos.md |
| 11 | APROBAR de landing-auditor no se grabo 2 veces | 1 auditor extra | primera linea con texto despues | prompt de auditor: "Tu PRIMERA linea, exacta y sola: APROBAR <slug>" |
| 12 | video-auditor posterior dio CORREGIR solo por faltar jurado/congruencia | 2 auditores | se lanzo antes que ellos | render -> jurado + congruencia -> recien video-auditor posterior |
| 13 | ebook: tira de 5 pasos en 3:2 ilegible; texto en ingles en imagenes | 1 previo MEJORAR + 4 imagenes | prompt de tiras | 3+2 paneles anchos; "pure pictures only, no captions/labels, papers blank" |
| 14 | Paquetes 2x1/3x1 con tapas superpuestas y recuadro | 1 rehacer | collage con fondos | tapas recortadas sin fondo, crema liso, titulo entero |
| 15 | IDs de postcompra (oferta) confundidos con ids de producto | 1 busqueda | productos.md mezclaba | productos.md con dos columnas: product_id y offer_id |

## Reparto nuevo (quien hace que, desde el arranque)
- landing-constructor: tienda + producto + 5 bumps + productos 4U+4D + landing + checkout + Clarity + UTMIFLOW de la tienda de venta. Primer prompt ya con: ocultar_ayuda_email=true y verificar CSS en vivo, sin "imediat", valor de bonos fijo en mercado = landing, listar y eliminar sobrantes.
- Agente QUIZ (general-purpose, apenas existe la tienda): crea tienda quiz + producto/embudo de relleno por panel (el conector no deja checkout en tienda quiz) + spec + publica + Clarity + UTMIFLOW del quiz. Promesa completa en la pantalla 1. Puntaje por rangos (el quiz solo suma).
- Agente PIXEL (general-purpose): dataset + token CAPI por Chrome + carga en tienda de venta Y quiz. Solo eso.
- ebook-constructor: principal + portadas de U1-U4, D4 (APIMart) + paquetes 2x1/3x1 (Pillow) en el MISMO lote, un solo portada-auditor para todas.
- Orquestador: libros collage de bumps/upsells apenas existen los productos (ya estaba en Ieslea, se cumplio tarde).

## Bloques fijos para copiar en los prompts
- Creador (guion): "Ninguna frase afirma conducta, sensacion o atributo del espectador en 2a persona: solo preguntas ('Ti se intampla...?'), condicional ('Poate...') o 3a persona. Autochequeo: grep de ' tu ', 'ta ', 'te ' fuera de preguntas antes del auditor."
- Armador Meta: "Titulo y descripcion = literal de copy-anuncios.md. Prohibido agregar estrellas, 5/5 o cualquier calificacion." (UPDATE 2026-11-30, Franco: el copy-anuncios.md ya trae emoji + -75% de hoy en titulo y descripcion; literal salvo que viole la plantilla de creador-creativos; el script `chequeo-lanzamiento.py compuertas` manda. [[2026-11-30-regla-sin-script-se-repite-compuerta-mecanica]])
- Pricing/constructores: "Nadie cambia un precio de oferta.md. 2x1/3x1 = precio exacto del upsell."
- Auditores: "Tu PRIMERA linea, exacta y sola: APROBAR <slug> o CORREGIR <slug>."

## Tokens: donde se fue y como bajarlo
- Chat unico de punta a punta: llego a ~400k. Usar 3 chats (oferta+portada / tienda+libro+videos / Meta+cierre), cada uno arranca leyendo solo estado.md.
- Mas caros: landing-constructor 308k, quiz 206k, render 218k, libros collage 238k, armador Meta 242k. Los 5 agentes sueltos del punto 5 sumaron ~800k que se ahorran con el reparto nuevo.
- Re-auditorias angostas (4-6 lineas) costaron 55-95k cada una: bien. Las 10 vueltas de los errores 1-4, 11 y 12 suman ~900k: es el mayor ahorro posible.
- Arreglos de 1-3 frases: hacerlos el orquestador con python/sed (costo ~2k), nunca un agente.

## Relacionado
- [[ingenieria-inversa-lanzamiento-tarot-ro-2026-11-26]]
- [[ingenieria-inversa-lanzamiento-iesle-craciun-ro-2026-11-26]]
- [[payload-dorado-anuncio-meta]]
