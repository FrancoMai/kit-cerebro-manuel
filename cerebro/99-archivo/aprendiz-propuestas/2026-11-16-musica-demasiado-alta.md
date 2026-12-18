---
type: propuesta-aprendiz
created: 2026-11-16
tags: [meta-ads, productos-digitales]
status: pendiente
moc: moc-meta-ads
accion: UPDATE (leccion 2026-11-09-video-musica-baja-y-tarde, regla 2: agregar banda de nivel)
---

# Propuesta: musica sin banda de nivel (tercera vez en el audio de video)

## Senal
Franco (2026-11-16, textual): "en los ultimos creativos que hiciste la musica esta demasiado alta, eso lo tenes que corregir para que nunca mas suceda. tenes oidos encima para escuchar."

Recurrencia del mismo fallo de audio: 2026-11-08 (musica inaudible), 2026-11-09 (musica baja), 2026-11-16 (musica alta). Tercera vez: causa raiz + checklist en video-auditor y render, no agente nuevo.

## Medicion (artefacto, ffmpeg astats)
- RMS 0-1 s solo musica: PS-1-r20 -11,99 dB; PS-2-r20 -12,60 dB; PS-3-r20 -11,61 dB.
- RMS total del mp4: -16,43 / -16,65 / -16,29 dB.
- La musica sonaba mas fuerte que la voz en el arranque.

## Causa raiz
La compuerta de musica no tenia banda: la regla 7 solo media piso (silencio < -50 dBFS) y el render usaba volumen 0.16 fijo. Hasta hoy no habia techo. Con una compuerta de un solo lado, un error pasa y el opuesto vuelve.

## Leccion (accionable)
Antes de entregar un video, se mide la musica en el mp4 con ffmpeg astats, no a oido. Banda propuesta (no verificada, se fija con el re-render): RMS 0-1 s solo musica entre -18 y -15 dB, y en la mezcla la musica queda debajo de la voz en todo tramo. Fuera de banda = BLOQUEA: se ajusta el volumen en render.sh y se vuelve a medir. Se declara el valor medido.

## Punto clave
La musica se mide en dB: RMS 0-1 s entre -18 y -15 dB y debajo de la voz. Una compuerta con solo techo o solo piso deja pasar el error contrario.

## Parches (cambios ya hechos o a hacer)
1. render.sh, volumen_musica por defecto: 0.16 -> 0.08 (HECHO 2026-11-16). Aritmetica: 0,16 a 0,08 es -6 dB, o sea ~-18 dB sobre -12 dB medidos. Es borde de la banda: no verificado.
2. video-auditor.md, punto 7-bis: hoy solo dice BLOQUEA si RMS 0-1 s > -15 dB (HECHO). Cambiar a banda: BLOQUEA si > -15 dB o < -18 dB. Agregar que la musica no supera a la voz por tramo (ya esta).
3. Pendiente: re-render de PS-1-r20, medir RMS 0-1 s. Si queda < -18 dB, subir a 0.10-0.12; si queda > -15 dB, bajar. El valor final es el que da la medicion.

## Checklist (linea propuesta, 195 caracteres)
2026-11-16 | video-auditor, creador-creativos | Mide la musica en dB: RMS 0-1 s entre -18 y -15 dB, debajo de la voz; fuera de banda BLOQUEA y re-renderiza. [[2026-11-16-musica-banda-db-medida]]

## Criterio de terminado
- Re-render de un video con el volumen nuevo, y RMS 0-1 s medido y dentro de la banda, con el valor declarado.
- video-auditor 7-bis con la banda en su texto.
- La leccion 2026-11-09 (regla 2) apunta a la banda; o bien se crea 2026-11-16-musica-banda-db-medida si Franco prefiere leccion nueva.

## Recomendacion al auditor
PASA, con la aclaracion de que el re-render sigue pendiente. Sin nombre de oferta en la regla. La cifra de la banda es propuesta y se corrige con la medicion del re-render.

## Consulta previa
Paso 0 hecho: consultar-cerebro "musica volumen" devolvio las lecciones 2026-11-08 y 2026-11-09 (mismo tema). No hay leccion que cubra el techo de musica: no es duplicado, es el lado que faltaba.
