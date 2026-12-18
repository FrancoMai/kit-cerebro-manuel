---
type: nota
created: 2026-11-05
tags: [meta-ads, ofertas, cerebro-ia]
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Agente creador de creativos", "Agente de tandas de video"]
---

# Agente creador de creativos

## Punto clave
El agente `creador-creativos` (en `~/.claude/agents/`) produce una tanda de 5 anuncios de video a partir de una ficha de la oferta, con tope de 0 USD y sin subir nada a Meta. Hizo los anuncios 2 a 5 de [[tanda-01-anuncios-ruidos-sin-panico-2026-11-04]], pero su entrega necesito revision: se corrigieron a mano 2 defectos visuales. Todavia no se probo en otro producto.

## Detalle
**Como se usa:** se le pasa una ficha como `_staging/pirotecnia-perros/creativos/ficha-oferta.md` (datos de la oferta, anuncios y nombres finales, advertencias). Ejecuta guion, compliance, jurado, voz gratis, fotos y clips, montaje con el molde [[plantilla-anuncio-video-gratis-2026-11-04]], revision y carpeta de finales. Aplica [[coherencia-anuncio-pagina-producto-2026-11-04]] y deja la tabla dolor, pagina y frase de la landing en el `LEEME.md`.

**Terminado =** 5 archivos en 1080x1920 con audio, volumen cerca de -14 LUFS, hojas de cuadros abiertas, tabla de coherencia y creditos en el `LEEME.md`. El sonido siempre lo revisa el dueno.

**Lo que aprendio la primera corrida (ya escrito en el agente):**
- La imagen respeta mercado y fecha: el anuncio 5 traia nieve el 31, cuando en Argentina es verano. El anuncio 4 traia casi 3 s de una planta y una lámpara, sin relacion con la voz.
- Pixabay tambien trae dibujos 3D y renders sin marcar como IA: filtrar `isAiGenerated` no alcanza.
- El volumen se normaliza en dos pasadas: con una dio -15,1 LUFS.
- El jurado necesita la consigna de `frena` definida desde el principio. Ver [[jurado-clientes-ideales-argentina-2026-11-04]].

**Piezas que usa, en la skill `anuncios-video`:** `pixabay.py`, `tiempos_voz.py`, `sonido_anuncio.py`, `voz_gemini.py`, `render_seguro.sh`, `normaliza.sh` y `references/plantilla-v3.tsx` con bloque CONFIG. `plantilla-v3-aprobada-anuncio1.tsx` es la copia exacta del anuncio aprobado.

**Sin verificar:** el arreglo de `render_seguro.sh` para rutas relativas se comprobo solo con `bash -n`, sin un render nuevo. Agente y skill viven fuera de este repositorio: el commit del vault no les hace copia.

## Aplicacion
Para una oferta nueva: escribir la ficha, lanzar el agente y revisar las hojas de cuadros de cada anuncio antes de creerle el informe (regla 9). Un agente nuevo recien aparece disponible en la sesion siguiente a su creacion.
