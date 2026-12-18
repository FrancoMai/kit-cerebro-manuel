---
type: nota
created: 2026-11-07
tags: [productos-digitales]
source: "yo, sesion 2026-11-07"
status: activa
moc: "moc-productos-digitales"
aliases: ["Registro de aprendizaje de ebooks"]
---

# Registro de aprendizaje de ebooks

## Punto clave
Bucle de mejora de los ebooks. El auditor previo (ebook-auditor-previo) revisa los prompts antes de gastar en APIMart; el auditor posterior (ebook-auditor) revisa el libro y juzga si el previo acerto. El posterior anota aqui lo aprendido y el previo lo lee primero. Prioridad absoluta: libros muy ilustrados y muy llamativos.

## Reglas aprendidas (el previo las aplica siempre)
- Franco (2026-11-07): cero paginas de solo texto; mini-ilustracion por paso; iconos circulares; portadas de seccion; personaje consistente. Piso: Biblia del Esqueje + Calma Canina Cocina.
- Pan PL v1 (39 pags, 10 con imagen): rechazado por falta de ilustracion.

## Bitacora (fecha, oferta, resultado, aprendizaje, mejora para el previo)
- 2026-11-07 | Pan sin gluten PL v1 | RECHAZADO por Franco | densidad ilustrativa 26% de paginas; no habia auditor | creados ebook-auditor-previo y ebook-auditor.

## 2026-11-07 - of-005 Pan sin gluten PL v2 (auditor posterior): APROBAR
- 66 pags, 66 con imagen, 0 solo texto; 50 recetas con 3 pasos ilustrados + rejilla de iconos de ingredientes; mascota espiga consistente; 7 portadas de seccion a pagina completa.
- ACIERTO_PREVIO: si. Predijo "muy ilustrado ALTA" y el recorte de celdas fue el riesgo; salio limpio (sprites bien recortados, sin texto falso visible en miniaturas).
- Falto/leve: sin plan o tarjetas por dia, sin pie en portadas de seccion; get_images no cuenta CSS background (medir portadas por render).
- Mejora para el previo: exigir en el plan una pieza de tarjetas por dia/semana y pie en todas las paginas; mantener chequeo pieza 00 + miniatura antes del lote.

## 2026-11-11 - Higado graso PL, Kuchnia dla Watroby po 40-tce (auditor posterior): CORREGIR
- 60 pags, 60 con arte, 0 solo texto; 45 recetas con 3 pasos con mini-icono; portada intacta; sin "PDF", sin testimonios ni promesas de salud; polaco con diacriticos OK. Fallas: tiempo real >20 min en 3 recetas (Dorsz 15+12, Kasza 15+12, Chipsy 20 de secado) y consejos UNIKAJ/WSKAZOWKA genericos que no calzan con la receta (papel de horno en un batido o hummus).
- ACIERTO_PREVIO: parcial. Acerto en imagenes limpias y en el riesgo de los 20 min (falla 6), pero no exigio que cada receta tenga su propio consejo ni que los tiempos sumen <=20.
- Mejora para el previo: exigir en el plan un consejo/aviso unico por receta (no banco rotado) y tabla de suma de tiempos por receta antes de generar; medir portadas de seccion por render (get_images da 0).

- 2026-11-11 (ebook PL higado): el tiempo del circulo debe ser la SUMA real por receta (<=20), no un "20" fijo; el consejo (WSKAZOWKA/UNIKAJ) va por receta, nunca banco rotado; Chrome headless cae a fuente del sistema si Lora viene por @import: bajar TTF a fonts/ y usar @font-face local.

- 2026-11-19 menopausia IT ebook v2: posterior CORREGIR menor (p32 texto pisa marco, p27 imagen reusada); 34/34 con imagen. Previo sin auditoria-previa.md guardada: chequear que la deje siempre en la carpeta. Agregar al previo: texto sobre marco ilustrado necesita caja con margen interno.
- 2026-11-19 sueno bebe IT ebook: posterior CORREGIR menor (p31 'Le mie note' con hueco blanco de renglones); 32/32 con imagen, esquinas limpias. Previo sin auditoria-previa.md: dejarla siempre. Agregar al previo: paginas de notas/diario deben llevar fondo ilustrado, no renglones en blanco.

