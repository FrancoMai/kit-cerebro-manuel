# Modo ref25: anuncio corto de 25 s, video primero (Franco, 2026-11-07)

Base: video de referencia de Franco (solo referencia: no copiar textos ni oferta). Nota: 02-notas/analisis-video-referencia-verduras-papas-fritas-2026-11-07.md

## Reglas
1. VIDEO REAL, no fotos: clips de comida/manos/cocina de TikTok (regla 63: solo TikTok, ordenado por likes; o pack de Franco). 0 s de imagen quieta.
2. Gancho 0-6 s: pregunta del padre/madre, planos de ~0,5 s, cartel blanco redondeado arriba que resume la voz.
3. Tapa del libro a los ~6 s; luego 4 paginas enteras con fondo pastel rayado que se mueve y cambia por bloque.
4. Cortes secos (FLIP 0.08). Cierre: tapa + boton verde + flechas rojas + "lo recibis al instante en tu mail".
5. Guion corto (~60 palabras / 25 s), sin precio, sin promesa de salud, sin testimonios.
6. Fuentes con subset latin-ext (polaco: ł ą ę). `template-anuncio/src/theme.ts` ya lo trae.
7. Medir: `py -3 scripts/medir_video.py --ref25 video.mp4` (>=1,2 cambios/s, movimiento >=0,03, 0 % quieto).
8. Declarar siempre: "sonido NO escuchado" y si la voz es provisional (edge-tts).

## Uso
`references/generar_ref25.py` es el ejemplo (Nuggets PL): importa `generar_v4`, fija planos de clip y paginas, parchea video.tsx. Copiarlo y cambiar el spec (voz, clips, paginas, carteles).

## Pendiente conocido
Cierre sin boton verde/flechas; 1,01 cambios/s en R25 (meta 1,2): agregar cortes de fondo por bloque.
