---
type: captura
created: 2026-10-14
tags: [meta-ads, ofertas]
source: "https://claude.ai/artifact/HbKh3YkPPUeggbh6qYzBn8 (instructivo del kit, 'El metodo 6C')"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Metodo 6C", "Persona de IA que habla a camara"]
---

# Metodo 6C: persona de IA que habla a camara

## Punto clave
VSL y anuncios con una persona de IA hablando a camara: foto base en ChatGPT, la cara
habla con Omni (APIMart, ~0,30-0,35 USD por clip de 8 s), montaje en toma continua,
verificacion contra medidas humanas y un revisor que da APROBADO/RECHAZADO. Un VSL de un
minuto sale 3,50-5 USD. Viene instalado como skill /metodo-6c (kit 2026-10-14).

## Detalle
Criterio del autor del kit, no del dueno. Los 8 pasos, cada uno con su control:
1. **Guion** para el oido: 150-170 palabras por minuto, clips de 16-20 palabras (8 s)
   cortados en pausas; numeros en cifras para el subtitulo y en letras para la voz; 2
   tramos de 5-7 clips que se generan en paralelo.
2. **Foto base** (ChatGPT Plus): 9:16, camara fija a la altura de los ojos, cabeza ~23 %
   del alto con fondo alrededor, manos sobre la mesa, boca entreabierta, dientes marfil,
   piel con poros, una sola luz de ventana. NUNCA nombrar tripode ni celular en el prompt
   (Omni los dibuja). Si no sirve, otra foto; no se emparcha.
3. **Persona, voz, idioma y cola** fijos en cada clip. Cola = pausa relajada SIN sonrisa
   (si no, sonrie cada 5 s). No pedir voz rapida (desincroniza la boca).
4. **Clip de prueba** (~0,35 USD) antes de todo.
5. **Generacion encadenada** (cada clip arranca en el ultimo cuadro del anterior) y
   reanclaje a la foto base en el clip 4 de cada tramo (si no, la cara envejece). Frase
   frenada dos veces por el filtro: reescribir o partir, no reintentar igual.
6. **Montaje** en el kit: cuadros intermedios por flujo optico, color igualado clip por
   clip, audio sin cortes con ambiente, -14 LUFS, subtitulo de una palabra.
7. **Verificar**: ~15 medidas contra un humano filmado con celular (parpadeo 12-40/min,
   130-175 palabras/min, volumen -15,5 a -13 LUFS, textura de piel >= 3/4 de la foto
   base...) + transcripcion comparada con el guion.
8. **Revisor obligatorio**: empalmes cuadro por cuadro, boca, dientes, manos, objetos
   inventados. Solo se publica un video APROBADO.

Reglas del propio metodo: nunca la cara de una persona real sin permiso escrito; la
persona dice el guion del dueno y el dueno responde por su verdad; nada de testimonios
inventados presentados como reales; respetar la etiqueta de contenido IA de Meta.

## Aplicacion
- Requiere ChatGPT Plus y saldo en APIMart. La clave de la API va en una variable de entorno o
  en ~/herramientas/.env (el kit la busca ahi), nunca en el chat ni en el vault. Gasta saldo:
  pedir OK.
- Candidatos: VSL de poscompra de los upsells y anuncios con cara para ofertas nuevas. En la
  oferta que mas vende hoy rinde mas la foto que el video:
  dato de Lautaro, 2026-10.

## Uso real (2026-10-16/17, cerebro de Lautaro)
Primera produccion en serie (16 videos en 3 idiomas). El talking head solo no convencio a
Lautaro: encima va siempre la edicion dopaminica y se produce con la skill `ugc-dopamina` (en
una Mac de 8 GB, de a un proceso pesado por vez). Criterio y procedimiento:
[[ugc-ia-dopaminico-procedimiento]]. Errores que costaron plata:
[[2026-10-17-metodo-6c-guion-sin-palabras-ambiguas-y-render-de-a-uno]].