- 2026-11-20 fegato uomini IT: 47 pags, 24 piezas (3 hojas de iconos 4x3 + 6 secciones + 15 escenas) por 0,36 USD, 0 fallos; plantilla sueno-bebe reutilizada; relleno medido 92-100% tras 1 ajuste (tabla sola quedo en 78%: tabla + figura fija).
- 2026-11-20 fegato uomini IT posterior: CORREGIR menor (p17 menu settimana: tabla ocupa ~55%, mitad inferior vacia). 47/47 con imagen, esquinas limpias, titulo y tapa OK, sin PDF/cura. ACIERTO_PREVIO: parcial (dijo APROBAR sin medir relleno por pagina de tabla sola). Mejora previo: toda pagina de tabla sola lleva figura/ilustracion fija hasta llenar >=90%.
- 2026-11-20 habla-ninos-it (IT) posterior: APROBAR. 29/29 con imagen, 0 solo texto, Lora incrustada, esquinas limpias, sin PDF/ritardo/autismo/cura. ACIERTO_PREVIO: no evaluable (sin auditoria-previa.md; dejarla siempre en la carpeta).
- 2026-11-20 rodilla-it IT ebook posterior: APROBAR. 36/36 con imagen, 0 solo texto, esquinas limpias, sin PDF/descargos, nombre literal en tapa, Lora incrustada. Sin glosario ni cifras en circulos (no bloquea). ACIERTO_PREVIO: si (autochequeo, no veredicto formal). Mejora previo: pedir glosario ilustrado y medir relleno de paginas de tarjetas (p33 huecos bajos).

- 2026-11-20 (cortisolo IT, 49 pags): APIMart dio 402 sin saldo a las 20 de 45 piezas (gasto 0,30 USD). Se resolvio reusando las 20 imagenes con recortes distintos (mapa ALT en fig()) sin cortar el libro. Leccion: mirar el saldo antes de la tanda y generar primero las piezas que no se pueden reusar.
- 2026-11-26 rugaciuni ortodoxe RO (51 pags, 54 piezas, 0,46 USD, 0 fallos): molde grimorio de Manifestazione IT con marco CSS doble dorado en toda la pagina (cero adornos sueltos) y velo de color sobre la textura cuando la textura sale con figura. Chequeo automatico en Chrome headless (desborde + espacio libre por pagina) y heroes flex que llenan el hueco; secuencias de 3 o 5 vinetas con alto fijo natural (flex las recorta a los costados).

- 2026-11-26 rugaciuni-ortodoxe-ro (posterior): APROBAR, 51 pags, 51 con imagen, 0 solo texto; dias con hero + fila de iconos por paso. ACIERTO_PREVIO: si. Mejora previo: exigir secuencia ilustrada tambien en paginas-lista de rugaciuni (dimineata/seara), hoy solo hero + texto.
- 2026-11-26 tarot-pentru-incepatori RO (75 pags): posterior CORREGIR menor (p71-73 fisa rapida: tabla ocupa ~40%, resto cielo vacio; 77 MB, comprimir a <20 MB). 75/75 con imagen, esquinas limpias, sin PDF, rumano. ACIERTO_PREVIO: no evaluable (sin auditoria-previa.md). Mejora previo: paginas-tabla/lista bonus con relleno <70% = ilustracion o 2 columnas; limite de peso del PDF.
- 2026-11-26 apego-anxios-ro (41 pags, 44 piezas, 0,37 USD): molde rugaciuni RO reusado; cada dia con secuencia de 3 vinetas del ejercicio; check de huecos no detecta tiras fijas cortas con space-between (p8/p17): mirar miniatura; tira de 5 vinetas va a alto completo (555) o se recorta. 1 pieza rehecha por texto falso en cuaderno (pedir 'solo dibujos').
- 2026-11-26 apego-anxios-ro (posterior): APROBAR, 41 pags, 41/41 con imagen, 0 solo texto, 0 PDF, solo rumano, esquinas limpias, portada sellada, 21 dias con tira de 3 vinetas + ghid vazut + 12 fraze. ACIERTO_PREVIO: si. Mejora previo: p38 (Ce fac cand) collage de ilustracion algo saturado; pedir imagen unica clara por pagina-lista.
- 2026-11-26 tipo-de-apego-ro (40 pags, 0,40 USD): posterior APROBAR. 40/40 con imagen, 0 solo texto, 0 PDF, rumano, tapa = ficha, petalo tex-crem = textura de fondo (no recorte opaco), 5 secuencias de pasos por capitulo + glosario + cifras en circulos. ACIERTO_PREVIO: si (predijo bien el riesgo de la tira de 5; el fix 3+2 funciono; 4 piezas con texto ingles se rehicieron). Mejora previo: exigir variedad de escenas (mismas 5 paginas por capitulo repiten plantilla) y pedir 'solo dibujos' en cuadernos/carteles para evitar texto ingles.
- 2026-11-28 harta-ascunsa-corpului RO (45 pags, 66 piezas, 0,56 USD): estilo realista (mujer fija + glow de color de chakra en la zona) con molde tipo-de-apego; ficha = hero + 4 vinetas de ritual (mano, te, cristal, calma). Filtro de seguridad de APIMart rechaza 'figuras humanas translucidas' (mapa): usar 'maniquies de vidrio dorado'. Bug CSS: '.x span{flex:1}' estira los iconos .ic (usar span:not(.ic)).
- 2026-11-28 alma-gemela-ro (39 pags, rumano): posterior APROBAR. 39/39 con imagen, 0 solo texto, 0 PDF, sin descargos, indice 11 cap con paginas correctas (4,7,11...35,38,39), esquinas limpias, tapa sellada. ACIERTO_PREVIO: no evaluable (auditor previo no corrio). Mejora previo: correr siempre y guardar auditoria-previa.md antes de generar. Nota: tmp-chrome.pdf (13 MB) sobra en ebook/; PDF final 11 MB.

