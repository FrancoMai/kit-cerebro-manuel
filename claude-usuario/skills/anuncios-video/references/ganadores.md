# Biblioteca de ganadores y ciclo de aprendizaje

Calidad = patrones de éxito (gancho, ritmo, ubicación del producto, subtítulos, momento del CTA, sonido), no estética.

## Dónde
- Crudo y análisis: `~/fuentes/anuncios-ganadores/<id>/` con `video.mp4`, `hoja.jpg`, `ficha.md` (plantilla en `_plantilla/`).
- Destilado: UNA nota `02-notas/patrones-ganadores-anuncios-video.md` (tags: meta-ads, ofertas). ADD/UPDATE/NOOP, nunca duplicar.
- Resultados propios: `registro-pruebas-meta-ads`.

## Fuentes de ganadores
Carpeta WINNERS de la oferta en Drive · anuncios que el dueño pase · Biblioteca de Anuncios de Meta (`ads_library_search`, solo
lectura; escala = días activos Y varios anuncios prendidos, ver `/espia-ofertas`) · anuncios propios con ventas.

## Analizar un anuncio (medir, no opinar)
1. Hoja de fotogramas con tiempo: `ffmpeg -i ref.mp4 -vf "fps=1/3,scale=480:-1,drawtext=text='%{pts\:hms}':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black,tile=5x6" -frames:v 1 hoja.jpg`
2. Cortes: `ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -c pts_time` → cortes por minuto.
3. Llenar `ficha.md`: estructura y tramos, gancho (mecanismo, palabras, cuadro 1, segundo en que entra el producto), ritmo, subtítulos,
   producto en pantalla, cierre, sonido, resultado conocido, fuente, fecha.
4. Privacidad: del anunciante solo el perfil del caso; nunca nombre, handle, dominio, ID ni copy textual (se parafrasea la mecánica).
5. Descargar solo con permiso del dueño, un tramo corto y en baja calidad, solo para analizar (`yt-dlp -f "bv*[height<=480]" --download-sections "*00:00-01:30"`).

## Cómo se vuelve patrón
- 1 ganador = hipótesis · 2 = señal · **3 o más coincidentes = patrón**.
- Cada patrón lleva: qué hacer, de qué fichas sale, y cómo se aplica a Problema→Solución y a Prospección.
- Lo de terceros es "referencia de mercado", no criterio del dueño (regla 11), hasta que él lo confirme o sus pruebas lo respalden.
- Cierre del ciclo: a los 3-5 días de cargada una tanda, comparar con el patrón en `registro-pruebas-meta-ads` (dónde se cayó el
  embudo, por qué, qué regla cambia). Un patrón que las pruebas propias no confirman baja de categoría. Si algo salió mal: `/aprende`.
- Cada tanda nueva lee la nota de patrones y declara cuáles aplica en `tanda.md`.
