---
type: nota
created: 2026-11-17
tags: [meta-ads, ofertas]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-17 (Franco)"
---

# Ficha de lanzamiento vigente (fuente unica)
- 3 BONOS EXACTOS (Franco, 2026-12-10, regla dura; metodo Luca D30+ manda sobre D8 "2 a 4"): toda oferta NUEVA o MODELADA lleva EXACTAMENTE 3 bonos gratis (ni 1, ni 2, ni 4, ni 5), cada uno con portada de libro, valor tachado + GRATIS, y 1 <img> por bono en el bloque 8. Modelar no copia la cantidad del competidor. Bono que sobra de duplicar_tienda se convierte en uno de los 3, nunca se borra dejando 2. Menos o mas de 3 = ROJO/BLOQUEAR (chequeo-lanzamiento.py compuertas). Clones: copian el original. [[2026-12-10-landing-con-1-bono-en-vez-de-3]]

## Punto clave
Un solo lugar con los parametros de "lanza X". Si la skill, un agente o una nota dicen otra cifra, manda ESTA ficha. Franco la cambia con una frase; Claude actualiza SOLO este archivo (y la memoria), nunca 6 sitios.

## Parametros (Franco 2026-11-17, "por ahora, hasta que yo diga lo contrario")
- Estructura: 1 campana, 1 conjunto, 3 anuncios (1-1-3). Videos: tour, negaciones+dolor, PS clasico. Portada del libro en la mitad de pantalla desde 0,0 s.
- Presupuesto: 15 USD por dia por campana. Esto reemplaza 1-1-5 y los 25 USD de D32/D35 y de las skills/agentes viejos.
- Cuenta Meta (Franco 2026-12-18): oferta nueva/modelada/clon = TESTEOS GLOBAL act_<CUENTA_META> (max 10 nuevas por dia; la 11 espera al dia siguiente); Sabiduria Oculta = ESCALA GLOBAL S/O act_<CUENTA_META>; escalas = ESCALA Winners act_<CUENTA_META>; la da cuenta-del-dia.py; Graph API. CP CEREBRO y CP CEREBRO 2 deshabilitadas. Pais: Rumania primero (Franco 2026-11-26, reemplaza Italia de D41) o lo que mande Franco.
- Armado de anuncios: [[payload-dorado-anuncio-meta]] (un paso, lista unica de 15 items sobre lo PUBLICADO; hora = zona de la cuenta).
- Pagina de Facebook e Instagram: SIEMPRE Create True Life (page_id <ID>; Sabiduria Oculta: su pagina <ID>) (Franco 2026-12-18; Good Living Today <ID> y Good Life Today <ID> nunca mas), sin instagram_user_id (Instagram sale con la pagina de FB), para toda oferta y pais.
- 5 order bump pre-compra + 4 upsells + 4 downsells (regla 58, D52, Franco 2026-11-25). Postcompra HTML con juego y A/B (regla 71).
- Precios: los fija Claude (D5). Escalar/apagar: D32-D34 y D38.

## Franco solo hace UNA cosa: "lanza X"
- NO se espera su veredicto de videos antes de subir a Meta. La calidad la atrapa `video-auditor` (musica audible pero baja, gancho no repetido, B-roll coherente con la oferta, cuenta correcta, 6 compuertas, regla 64).
- Sin estado BLOQUEADO ni "parar y terminar": si algo falla se cambia de enfoque y se sigue hasta LANZADA.
- Franco se consulta solo por plata fuera de esta ficha, marca o algo irreversible (regla 12).

## Auditar una sola vez (sellos)
- Cada pieza aprobada se sella en `_staging/<oferta>/sellos.json`: pieza, veredicto, fecha, huella.
- Huella = hash del archivo/carpeta (o id externo con --ext). El cierre compara sellos: solo se reaudita lo editado DESPUES del sello.
- Prohibido decir "no revise el checkout" de algo sellado: se cita el sello.
- Herramienta: `py -3 ~/herramientas/sellos.py sellar|verificar|ver <oferta> [pieza veredicto rutas]`.
- Mejoras IA de Meta (Franco 2026-12-02): SOLO inline_comment (2026-12-05: enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), genera standard_enhancements); multianunciante, Secuencia y Lo mas destacado del sitio PROHIBIDOS. Mecanico: crear solo con meta_ads.py (blindado) y cerrar con `py -3 ~/herramientas/payload-meta.py vivo --campana <id>` en VERDE.