- 2026-11-28 Biblia en Comic RO: previo MEJORAR, salio APROBAR. ACIERTO_PREVIO: si. Pidio quitar marco (cumplido), descriptor fijo de Jesus (coherente en miniaturas) y prueba de 2 piezas. Mejora: pedir tambien contar paginas con +1 imagen y chequear esquinas en render, no solo en prompts.
- 2026-11-28 Biblia comic RO: textura 'tex' de APIMart salio con personajes pese al prompt; pedir 'empty paper, nothing else' y mirarla antes de maquetar. Comic 3:2 a sangre (ancho total) llena la hoja sin cortar viñetas. Downsells/2x1/3x1 = PDFs unidos de los libros base (sin gastar generaciones).

- 2026-11-29 Biblia in Benzi Desenate RO (v3, comic 60 pags): APROBAR posterior. Vinetas con borde, globos y cajas en 6/6 muestras; crucifixion en silueta lejana (apto 6-14); OCR 60/60 ok; "partea" solo en dialogo del hijo prodigo. Aprendizaje: en comics IA el chequeo rapido es OCR completo + grep de palabras prohibidas + 6 miniaturas de escenas sensibles (cruz, leones, tormenta).
- 2026-11-29 (RO dinamici, infografia realista): hojas 16:9 de 2x4 paneles (2 dinamicas x 4 pasos) a 0,0085 USD c/u = 100 dinamicas con 400 pasos ilustrados por 0,51 USD; 4 lotes en paralelo con --solo; mismo maniqui de madera da coherencia. Collage de Impultienda trae etiquetas fijas en ingles (KEY TAKEAWAY/TIP). Downsells -50%/2x1/3x1 = PDF de sus libros (unidos con fitz), no generar otro.
- 2026-11-29 oferta-modelada-pag-618263 (100 dinamici RO): re-auditoria p2-p3 APROBAR; hueco blanco abajo resuelto (collage 2x2 en p2, rueda ampliada en p3). Leccion: dimensionar la imagen al alto real de la hoja antes de auditar.
- 2026-12-02 psihologia-intunecata RO (38 pags, 38 piezas + 15 portadas, ~0,80 USD): infografia realista con hojas 2x2 (senales) y tripticos 16:9 (senal/tactica/respuesta) recortados por CSS; hero con flex:1 elimina huecos; portadas con fondo relativo a la carpeta del HTML (url(../imgj)) o salen vacias en headless. Auditores no corridos desde el subagente (sin Agent).

- 2026-12-02 Psihologia intunecata RO (realista): APROBAR. Previo no corrido; prueba de 2 piezas antes del lote alcanzo para predecir bien. Mejora para el previo: si no corre, exigir al menos prueba tapa + 1 pagina de secuencia 3 paneles y que quede escrita en auditoria-previa.md.
- 2026-12-08 30-noites BR pt-BR (50 pags, 53 piezas, ~0,47 USD, 1 falla de red reintentada): molde rugaciuni RO; infografia realista con la mujer de la portada fija; respiracion ilustrada con onda SVG + frase del salmo partida inspira/expira. Prompt 'belly rising' hizo verla embarazada: pedir 'flat non-pregnant stomach'. Drive lleno (storageQuotaExceeded): entregable solo en Impultienda.
- 2026-12-08 tablas-fiestas KR (103 pags, 150 temas, 12 imgs APIMart 0,18 USD): render PIL del RO adaptado con Noto Sans/Serif KR (descargadas de google/fonts), capa de texto invisible (fitz TextWriter render_mode=3 + subset_fonts) para medir idioma con pypdf: 0 ingles, latinas solo unidades. Portada = RO con banda roja repintada por interpolacion horizontal + texto PIL. Errores: glob p*.jpg metia las -mini.jpg en el PDF (usar p[0-9][0-9][0-9].jpg); sin subset_fonts el cmap CJK rompe pypdf. Drive lleno (storageQuotaExceeded) y conector no acepta 16 MB.

- 2026-12-13 Alzheimer en casa RO v3 (75 pags): CORREGIR por pie que pisa contenido en 5 paginas (46,48,56,61,66) pese a "auto-ajuste 75/75 ok". Previo/constructor: el auto-ajuste no mide la zona del pie; exigir chequeo de que el ultimo elemento termine encima del pie (>=8 px) en cada pagina. Libro sin capa de texto (paginas = imagenes): se audita solo visual.
