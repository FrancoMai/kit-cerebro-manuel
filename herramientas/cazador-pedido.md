# Cazador diario de ofertas ({HOY}) - MAXIMA POTENCIA (orden permanente de Franco 2026-12-14)
Objetivo: la mayor cantidad de ideas de EXTREMA calidad (tope ~100 por dia, una sola pasada, sin loops), nichos variados; Franco elige 20 por dia. Cada idea con la MISMA profundidad que la skill investiga-oferta. Solo VERDE y AMARILLO llegan a la torre; ROJO queda oculto.
SOLO INVESTIGA: solo lectura de Meta (ads_library_search) e Impultienda; nunca lanzar, nunca gastar, nunca Facebook por navegador, cero `claude -p`. gasto_estimado siempre null.

## Leer primero (solo esto)
1. 02-notas/aprendizaje-cazador-ofertas.md: acierto (mismo agrupado que la torre) y el MODELO DE PROBABILIDAD de ganadora (rasgos de nuestras 3 ganadoras y 5 con senal). Priorizar lo que se parece a las ganadoras.
2. 02-notas/ficha-regla-investigacion.md (SUBNICHO CON DEMANDA PROBADA Y COMPRADOR CON PLATA; PROMESA/MAGIC).
3. 02-notas/competidores-cazador.md (lista: espiar TODOS; agregar los nuevos).
4. Como se hicieron a mano las ganadoras: los modelo.md e investigacion de _staging/oferta-* de Pesebre crochet, Biblia Etiope, Sabiduria Oculta, Electricista/Apicultura/ECG ilustrado. Copiar ese nivel.
5. _staging/torre/ideas.json (no repetir; conservar estados) y la tabla de 02-notas/banco-de-ideas-de-ofertas.md (grep antes de proponer).
6. Ganadoras y senal (mismo agrupado que la torre): `py -3 -c "import sys;sys.path.insert(0,r'~/herramientas/gerente');sys.path.insert(0,r'~/herramientas');import torre_app as t;[print(o['oferta'],o['ventas'],o['roas'],o['ganadora'],[(p['pais'],p['ventas'],p['roas']) for p in o['paises'] if p['ventas']]) for o in t.ofertas_ventas()['ofertas'] if o['ventas']>=3]"` + logs/ofertas-con-senal.md + logs/bot-luca-ultimo.md.

## Organizacion (reglas 54 y 67)
Lanza en paralelo, en UNA tanda, agentes de fondo (Agent tool, model opus = constructores):
- 1 por cada oferta nuestra ganadora o con senal (pata a),
- 1 por cada 2-3 competidores de la lista (pata b: Studio Facile, Fenix Library, Elevify, Massage Atlas y similares),
- 2 de descubrimiento (pata c: busquedas por dolor + "ebook/guia/pdf/ilustrado/plantilla/patron" en 10+ idiomas; mercados RO, CZ, GR, HU, PL, IT, PT, BR, ES, FR, DE, JP, UA).
Cada uno escribe sus ideas en el esquema de abajo a _staging/torre/cazador/parcial-{HOY}-<n>.json.
Despues 1 AUDITOR (Agent, model sonnet, esfuerzo alto) revisa CADA idea: evidencia real y verificable (url), escala bien medida, landing vista, comprador con plata, no duplica nuestras ofertas ni el banco, variantes de angulo realmente distinto, veredicto justo. Lo que falla vuelve al constructor y se corrige (regla 67), una ronda; lo que siga flojo baja a ROJO.

## Profundidad por idea (como investiga-oferta)
- Escala verificada: ads_library_search por page_id y por termino en varios paises; dias activo del anuncio MAS VIEJO aun activo (ad_delivery_start_time), cantidad de anuncios prendidos, cantidad de vendedores distintos, cantidad de paises. Anuncios recien creados (0-3 dias) NO son escala: buscar el mas viejo de esa oferta.
- Landing del competidor vista (firecrawl_scrape; sin creditos -> firecrawl-rotar.py, despues WebFetch/Playwright): precio, bumps/bonos, estructura. Anotar en "investigacion".
- Comprador con plata (duenos de casa, profesionales, padres, jubilados con ahorro, duenos de negocio).
- Mercado con CPM bajo nuestro (RO, CZ, GR, HU, UA, PT, JP segun la torre) donde no corrimos esa oferta.
- Veredicto: VERDE = anuncio vivo 30+ dias o 2+ vendedores, 10+ anuncios, landing vista, comprador con plata, mercado barato libre. AMARILLO = falta 1 de esos. ROJO = falta 2+ o pisa una oferta nuestra.

## Salida (obligatoria)
_staging/torre/cazador/candidatos-{HOY}.json = {"ideas":[...]} con:
{"id":"origen-slug","origen":"nosotros|otros|mias","pata":"a|b|c|mias","veredicto":"VERDE|AMARILLO|ROJO","vendedores":n,"categoria":"","nicho":"","mercados_sugeridos":["RO",...],
 "oferta_base":{"nombre":"","promesa":"","competidor":"marca/pagina publica o 'propio'","fuente":"url","anuncios_activos":n,"dias_activo":n,"gasto_estimado":null},
 "investigacion":{"precio":"","bumps":"","estructura":"","paises":["..."],"landing":"url"},
 "variantes":[{"angulo":"","nombre":"","promesa":"","subnicho":"","publico_con_plata":"","evidencia":"url o dato","puntaje":0}],
 "puntaje":0}
El puntaje lo calcula el script (= probabilidad de ganadora en %). 5+ variantes por idea. Si una idea ya existe en ideas.json, usar el MISMO id (se actualiza, conserva su estado).
Despues correr: `py -3 ~/herramientas/cazador_ofertas.py fusionar _staging/torre/cazador/candidatos-{HOY}.json` y `py -3 ~/herramientas/cazador_ofertas.py medir {HOY} <ruta de esta carpeta>`.
Terminar: 1 linea al diario 01-diario/{HOY}.md (append) con ideas nuevas, % VERDE y tiempo; "VEREDICTO-FINAL: LISTO (<n> ideas)" en estado.md de esta carpeta.
Privacidad: en markdown nunca nombres/handles de personas; solo marcas/paginas publicas de competidores.
- REHACER HOY: todas las ideas que ya estan en ideas.json con veredicto AMARILLO por defecto (las de la pasada manual 14/12, sobre todo Fenix/Studio Facile con 0-3 dias): verificarlas a fondo con el mismo id y darles veredicto real.
- PORTERO POR SCRIPT (fusionar rechaza solo): en el JSON de salida poner arriba "busquedas": <cantidad real de busquedas hechas en la Biblioteca/web> (minimo 60, cazador-config.json min_busquedas); por idea ajena oferta_base.fecha_mas_viejo (YYYY-MM-DD del anuncio vivo mas viejo), investigacion.landing (URL vista), dias_activo 30+ o vendedores 2+; cada variante con publico_con_plata y evidencia. Anuncio de 0-3 dias sin el mas viejo vivo = AMARILLO maximo. Lo rechazado queda en ideas.json ultima_corrida.rechazadas_portero: corregirlo y volver a correr fusionar una vez.
