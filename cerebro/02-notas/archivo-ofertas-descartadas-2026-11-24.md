---
type: nota
created: 2026-11-24
tags: [ofertas, meta-ads, productos-digitales]
status: activa
moc: moc-ofertas
source: "yo, sesion 2026-11-24 (orden de Franco) + datos de Meta leidos ese dia"
---

# Ofertas descartadas y archivadas (Polonia, nov 2026)

## Punto clave
Kuchnia (higado graso), Pan sin gluten y Nuggetsy estan APAGADAS en Meta desde mediados de noviembre.
Se borraron las pruebas de video, clips de TikTok y versiones viejas (~150 GB, regenerables) el 2026-11-24.
Quedan en la PC: videos finales usados, guiones, fichas, landing, portadas, ebook y los documentos rescatados.
Nada se subio a Drive (decision de Franco). Para "mira el video/guion anterior": abrir la carpeta de abajo.

## Resultado en Meta (cuenta francia, gasto total en USD)
| Oferta | Campana | Gasto | Resultado |
|---|---|---|---|
| Kuchnia dla Watroby po 40-tce (59 zl, promesa "45 prostych przepisow - 20 minut") | Kuchnia dla Watroby PL - Ventas | 60,06 | 3 compras; V1 R19 ROAS 1,09; V2 R19 ROAS 0,38 |
| Pan sin gluten (Chleby bez Glutenu, Nabialu i Cukru, 59 zl, "50 recetas - 10 minut") | PAN-PL-PIXELPAN 2026-11-11 + PAN-PL-TEST 2026-11-07 | 60,19 + 10,54 | mejor: anuncio 02 "10 minut" ROAS 4,15 con 6 USD; anuncio 05 ROAS 0,76 con 30 USD |
| Nuggetsy (nuggets de verduras al air fryer) | NUGGETSY-PL-TEST 2026-11-09 | 47,64 | mejor: 05 "decision" ROAS 1,89; 01 "definitivo" ROAS 1,14 |
Aprendizaje: con 1 compra por anuncio no hay muestra; el corte por D33 apago las tres.

## Donde esta cada cosa (todo en _staging)
- Kuchnia: `oferta-higado-graso-pl/` -> ficha-maestra.md, ganchos-virales-2026-11-12.md, voz-cliente.md, landing/, portada/, ebook/, `anuncios-finales-9/` (videos usados PS-1/2/3 r20 + guion-1/2/3.txt + ENTREGA.md).
- Pan: `oferta-pan-pl/` -> ficha-maestra.md, landing/, portadas/, libro/, `anuncios-finales-v4/` (5 videos: zakalec, 10-minut, sklad, tesknota, prawdziwy-chleb, con LEEME.md y guiones-planos/).
- Nuggetsy: `ads-nuggets-pl/` -> guion-anuncios.md, jurado-*.md, compliance-pl.md, competencia-polonia.md, voz-cliente-pl/, producto/, libro-hojas/, `anuncios-finales-5/` (5 videos 01-05 + LEEME.md). Tambien `ebook-muestra-nuggets/`, `of-006-lunchbox-nuggets/`, `nug-fix/`.
- Documentos de lo borrado (guiones, creditos de clips con fuente y likes, json, py): carpeta `docs-rescatados/` dentro de cada oferta, misma estructura que lo borrado.

## Que se borro (regenerable) y por que
Proyectos de render (cada version de video), clips de TikTok bajados, tandas intermedias y versiones viejas de finales (Kuchnia finales 5-8, Pan v3 y subcarpetas de v4, Nuggetsy pipeline, tiktok-casero-v4, mat, video, video-prueba, tanda-final y subcarpetas de finales-5).
Los clips se vuelven a bajar de TikTok: el proceso de armado no reusa clips de otras ofertas (regla 63, cada creativo baja los suyos).
Los programas de render (node_modules) NO se tocaron: eran enlaces a una sola copia en `_staging/paquete-fran-extraido`.

## Para reutilizar
Hooks, fuentes y likes de los clips: `docs-rescatados/**/creditos*.json`. Guiones: `guion*.txt`, `guion-anuncios.md`. Ideas de promesa y avatar: cada ficha-maestra.md.

## Segunda tanda (2026-11-24, orden de Franco: apagadas en Meta, salvo Fegato IT, Pan PL y Turquia S/O)
Cortisolo IT, Articolazioni IT y Pressione Alta IT: apagadas en Meta ese dia. Se borraron clips de TikTok y versiones/renders intermedios (~7 GB).
Quedan los videos finales (cortisol `videos/out`, articolazioni `videos/final-r3/out`, pressione `videos/final/out`), guiones, creditos y ebook. Documentos de lo borrado: `docs-rescatados/` en cada oferta.
No se toco: Fegato Uomini IT (apagada, pero de la familia Fegato; pendiente de decision de Franco), Menopausia IT (sin campana), ofertas activas.
Lo que mas pesa en la PC no es de ofertas: Descargas ('TODO - Ecom Digital' ~48 GB, 'MUSICA Y PRODUCCION' ~16 GB) y .git del cerebro ~5 GB.
