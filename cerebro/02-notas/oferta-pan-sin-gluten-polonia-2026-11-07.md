---
type: nota
created: 2026-11-07
tags: [ofertas, productos-digitales, meta-ads]
status: activa
source: "yo, sesion 2026-11-07 (Franco dio el link de una oferta de la Biblioteca de Anuncios y ordeno modelarla y elegir mercado entre Polonia, Turquia y Golfo)"
moc: "[[moc-productos-digitales]]"
aliases: ["Oferta pan sin gluten Polonia", "Chleby bez glutenu"]
---

# Oferta: panes sin gluten, sin lacteos y sin azucar, Polonia (2026-11-07)

## Punto clave
Oferta modelada de un recetario de panes que vende por click-to-WhatsApp (~830 anuncios activos, menos de 1 semana, SIN landing). Mercado elegido: Polonia. Todo armado: tienda, landing, libro, bonos, upsells, embudo, 5 videos y campana en borrador. Nada activo ni gastado. Faltan: excepcion del destino en el hook de Meta, presupuesto de Franco y la orden "lanza".

## Modelo y mercado
- Se modelo estructura, promesa y orden de anuncios; textos, imagenes y libro son propios (no copia literal). Franco priorizo "lo mas identico posible" sobre D1 de [[decisiones-oferta-franco-2026-10-29]].
- Polonia vs Turquia vs Golfo (Biblioteca, busqueda por frase): PL ~1.200 anuncios "bez glutenu" casi todos negocios locales, sin recetario digital; TR ~1.470 locales y afiliados; Golfo 10 anuncios sin infoproductos. Polonia ya tenia pixel Comida, Stripe/BLIK y voz polaca. Limite: la Biblioteca no da volumen de demanda; lo confirma el test de 48 h (D15).

## Oferta
- Promesa (igual en landing, portada y anuncios, D7): la de la portada, "Chleby bez Glutenu, Nabialu i Cukru - 50 prostych przepisow - 10 minut" (H1 de landing v2 = portada, 2026-11-09). Abierto: la portada dice "10 minut" sin "przygotowania" y guiones 1-2 si lo dicen; guiones 3-5 sin plazo y tarjeta final sin la linea completa (decide Franco). Libro v2: 66 paginas, 50 recetas en polaco, 3 bonos.
- Precios en PLN: front 59, bump 19, upsell "Pelna Piekarnia 130+" 49 (bajado de 210+ por Franco, el archivo tiene ~135 titulos), downsell "Wersja Mini 100" 29, upsell lunchbox 39. Descuento -75% (Franco, 2026-11-09: tachado 236 zl sobre el front 59, ver [[reglas-de-franco-para-agentes]]), sin testimonios, contador de 15 min, sin reembolso (regla 34).
- Recetas: proporciones tomadas de fuentes gratis coincidentes; Franco las horneo y las aprobo.
- Proceso nuevo y fijo: [[procedimiento-producto-principal-apimart-bonos-impultienda]] (libro con APIMart <= 1 USD, gasto real 0,15; bonos y upsells con el generador gratis de Impultienda, portada primero).

## Estado de ejecucion
- Tienda Impultienda propia, Stripe y BLIK, pixel Comida con CAPI, checkout sin telefono, embudo post-compra activo. Sin verificar: precios en zl con IP de Polonia, boton de descarga (sin compra de prueba).
- Anuncios: 5 videos v2, 0 USD. Jurado (consejero): los 5 AJUSTAR (3,07 a 3,42; entra desde 3,6). Falla repetida: suena a "lista de caracteristicas" y a ebook; corregirla pide regenerar voz y la cuota gratis de Gemini quedo en 2 pedidos ese dia. Voz del nombre del producto dudosa; nadie escucho los audios.
- Meta: cuenta francia, pagina Good Living Today sin Instagram (orden de Franco), pixel Comida. Campana y conjunto en borrador con presupuesto PROVISORIO de 20 USD/dia; videos subidos; 0 de 5 anuncios creados porque el hook exige destino /products/ y Impultienda no tiene esa ruta (necesita REGLA-OK pedida por Franco en el turno).

## Pendiente de Franco
Excepcion del destino para Impultienda, presupuesto diario, orden "lanza pan PL", escuchar PS1 y PR1, revision del polaco por un nativo, decidir si se hace una compra de prueba. Datos legales del vendedor: Franco indico que no van en la landing.

