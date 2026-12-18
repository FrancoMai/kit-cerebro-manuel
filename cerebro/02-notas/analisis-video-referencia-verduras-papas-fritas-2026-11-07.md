---
type: nota
created: 2026-11-07
tags:
  - meta-ads
  - ofertas
moc: moc-meta-ads
status: activa
source: "yo, sesion 2026-11-07: Franco paso este video como piso de calidad (minimo, y mejorarlo). Analisis de Claude sobre el archivo real: cuadros cada 0,5 s, transcripcion con faster-whisper (small, es), medir_video.py y espectro de audio. Sonido NO escuchado."
---

# Video de referencia: "Verduras que se comen como Papas Fritas" (25 s)

## Punto clave
Es un Problema -> Solucion de 25 s donde el 100% de los segundos cambia de imagen (1,28 cambios/s, mas que nuestros aprobados), el gancho es una pregunta en la voz del padre/madre y el libro se recorre pagina por pagina en fondos de color que CAMBIAN. Es nuestro molde v3 mas corto, mas denso y con B-roll de comida real (TikTok) en vez de fotos del avatar. Franco lo fijo como piso: nuestros anuncios deben igualarlo o superarlo.

## Medido (artefacto real)
- 1080x1920, 30 fps, 25,0 s, -14,0 LUFS, mono (canales identicos). medir_video.py: PASA todo.
- 32 cambios (1,28/s; aprobados nuestros 0,80-1,00), tramo mas largo sin cambio 3,2 s, movimiento 0,036 (nuestros 0,026), 0% quieto (nuestros 8-22%).

## Guion (voz de mujer, voseo mezclado) con tiempos
| s | Voz | Imagen |
|---|---|---|
| 0,0-2,0 | "Tu hijo mira la verdura y pide papa frita." | B-roll: manos con bastones de batata, plato, estrella rebozada, aire fryer (5 planos de ~0,4 s) |
| 2,3-4,9 | "Yo tambien cocinaba a dos, porque la verdura volvia intacta." | cuchara con coliflor/zanahoria, hervido, licuadora, puré |
| 5,1-6,8 | "Verduras que se comen como papas fritas." | TAPA del ebook sobre fondo rosa rayado, cartel amarillo "EL EBOOK" |
| 7,1-9,0 | "30 recetas crocantes en freidora de aire." | B-roll: estrella en huevo, pan rallado cayendo |
| 9,2-11,5 | "El formato: la verdura con la forma que ya conoce." | pagina "Paso 1: El Formato" entera, fondo verde rayado |
| 11,8-14,5 | "Bastones de batata, 200 grados, 15 a 18 minutos." | pagina "Receta 1", fondo durazno; recuadro rojo en "200 C - 15 a 18 min" |
| 15,0-16,7 | "La mesa: que decir, sin obligarlo." | pagina "Paso 4: La Mesa", fondo amarillo |
| 16,9-20,0 | "Mas cuatro bonos: lista de la verduleria y guia de tu freidora." | fondo rosa y despues celeste; cartel "4 BONOS" y items 1, 2 que entran |
| 20,2-21,5 | "Tenes 15 dias de garantia." | B-roll (bolsa, rodillo) + cartel blanco "GARANTIA DE 15 DIAS" |
| 21,6-22,9 | "Y lo recibis al instante en tu mail." | B-roll pan rallado, luego tapa |
| 23,1-25,0 | "Toca el boton." | tapa + boton verde "TOCA EL BOTON" con flechas rojas + "LO RECIBIS AL INSTANTE EN TU MAIL" |

## Lo que lo hace bueno (patrones)
1. Gancho = escena que el publico vive (hijo pide papas) + "yo tambien" (identidad, no experto). Sin precio, sin promesa de salud.
2. B-roll de comida muy cerrado (manos, textura crocante), ~0,4 s por plano. Alterna "comida real" y "pagina del libro": nunca mas de ~3 s del mismo tipo.
3. Cartel blanco redondeado ARRIBA (resumen de lo que dice la voz) + subtitulo abajo palabra por palabra, palabra activa en amarillo, grueso con trazo negro. Mismo cartel que cambia de texto por bloque ("TU HIJO MIRA...", "YO TAMBIEN COCINABA DOS", "30 RECETAS CROCANTES EN FREIDORA").
4. El libro se muestra con paginas ENTERAS y legibles. El producto aparece a los 5 s (no a los 8-12 s como el nuestro) y vuelve al final.
5. Fondo del libro cambia de color/rayado en cada bloque (rosa, verde, durazno, amarillo, celeste, crema): da sensacion de corte nuevo sin cambiar de pagina.
6. Cada afirmacion de la voz tiene su prueba visible en el mismo segundo (200 C -> recuadro rojo en 200 C; bonos -> items 1 y 2 al ritmo de la voz).
7. Cierre en 2 s: tapa + boton verde + flechas rojas + "lo recibis al instante en tu mail" (reduce miedo a "no llega"). La garantia va con B-roll, no con sello.
8. Guion corto: ~60 palabras en 25 s, voz rapida (aprox. 2,6 palabras/s), pausas de 0,2 s entre frases. Sin relleno.
9. Pagina "Paso 4: La Mesa" con globos de frases para decir al chico: vende el resultado emocional (comer sin pelea).

