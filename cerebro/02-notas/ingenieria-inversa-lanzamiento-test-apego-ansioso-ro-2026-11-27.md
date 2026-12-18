---
type: nota
created: 2026-11-27
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-26/27 (ingenieria inversa pedida por Franco del lanzamiento modelado Test de apego ansioso RO, formato quiz)"
---

# Ingenieria inversa: lanzamiento modelado Test de apego ansioso RO (quiz) (2026-11-27)

## Punto clave
Salio LANZADA en ~2 h (camp <ID>, 3 ads aprobados sin rechazos), pero con ~35 agentes y el chat a ~390k tokens. 13 vueltas de auditor se fueron en fallas que un primer prompt bien armado evitaba. Las 10 mejoras de abajo van al primer prompt de cada agente.

## Lo que salio bien (repetir)
- Paralelo real: tienda, libro y guiones a la vez apenas la oferta y la portada tuvieron APROBAR.
- Sellos por pieza: nada aprobado se reaudito entero; las re-auditorias fueron "verifica SOLO lo cambiado" (30-60 s cada una).
- Stripe se conecto con "Copiar de otra tienda" (sin login): 0 pasos de Franco.
- Vigia: 3/3 ACTIVE en <15 min, 0 rechazos (UTM, emojis y mejoras IA desde el borrador).

## Errores y su costo (causa raiz -> arreglo)
| # | Error | Vueltas/costo | Causa raiz | Arreglo para la proxima |
|---|---|---|---|---|
| 1 | Ticket proyectado 1,2x (regla 1,5x) | 1 vuelta oferta (~230k) | El investigador no recalcula el AOV ni chequea que cada bump no repita el principal | Primer prompt de oferta-investigador: "calcula el AOV con tomas de S/O; si <1,5x rehace antes de entregar; ningun bump repite una semana del principal" |
| 2 | Quiz no existe dentro de tienda clasica por conector | 1 agente extra | `crear_quiz` crea una TIENDA quiz aparte; publicar exige un embudo activo (solo por panel) | Plan fijo: tienda clasica (venta) + tienda quiz (Europe/Paris, embudo minimo por panel, botones Link externo a la landing ?nivel=) |
| 3 | landing-constructor no tenia tools de quiz, pixel ni Meta | 1 agente extra (~260k) | El especializado tiene lista de tools cerrada | Quiz, pixel+CAPI, UTMIFLOW y token Clarity van a UN general-purpose desde el inicio, en paralelo a la landing |
| 4 | Bono fantasma creado por la IA de Impultienda, imposible de borrar | 2 agentes (libro + portada) | La IA de la tienda agrega bonos solos | Al crear la tienda: listar_productos; todo bono extra se convierte en bono real en ese mismo paso (libro collage + portada + bloque landing) |
| 5 | Carrusel con receta propia (translateX) | 1 vuelta landing | El prompt decia "carrusel automatico", no la receta | Primer prompt: "receta EXACTA de procedimiento-carrusel-automatico-landing.md (car+trk, SEG=34)" |
| 6 | "Ghid digital, il primesti imediat" en landing + valor de bonos distinto landing/checkout | misma vuelta | Leccion Tarot (6) no llego al prompt | Ya estaba en la skill: copiar la leccion literal al prompt |
| 7 | Paginas del video deslizandose (SLX) | 1 re-render completo (~150k) | render-ta.py se copio de render-ro.py (Rugaciuni RO) con el deslizamiento | Autochequeo antes del video-auditor: hoja de cuadros a 4 fps en cada cambio de pagina; `render-ro.py` tiene la misma falla |
| 8 | Postcompra: auditor pidio sacar juego a downsells | 1 vuelta inutil | Nota vieja contradecia la regla 71 | Corregido el procedimiento (downsell CON juego) |
| 9 | "-{discount}%" -> "-75%%" | 1 vuelta + re-subida 9 paginas | El token ya trae % | Plantilla postcompra: "-{discount}" sin % (en el prompt del constructor) |
| 10 | Copy "2 minute" vs quiz "1 minut"; "⭐⭐⭐⭐⭐ 5/5" en la descripcion | 1 vuelta congruencia | El molde del payload dorado trae calificacion; nadie cruzo cifras | Copywriter: cruza TODA cifra con quiz/landing publicados; descripcion sin estrellas en oferta nueva |
| 11 | APROBAR del video-auditor no grabado | 1 auditor extra | El hook no lo registro en la vuelta 2 | Despues de cada auditor correr chequeo-lanzamiento.py (ya era leccion Tarot 1): se hizo tarde |
| 12 | Earshot quedo viejo tras re-render | 1 corrida manual | El re-render no reescribe el earshot | Re-render = re-earshot en el mismo agente (leccion Ieslea 3) |
| 13 | Quiz "seco" sin imagenes (correccion de Franco) | 1 agente | Nadie definio lo visual del quiz | Quiz de oferta nueva = 1 imagen congruente por pantalla (tabla pregunta->imagen) + colores de la paleta, en el armado inicial |

## Tokens
- El chat orquestador llego a ~390k: los reportes de agentes eran de 15-40 lineas (pedidos de 5-6). Regla: el prompt termina con "reporte <=6 lineas; el detalle a archivo".
- Los auditores re-leian archivos completos ya sellados; las re-auditorias angostas costaron 1/3.
- Un chat por etapa grande (oferta+portada / tienda+quiz / libro / videos / Meta) habria evitado los 390k (ya era mejora bebe IT 1, no se aplico).

## Velocidad
- Camino critico real: oferta (2 vueltas) -> portada -> libro (35 min) -> videos (render 35 min + re-render 10 min). La tienda nunca fue cuello de botella.
- El quiz visual y el bono fantasma se resolvieron al final: hechos al inicio no suman tiempo.

APRENDIZAJE: en ofertas con quiz, el quiz es la primera pantalla que ve el cliente: se arma con imagenes y paleta desde el dia 1 y todas sus cifras (preguntas, minutos) se copian a los anuncios desde el quiz publicado, nunca al reves.
