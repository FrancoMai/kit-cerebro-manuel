---
name: jurado-anuncios
description: Jurado de clientes ideales para anuncios de video de este cerebro. Mide el anuncio (gancho 0-4 s, voz, ritmo, volumen, cortes), lo hace juzgar a ciegas por 10 perfiles de comprador argentino, calcula el veredicto ponderado (ENTRA / AJUSTAR / NO ENTRA) y a los 3 días compara con las ventas cobradas para actualizar el marcador. Usar cuando el dueño diga /jurado-anuncios, "pasá este anuncio por el jurado", "juzgá esta tanda", "revisión de 3 días del jurado", o antes de cargar una tanda a Meta. Solo consejero: no decide, no sube, no gasta saldo.
---

# Jurado de anuncios

Fuente de verdad de los perfiles, pesos y reglas: `~/cerebro/02-notas/jurado-clientes-ideales-argentina-2026-11-04.md` (leerla primero). Método heredado de un artifact de un tercero: es referencia de mercado, no criterio del dueño. Es CONSEJERO (reglas 10 y 14): nunca decide, nunca sube ni prende nada.

Rutas: `SKILL` = esta carpeta. Python: `~/.claude/skills/anuncios-video/.venv/Scripts/python.exe` (tiene Pillow). Carpeta de trabajo: `~/cerebro/_staging/jurado/<tanda>/` (banco de trabajo, no es fuente de verdad).

## Primero, sobre el guion (decisión del dueño, 2026-11-04)
El jurado se corre ANTES de producir, sobre guion, storyboard escrito e ideas de gancho con su costo. La sesión sobre video de abajo es opcional. Hoy no pasó su calibración: es señal, no prueba.

## Sesión de juicio (antes de cargar la tanda)
1. **Anonimizar.** Cada video se copia como `pieza-A.mp4`, `pieza-B.mp4`... sin nombre original. Sumar SIEMPRE un control: 1 anuncio ajeno que ya escala (de `_staging/espionaje/`). Si el jurado lo rechaza, está mal calibrado y se dice.
2. **Medir** (gratis; usa Gemini con `GEMINI_API_KEY` de `~/herramientas/.env`, nunca se imprime): `python $SKILL/scripts/medir.py pieza-A.mp4 <carpeta>/A` genera `medidas.json`, `gancho.jpg` (cuadros 0, 0,5, 1, 1,5, 2, 3 y 4 s) y `completa.jpg` (un cuadro cada 3 s). Mide duración, cortes de plano, primer corte, LUFS, palabras por minuto (estimadas con transcripción de Gemini), transcripción y, con visión del modelo, texto escrito, cara y pregunta del gancho (estimado).
3. **Votar a ciegas, en paralelo.** Lanzar 10 subagentes en UNA sola tanda de llamadas, uno por perfil (1 a 10). Cada uno no ve a los otros: así el voto de un perfil no contamina al siguiente. Cada uno recibe SOLO: su perfil, `gancho.jpg` y `completa.jpg` de cada pieza, la transcripción y las medidas. Si las imágenes pesan más de 300 KB, usar `py -3 ~/herramientas/miniatura.py <ruta>` y pasar el `-mini.jpg` (regla 51). Cada subagente escribe `votos-perfil-N.json`; luego se unen en `votos.json`. Costo: son unas 10 veces más tokens que un solo agente; se paga por independencia del voto, no por ahorro. Nada de nombres de marca, métricas de rendimiento, "ganador" ni cuál es el control. Cada perfil vota por separado cada pieza: 9 parámetros de 1 a 5 (gancho, locucion, voz, ritmo, impacto, creatividad, producto, confianza, mercado), las 5 preguntas de control del gancho, "qué lo frena", ¿frena el scroll / hace clic / compra? (si/no/depende) y AL MENOS un motivo para rechazar. Salida `votos.json`: lista de `{"pieza":"A","perfil":1,"params":{"gancho":4,...},"frena":"si","clic":"depende","compra":"no","freno":"...","motivo_rechazo":"..."}`.
4. **Agregar:** `python $SKILL/scripts/agregar.py <carpeta>/votos.json <carpeta>` escribe `INFORME.md` con puntaje ponderado, veredicto, razones más repetidas y ranking.
5. **Entregar** al dueño: veredicto por pieza, qué ajustar y qué falta medir. Una línea de recomendación. El dueño decide.

Veredicto: ENTRA si el puntaje ponderado es 3,6 o más y no más de 4 perfiles dicen que no frena el scroll; NO ENTRA si es menor de 3,0 o si 7 o más perfiles dicen que no frena el scroll; si no, AJUSTAR. Umbrales de arranque, ajustables por el dueño.

## Revisión de 3 días (cuando el aviso del registro la marca vencida)
1. Leer las ventas COBRADAS por pieza (Impultienda: `listar_ventas` y `campanas_utm`, que cruzan por utm_content) y los clics (Meta). Con menos de 1 CPA de gasto: "sin datos".
2. Acierto de cada perfil = su voto "entra / clic / compra" coincide con que la pieza quedó sobre la mediana de la tanda en compras cobradas (o en clics si aún no hay compras). Anotar aciertos y errores por perfil.
3. Actualizar el marcador en la nota del jurado y el registro de pruebas (`registro-pruebas-meta-ads`); pesos entre 0,5 y 2; reemplazar un perfil con 15 o más votos y menos de 45 % de acierto. Escribir lecciones comprobables ("la persona real vende más que la ilustración en este mercado"). El jurado pesa en las decisiones recién con 70 % de acierto en 20 piezas cerradas.

## Criterio de terminado (verificable por conteo)
- `votos.json` tiene exactamente perfiles × piezas votos (10 × N), sin campos vacíos y con al menos 1 motivo de rechazo por voto.
- La pieza control está incluida y su resultado está escrito en `INFORME.md`.
- `INFORME.md` existe y su ranking tiene las mismas N piezas. Si falta algo: "NO MEDIDO", no se entrega como terminado.

## Límites
Los jueces son un modelo: sesgo a aprobar, perfiles hipotéticos. Las palabras por minuto y los datos del gancho son estimados. No se renuevan creativos solos (D13 y D21). No se mueve plata. Lo que no se pudo medir se declara "NO MEDIDO".