## Transiciones y sonido (lo medido y lo no medido)
- Transiciones: todos CORTES SECOS, sin fundidos ni whips. El dinamismo sale del cambio de plano y de color de fondo, no del efecto. Hay un leve movimiento de camara en los clips (mano real) y las paginas parecen planas, entran de golpe.
- Voz: tono calido, rapida, sin musica a primer plano. Ruido de fondo constante de ~-24 dB, solo graves (energia a menos de 150 Hz, casi nada arriba): consistente con un colchon de musica/ambiente muy bajo. NO hay pulso periodico de beat.
- Picos de agudo cerca de 21,5-22,0 s (entrada de la tapa del CTA): posible "ding"/click de CTA. Inferencia, no escuchado.
- NO verificado: el sonido real. Lo escucha Franco en el celular.

## Diferencias contra nuestra guia (04 GUIA-EDICION-VIDEO, v3)
| Tema | Referencia | Nuestra v3 aprobada |
|---|---|---|
| Duracion | 25 s | 34 s |
| Libro entra | s 5 (tapa) | s 8 |
| Material | B-roll de comida real, cuadros de 0,4 s | fotos del avatar |
| Transicion | corte seco | zoom/whip/giro (con shake) |
| Fondo del libro | colores cambiantes y rayas | crema fijo (L5) |
| Cartel | blanco arriba, resume la voz | solo subtitulo |
| Cierre | boton verde + flechas + "al instante en tu mail" | tapa + "toca el boton" |
| Sonido | colchon bajo, sin efectos fuertes | golpes, risers, whooshes (L7) |

## Aplicacion (propuesta, no aplicada: ver regla 10)
1. Anadir a plantilla-v3 un MODO "referencia-25s": tapa a los 5 s, B-roll cerrado de 0,4 s, cartel blanco superior, fondos de color por bloque, cierre con boton verde + flechas.
2. L5 se relaja a "fondos claros o pastel que cambian por bloque".
3. L2: dejar corte seco como opcion; whips/giro solo si el material no alcanza.
4. B-roll: TikTok anonimo para comida (clips en _staging/tiktok-recetas), regla de 0,4 s por plano, recortar a 9:16 eligiendo encuadre cerrado.
5. Medir con medir_video.py y subir el umbral de dinamismo: >= 1,2 cambios/s y movimiento >= 0,03 para anuncios de 25 s.
6. Declarar siempre que el sonido no se escucho.

## Hallazgo clave (Franco, 2026-11-07): VIDEO REAL, NO IMAGENES
La referencia usa clips de video en todos los segundos (0 s de imagen quieta); hasta las paginas del libro y los fondos se mueven (movimiento 0,035-0,041). Nuestras tandas usaban fotos con zoom.

## Estado de lo aplicado (2026-11-07)
- Hecho: ley L0 "video primero" + L2/L5 relajadas en GUIA-EDICION-VIDEO; SKILL.md y references/modo-ref25.md + generar_ref25.py; medir_video.py --ref25 (>=1,2 cambios/s, mov >=0,03, 0 % quieto); latin-ext en las plantillas.
- Video de prueba R25 (Problema-Solucion Nuggets PL, 26,8 s, _staging/ads-nuggets-pl/tiktok-casero-v4/entregables/R25-problema-solucion.mp4): pasa la compuerta normal; en --ref25 falla solo cambios/s (1,01 vs 1,2). Sonido NO escuchado; voz provisional edge-tts; tapa dice "ukrytą marchewką" y la voz "ukrytymi warzywami"; sin boton verde final.
- PS1, PS2, PS3, PR1, PR2 v4 tienen theme.ts sin latin-ext: probable ł/ą rotos; re-renderizar al volver la voz Gemini.

## Limites
- Una sola referencia. No se sabe su resultado en ventas. No usar sus textos tal cual: son de otra oferta (revisar que no choque con nuestra promesa/portada).