## Verificacion 2026-11-07 (antes de lanzar)
- Estado: NO lanzado. Presupuesto 10 USD/dia en la campana borrador. Hook corregido para destinos impultienda.ar.
- Falta: corregir el guion de PS1-PS3 ("za kalcem" -> "zakalcem", "przeciwzakalcowi"), regenerar esas voces, crear los 5 anuncios en Meta, revision de polaco, orden "lanza pan PL".
- Borrador ajeno "Italia S/O - 07/11/26" en cuenta francia: no tocar sin orden de Franco.

## Videos v3 terminados (2026-11-08)
- 5 de 5 en `_staging/oferta-pan-pl/anuncios-finales-v3/`, medidor PASA, 0 USD, nada subido a Meta. Voz corregida ("bez nabialu i bez cukru" en guiones 1-4) y auditada con Whisper local.
- Limites: video 3 dura 25 s (<30 s); libro aparece tarde en 1-3; sonido sin escuchar; jurado no corrido sobre los finales; polaco sin revision nativa.
- Falta: Franco escucha 1 y 4, orden "lanza pan PL"; recien ahi se arman los 5 anuncios en pausa (UTM regla 20). Ya no falta regenerar voz.

## Correccion de tienda (2026-11-08, pedido de Franco; v2 tras rechazo)
- Precios: base USD = zl / 3,93681 (principal 14,99; Pelna 12,45; lunchbox 9,91; pasty 4,83; Mini 7,37). Mercado Polska con 5 precios fijos: 59 / 49 / 39 / 19 / 29 zl. Antes la base decia 59 USD (error).
- Franco RECHAZO la primera version (landing incoherente, estructura equivocada, portadas genericas tipo IA). Rehecho: 5 portadas v3 en un solo estilo (acuarela, mascota espiga-chef, crema/trigo/salvia), subidas y confirmadas; la del principal es la de la landing.
- Landing v2 publicada (8.705 caracteres) con la estructura fija de [[decisiones-landings-franco-2026-10-31]]: promesa, dolores, beneficios, presentacion (unico boton), garantia "Dostep od razu" (sin reembolso), bonos; contador 15 min; sin FAQ ni testimonios.
- Auditores: `.claude/agents/landing-auditor.md` (compuerta 6 estructura fija, 6b estilo unico) y `portada-auditor`.
- Verificado por artefacto: landing 200, 5 portadas 200, sin FAQ/testimonios en el HTML publico. SIN VERIFICAR: precios fijos, productos y upsells por conector (cayo tras cambio de cuenta), IP de Polonia, celular, landing-auditor (fallo por limite de uso). Gasto APIMart de esta tanda: 0,075 USD. Leccion: [[2026-10-31-precio-usd-base-desde-pln-del-mercado]].

## Ebook v2 (2026-11-08)
- Franco rechazo el libro v1 (39 pags, 10 con imagen). Rehecho: 66 pags, 100% ilustradas, aprobado por ebook-auditor (previo + posterior). Hojas de sprites APIMart recortadas por componentes conectados; PDF ~51 MB.
- Entregado solo (orden de Franco): Drive en lector y enlazado como entregable del ebook principal de la tienda Chleby bez Glutenu (link gana sobre el PDF viejo, confirmado por Franco). Falta compra de prueba (OK de Franco). Fuentes en `_staging/oferta-pan-pl/libro/` (construir_v2.py).
- Opcional pendiente: pie con nombre y pagina en portadas y pagina de plan semanal (con OK, centavos de APIMart).

## Anuncio 6: video con clips de TikTok + ebook v2 (2026-11-08)
- `_staging/oferta-pan-pl/anuncio-tiktok/pan-pl-tiktok-1.mp4`: 28,4 s, modo ref25, 16 planos de 0,5 s en el gancho, 7 paginas del ebook v2, cierre con portada v2 y boton verde. Medidor ref25 PASA (1,23 cortes/s, 0% quieto). Generador: `generar_pan.py` (reusable para otros clips).
- Aprendido: ref25 pide >=1,2 cortes/s en TODO el video (no solo el gancho): paginas cortas, b-roll de video antes del cierre y fondo rayado rapido (220 px/s) para no tener segundos quietos.
- NO verificado: sonido, polaco nativo, licencia de clips de TikTok. 0 USD, nada subido a Meta.

## Pixel propio (2026-11-11)
- "Pixel Pan" <ID> con token CAPI en la tienda Pan. Campana nueva pausada <ID> / conjunto <ID> / 5 anuncios en borrador (inicio 2026-11-12 00:00), ver diario 2026-11-11. Falta: verificar eventos de servidor, activar y pausar la vieja <ID> (conector Meta caido al cierre).
