# FICHA MAESTRA — <oferta> — <pais/idioma> — <fecha>
(Se copia a `_staging/<oferta>/ficha-maestra.md` al recibir "lanza X". Es la UNICA fuente: landing, ebook, videos y anuncios COPIAN de aca, nunca reescriben. Se llena en el orden de abajo; un paso sin su linea APROBADO no se da por hecho.)

## Campos bloqueados (los lee `verificar-ficha.py`; formato `clave: valor`)
nombre_franco: <texto literal que Franco dio en "lanza X", en su idioma; copiado de brief-franco.md; NUNCA se cambia sin Franco>
promesa_franco: <la promesa que Franco dio; si no dio ninguna, = nombre_franco>
nombre: <traduccion fiel de nombre_franco al idioma del mercado>
nombre_corto: <solo si len(promesa) > 60: resumen fiel de 3-7 palabras para tapa, producto y anuncios; vacio si no>
promesa: <traduccion fiel de promesa_franco al idioma del mercado; sin numero ni plazo que Franco no dio>
plazo: <el plazo que Franco dio; si no dio ninguno, escribir: ninguno>
idioma: <pl / es / ar ...>
moneda: <PLN / EUR / ...>
precio_front: <numero + moneda>
tachado_75: <precio / 0,25>
bumps_pre_compra: 5 (regla 58, D52, SIEMPRE 5, en el checkout; lista: <bump 1 · 2 · 3 · 4 · 5>)
postcompra: 4 upsells + 4 downsells (regla 58, D52; lista: <u1..u4 · d1..d4>)
paginas: <numero real de paginas del libro>
portada: <ruta del archivo de la portada principal; intocable una vez aprobada>
garantia: <texto exacto; oferta nueva = garantia de 7 dias (Franco, 2026-11-10), solo en la seccion garantia de la landing; va tambien en los anuncios>
estilo: <un estilo visual por oferta, ver identidad.md>

## Pasos en orden fijo (cada uno se marca al terminar con su auditor)
| # | Paso | Hace | Audita | Estado |
|---|---|---|---|---|
| 1 | Investigacion de mercado + oferta cerrada | oferta-investigador | congruencia-auditor | |
| 2 | Producto: promesa + nombre + portada (BLOQUEAN la ficha) | ebook-constructor (portada) | portada-auditor | |
| 3 | Ebook completo (usa la portada del paso 2) | ebook-constructor | ebook-auditor-previo / ebook-auditor | |
| 4 | Landing y tienda (copian promesa, nombre, portada, precios de la ficha) | landing-constructor | landing-auditor + evaluar-landing | |
| 5 | Videos y anuncios (gancho, cierre y copy copian la ficha; cierre = portada) | creador-creativos | video-auditor + jurado + congruencia-auditor | |
| 6 | Congruencia final de TODO contra esta ficha | — | congruencia-auditor + `verificar-ficha.py` | |
| 7 | Meta en PAUSA | meta-armador | meta-auditor | |
| 8 | Activar | solo con "lanza X" de Franco | meta-auditor | |

## Regla de cambio
Nombre y promesa NO se cambian: son de Franco (regla 2026-11-20). Primer paso de toda oferta: guardar su orden cruda en `brief-franco.md` y llenar nombre_franco/promesa_franco.
Si Franco cambia la promesa/nombre, o hay que cambiar el plazo o la portada DESPUES del paso 2: se cambia primero ACA, y la portada vieja se marca OBSOLETA (se anota en `estado.md` y el campo portada apunta a la nueva), se avisa a Franco al lado, y se rehacen landing/videos/anuncios desde la ficha. Nunca se corrige solo en un lugar.
