# Propuesta 2026-11-18: consejo no es orden y clon es literal
Accion: ADD (2 lecciones cortas) + UPDATE parcial de la linea de INDEX sobre landing clonada (2026-10-23-clonar-landing-se-audita-contra-la-original) para extenderla a video, upsells y precios.
Senal: Franco pide sugerencias/opinion y el agente ya construye; o se replica una oferta validada en otro mercado y salen assets regenerados o con reglas nuevas.
Causa raiz: el orquestador de lanzar-oferta leyo "ayudame con eso" como orden y trato un clon como oferta nueva (reglas 10 y 62a).
Recurrencia: reglas 10/12 y 62 ya existian; 2da falla del mismo tipo, vigilar 3er strike (checklist dentro de lanzar-oferta, no agente nuevo).

## Leccion A: 2026-11-18-consejo-no-es-orden-esperar-hacelo.md
Frontmatter: type leccion, created 2026-11-18, tags [meta-ads], status activa, moc moc-meta-ads.
## Punto clave
Un pedido de opinion o sugerencias se responde con recomendacion y se ESPERA un "hacelo" explicito antes de construir o gastar. Caso: pidio sugerencias de pais y se empezaron tienda, libro y videos.
Accion: responder corto con opciones numeradas y parar.

## Leccion B: 2026-11-18-replica-en-otro-mercado-duplica-no-regenera.md
## Punto clave
Replica de oferta validada = duplicar tienda, landing, upsells, precios, anuncios y el mismo video; solo se traducen textos (en pantalla, subtitulos, copy), sobrepuestos al texto original. Nada distinto. Caso: se regenero libro, videos y se aplicaron reglas nuevas (3 bumps, sin testimonios, postcompra HTML) como desvios.
Precision (Franco, 2026-11-18, al lanzar la replica en otro mercado de la oferta Italia): tienda aparte y campana aparte en el mercado nuevo, pero MISMO pixel que la campana original (en el caso: <ID>); la campana se clona literal de la configuracion de la original (conjunto, anuncios, textos, ajustes); mismos videos y solo se traducen los textos en pantalla.
Accion: antes de crear, listar assets del original; todo desvio exige orden de Franco. Replica = tienda y campana propias, pixel compartido, campana clonada literal.

## Lineas de INDEX
[Franco pide sugerencias u opinion] responder y esperar "hacelo" antes de construir o gastar [[2026-11-18-consejo-no-es-orden-esperar-hacelo]]
[Replicas una oferta validada en otro mercado] duplicar video, landing, upsells y precios; solo traducir textos; tienda y campana aparte, mismo pixel, campana clonada literal; no regenerar [[2026-11-18-replica-en-otro-mercado-duplica-no-regenera]]

## Checklist (<=220 caracteres, sin oferta)
- 2026-11-18 | lanzar-oferta | Pedido de opinion o consejo: recomendar y ESPERAR "hacelo" antes de construir o gastar. [[2026-11-18-consejo-no-es-orden-esperar-hacelo]]
- 2026-11-18 | lanzar-oferta | Replica en otro mercado: tienda y campana aparte, mismo pixel, campana clonada literal, mismo video con textos traducidos; sin desvios. [[2026-11-18-replica-en-otro-mercado-duplica-no-regenera]]

## Parche
Agente/skill lanzar-oferta, seccion de inicio: agregar paso "si el pedido es consejo, parar tras recomendar" y "si es replica, ruta clon literal (regla 62a), sin reglas nuevas".
