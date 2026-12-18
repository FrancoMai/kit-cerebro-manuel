# Propuesta aprendiz 2026-11-19: musica con curva suave, sin escalones

Accion: ADD (leccion nueva) + UPDATE (linea 87 del checklist y regla 64 de CLAUDE.md). Recurrencia: 3ra vez que falla el nivel de musica (2026-11-08 musica no audible, 2026-11-09 musica baja y tarde, 2026-11-19 musica fuerte y bajadas bruscas) -> 3 strikes: checklist dentro de creador-creativos y video-auditor, no agente nuevo.

Senal: render de video con musica + ducking en frases clave (volume con if/between, escalones de golpe) o queja "musica muy fuerte / cortes bruscos".
Causa raiz: el volumen de la musica se fijaba a mano en cada render-*.py con escalones, y el video-auditor media nivel pero no saltos de volumen.

## Leccion propuesta: 04-lecciones/2026-11-19-video-musica-curva-suave-sin-escalones.md
---
type: leccion
created: 2026-11-19
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-11-19"
---
# Musica del video: curva suave, nunca escalones
## Punto clave
Todo render toma el volumen de musica de ~/herramientas/musica_suave.py (volumen_expr), nunca un volume con if/between propio. Base 0.06; en frase clave baja solo a ~45% (~-7 dB), rampas coseno 0,6 s; cierre sube suave a x1.8 en 1,2 s. Nunca silencio.
## Accion
- Creador: importar volumen_expr; prohibido escribir escalones de volumen a mano.
- Auditor: medir la curva de musica del stem (RMS cada 0,1 s): ningun salto > 3 dB en 0,1 s; voz >= ~18 dB sobre musica. Si hay escalon: CORREGIR.
- Ejemplo: render-pa.py y render-mn.py tenian base 0.10, clave x0.12 y cierre x3.5 de golpe; con musica_suave.py, voz ~21 dB sobre musica.
- Relacionada: [[2026-11-09-video-musica-baja-y-tarde-compuertas-no-corridas-reporte-no-es-evidencia]]

## Linea de INDEX (area meta-ads, junto a la linea 18)
- Render de video con musica / volume con if-between / "musica fuerte o cortes bruscos" -> volumen solo de musica_suave.py (base 0.06, clave ~45% con rampa 0,6 s, cierre x1.8 en 1,2 s, nunca silencio); auditor mide saltos <= 3 dB/0,1 s. [[2026-11-19-video-musica-curva-suave-sin-escalones]]

## Linea de checklist (reglas-de-franco-para-agentes.md, UPDATE de la linea 87 agregando al final o linea nueva)
- 2026-11-19 | creador-creativos / video-auditor | Musica solo con musica_suave.py; auditor mide curva del stem: sin saltos >3 dB en 0,1 s, nunca silencio, voz ~18+ dB sobre musica. [[2026-11-19-video-musica-curva-suave-sin-escalones]]

## Parches (no aplicados)
- CLAUDE.md regla 64: reemplazar "en las frases clave (dolor, promesa, producto, CTA) la musica baja o queda en silencio" por "en las frases clave (dolor, promesa, producto, CTA) la musica baja sutil (~-7 dB) con rampa suave, nunca silencio ni escalones; volumen siempre de ~/herramientas/musica_suave.py".
- Agente creador-creativos, seccion de render/audio: agregar "Volumen de musica = volumen_expr de musica_suave.py; prohibido volume con if/between".
- Agente video-auditor, compuertas 14-17 (audio): agregar compuerta "curva de musica sin escalones (RMS 0,1 s, salto <=3 dB), sin silencio en claves".
- Resto de render-*.py que no usan musica_suave.py: migrarlos (solo videos nuevos; activos no se tocan, regla 64).
