---
type: nota
created: 2026-11-04
tags: [meta-ads, ofertas]
source: "paquete de Enzo (amigo de Franco), recibido 2026-11-05; criterio y pruebas de Enzo, NO de Franco hasta que lo confirme (regla 11)"
status: activa
moc: moc-meta-ads
aliases: ["Plantilla de anuncio gratis", "Anuncio con recorrido por el ebook"]
---

# Plantilla de anuncio de video gratis (recorrido real por el ebook)

## Punto clave
El dueno aprobo como 10/10 de edicion el anuncio 1 v3.2: 0 USD, 33,9 s, voz Gemini, fotos y clips reales de Pixabay, ~19 s de recorrido por las paginas reales del ebook y sonidos de un pack. Es el molde de los videos de la tanda 01. "10/10" es de edicion: todavia no corrio en Meta, asi que no prueba que venda.

## Detalle
**Criterio del dueno (correcciones de esta sesion):**
- Solo video vertical, sin franjas borrosas. Fondo claro, no oscuro.
- Mucho dinamismo: animaciones, transiciones que no sean basicas, texto marcado, y sonido que ponga contexto (risers, cohetes, silencios de musica en frases clave).
- Mostrar el ebook bastante tiempo y sin repetir mockups. Paginas ENTERAS: nada de zoom que las recorte.
- Efectos repetidos bajos ([[2026-11-04-ofertas-efectos-repetidos-bajos-y-sin-agudos]]).
- Tope de 0,50 USD por video; casi todo debe salir gratis. Sin sumar cuentas de Google.
- El jurado se consulta sobre el guion y las ideas, no sobre el video terminado.

**Molde (segundos del anuncio 1, se adapta a la voz real):**
| Tramo | Que se ve | Sonido |
|---|---|---|
| 0-0,35 | Cohetes reales con destello | golpe grave + estruendo |
| 0,35-4 | Fotos reales cada ~0,8 s (cara, escondido, abrazo, cohetes), pregunta grande palabra por palabra | latido, whooshes, golpe |
| 4-8 | Absolucion: foto, buscador que se escribe solo, calendario 31 DIC que tiembla | musica en silencio, tecleo, riser |
| 8-26,7 | Fondo crema, 16 paginas reales pasando en 3D y 3 tapas de bonos una vez; recuadros rojos a mano, polaroids en el margen, cartel amarillo debajo de la pagina | golpe al entrar, papel y marcador bajos, shutters |
| 26,7-30,4 | Cohetes, video real calmo, nombre del producto | golpe, riser |
| 30,4-33,9 | Tapa real sobre crema, "Toca el boton" y flecha | golpe final |

**Pasos (delegable):**
1. Guion aprobado y voz: [[procedimiento-voz-gemini-tts-2026-11-04]]. Tiempos de frase: pausas reales del audio (silencedetect), palabras repartidas por largo dentro de cada frase.
2. Elegir paginas cuyo contenido coincida con lo que dice la voz. Tapas de bonos en alta: carpeta de mockups de la oferta.
3. Copiar `references/plantilla-v3.tsx` de la skill `anuncios-video` a `src/video.tsx`; cambiar planos, paginas, marcas y carteles. Sonidos en `assets/sfx-pack/`; musica y estruendos: `assets/sonido-musica.py`.
4. Revisar una hoja de cuadros ANTES del render completo. Render: `--concurrency=3`, borrando antes el anterior ([[2026-11-04-ofertas-render-fallido-reusa-el-archivo-viejo]]).
5. Volumen a -14 LUFS y ver cuadros del archivo final. Si solo cambia el audio: `--codec=wav` y unir.

**Banco de imagenes:** Pixabay (`PIXABAY_API_KEY`; pide un encabezado de cliente o da 403; filtrar `isAiGenerated`). El limite de la API es 100 pedidos por minuto (doc oficial). Los videos suelen ser horizontales: bajar la version 4K y recortar a 9:16 eligiendo el encuadre, o usar fotos con `orientation=vertical`. Pexels: emision de claves nuevas pausada (verificado en su pagina, 2026-11-04). Para "perro con miedo" hay poco video: las fotos rinden mas.

**Licencia (riesgo declarado):** el resumen oficial de Pixabay permite uso gratis y modificar sin atribuir, y prohibe marcas reconocibles en bienes o servicios y el uso enganoso. No menciona publicidad: leer los terminos completos antes de publicar. Personas reconocibles: no deben parecer clientes reales. El pack de edicion: [[2026-11-04-ofertas-pack-de-edicion-revisar-derechos-antes-de-anunciar]].

**Gancho con IA:** el jurado (10 perfiles, sin calibrar) prefirio cohetes reales: los conceptos con IA frenaban igual pero bajaban la confianza a ~2 de 5, contra ~3,4. No se gasto.

## Aplicacion
Los otros 4 videos de [[tanda-01-anuncios-ruidos-sin-panico-2026-11-04]] salieron de este molde (2026-11-05), con el guion pasado antes por [[jurado-clientes-ideales-argentina-2026-11-04]]. Para producir con este molde: [[agente-creador-creativos-2026-11-05]]. Reemplaza como camino a [[procedimiento-anuncio-dinamico-imagenes-clips-2026-11-04]]. Pendientes antes de cargar: compliance-checker, garantia real, revision veterinaria.
