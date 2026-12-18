---
type: nota
created: 2026-12-02
tags: [meta-ads, productos-digitales]
status: activa
moc: moc-meta-ads
source: "sesion 2026-12-02, orden de Franco: clona S/O de Japon en Suiza + Austria en 5 idiomas"
---

# Ingenieria inversa: campana multi-idioma Suiza + Austria S/O (2026-12-02)

## Punto clave
Para llevar una oferta a un pais nuevo en varios idiomas NO hay que clonar tiendas. Se reusan las tiendas que ya existen (se agrega el pais en Markets) y se arma 1 campana CBO con 1 conjunto por idioma, cada conjunto con los anuncios de su tienda.
Casi todo el tiempo perdido vino de 3 cosas: el creativo inline que da error 1885183, las mejoras de IA que se corrigieron despues de crear y nombres sin "PS - ".

## Resultado (verificado en vivo 2026-12-02 22:40)
- Campana <ID>, CBO 15 USD/dia, sin catalogo. Arranca el 2026-12-03 a las 00:00 AR. Es ACTIVE.
- 5 conjuntos (DE, HU, PT, CZ, RS), todos solo CH + AT, con 4 anuncios cada uno. Los 20 anuncios estan ACTIVE y tienen UTM.
- El link de cada anuncio lleva a la tienda de su idioma (leido con el token de la pagina):
  - DE: verborgeneweisheit
  - HU: rejtettbolcsesseg
  - PT: sabedoria-oculta-pt
  - CZ: skryta-moudrost
  - RS: skrivena-mudrost
- Impultienda:
  - DE: +35% (precio y tachado), con mercados AT y CH (22 CHF).
  - RS: mercados CH (16 CHF) y AT (EUR).
  - TWINT no aparece en ninguna tienda (Stripe US/Whop no lo ofrece). Con tarjeta se puede pagar.
- Sin verificar: borradores = 0. Graph no los muestra y el conector de Meta no esta habilitado en CP CEREBRO.

## Errores y su arreglo (para no repetirlos)
1. **Creativo inline: error 1885183 (app en modo desarrollo).**
   - La via que anda: subir el video a la pagina con published=false y unpublished_content_type=ADS_POST, usando el token de la pagina.
   - Despues: POST de call_to_action al video y crear el creativo con object_story_id.
   - Proxima vez se va directo por esa via, sin probar inline.
2. **Mejoras de IA corregidas despues.** Los creativos salieron sin el bloque de opt-out completo y hubo que rehacer los 20 creativos y cambiarlos en cada anuncio.
   - Quedaron 20 creativos viejos que no se pueden borrar (error 1487235, porque ya se usaron). No hacen dano.
   - Proxima vez: el bloque completo desde el primer creativo, que es el de payload-dorado-anuncio-meta:
     - contextual_multi_ads OPT_OUT
     - destination_screenshot_spec OPT_OUT
     - format_transformation_spec con data_source none
     - degrees_of_freedom solo enhance_cta + inline_comment
3. **Nombres sin "PS - ".** Los 4 anuncios de HU se copiaron con el nombre original y meta-auditor dio CORREGIR. Al renombrarlos volvieron a revision.
   - Proxima vez: normalizar el prefijo al crear, nunca despues de publicar.
4. **Anuncio PT duplicado.** Se reintento una creacion que ya habia salido.
   - Proxima vez: antes de reintentar, listar los anuncios del conjunto y contarlos (regla 65).
5. **Idioma portugues.** Se pidio el locale 1005 ("todos") y Meta lo guardo como 16 + 31 (Brasil + Portugal). Es equivalente y esta bien.
   - Codigos que se usaron: aleman 5, hungaro 30, checo 2, serbio 42.
6. **Limite de pedidos de Graph.** meta_ads.py frena con pausas largas (codigo 17 y la pausa preventiva arriba de ~84%).
   - Proxima vez: un solo script por tanda, leer con fields anidados (ads{creative{...}}) y no hacer un GET por anuncio.

## Como verificar links que Graph no deja leer
Con el token de usuario, leer el post del anuncio da el error #10 (pages_read_engagement). Lo que anda:
1. Pedir el token de la pagina con GET /<ID>?fields=access_token.
2. Con ese token, leer GET /<effective_object_story_id>?fields=call_to_action,attachments{target}.

Asi se cierra "link correcto por tienda" sin abrir el Administrador.

## Receta rapida (multi-idioma en un pais nuevo)
1. Markets en cada tienda que ya existe: agregar el pais con precio redondo y no tocar los paises que ya estaban.
2. Revisar los medios de pago del pais en el Chrome de trabajo, con checkout?country=XX.
3. Crear 1 campana CBO de 15 USD, sacarle el catalogo y poner inicio manana a las 00:00 AR.
4. Crear 1 conjunto por idioma:
   - pais nuevo solamente
   - locale del idioma
   - pixel de la tienda
5. Copiar los anuncios vivos de cada tienda:
   - object_story_spec o ADS_POST
   - url_tags
   - prefijo PS -
   - bloque de opt-out de IA completo
6. Cerrar:
   - contar los anuncios
   - correr blindaje/chequeo vivo
   - links con el token de la pagina
   - correr meta-auditor y meta-vigia
   - anotar en registro-pruebas-meta-ads con revision a 4 dias

Relacionadas: [[regla-ampliacion-de-idioma]] [[payload-dorado-anuncio-meta]] [[reglas-armado-campanas-meta]] [[registro-pruebas-meta-ads]]
