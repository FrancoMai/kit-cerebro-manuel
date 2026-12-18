---
type: nota
created: 2026-11-27
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
moc: moc-ofertas
source: "yo, sesion 2026-11-27 (ingenieria inversa pedida por Franco con 'hacela': analisis de 3 quizzes competidores + paso del quiz de Test apego ansioso RO a una sola landing, v1 y v2)"
---

# Ingenieria inversa: quiz en una sola landing (Test apego ansioso RO, 2026-11-27)

## Punto clave
Franco aprobo la v2 como "excepcional": 9 preguntas, 12 toques, auto-avance, 10 imagenes unicas, FOMO, todo en una landing. Se llego en 2 vueltas (v1 larga y lenta -> v2) y ~670k tokens de agentes. Con la skill quiz-landing como esta hoy, la herramienta recorrer-quiz.js y las compuertas de abajo, la proxima sale en 1 vuelta.

## Que paso y cuanto costo
| # | Error / friccion | Costo | Causa raiz | Mejora aplicada |
|---|---|---|---|---|
| 1 | firecrawl_interact se colgo recorriendo quizzes (2 timeouts + limite de 2 trabajos) | 3 llamadas perdidas | Quizzes largos superan su tope de 300 s | Quizzes ajenos o propios: Chrome de trabajo + `~/herramientas/chrome-trabajo/recorrer-quiz.js` desde el inicio |
| 2 | El recorredor se armo en 5 vueltas (multiple, clics, texto vacio) | ~40k tokens | No existia herramienta | Guardado como recorrer-quiz.js (multiples, datos, consentimiento, para en el pago) |
| 3 | Paywall de Lasta en blanco para visitante automatico | 1 intento | Bloqueo anti-bots | 1 intento y SIN VERIFICAR, no insistir |
| 4 | Skill quiz-landing nacio disparandose con "lanza X" | 1 correccion de Franco | Descripcion sin palabra de activacion | Solo con "con quiz" (leccion 2026-11-27-skill-opcional...) |
| 5 | v1 copio el largo del competidor: 19 preguntas, 26 pantallas, carga 32 s, imagenes repetidas | v2 entera (~134k) | La skill no tenia tope de largo, compuerta de imagenes unicas ni medicion en red lenta | Seccion CORTO, RAPIDO Y CON FOMO (7-9 preguntas, auto-avance, imagenes unicas, medir 4G) |
| 6 | Meta "<1 s en 4G" imposible | 1 promesa no cumplida | El servidor de Impultienda tarda 0,5-1,2 s solo en responder | Meta realista: pagina <0,6 s tras la respuesta; medir servidor y pagina por separado |
| 7 | Anuncios decian "7 preguntas" con quiz de 19 | 1 vuelta de creativos | Mi orden al agente dijo "copia identica" y piso la regla de cifras | Al cambiar el quiz, las cifras del copy se toman del quiz publicado en el MISMO paso |
| 8 | Downsells D2/D3 con el mismo precio que su upsell (venia del lanzamiento) | 1 arreglo aparte | Nadie comparo los 8 precios entre si | Compuerta: 8 precios distintos y cada downsell < su upsell (postcompra-auditor) |
| 9 | Arranque la ingenieria inversa junto con los arreglos | 1 freno de Franco | Pedido mixto tomado como orden de todo junto | Fue pedido puntual de Franco por esta vez (2026-11-27): no es regla |
| 10 | Chat de ~276k tokens | Relectura cara en cada turno | Analisis + reglas + 2 migraciones en un solo chat | Chat nuevo por etapa grande (ya era leccion, otra vez no se aplico) |

## Lo que salio bien (se repite)
- Recorrer los quizzes pantalla por pantalla hasta el pago: salio la psicologia real (puentes, carga, diagnostico, oferta), no solo la portada.
- Reusar el MISMO agente con SendMessage para la v2 y los arreglos: ya tenia el contexto (v2 costo 134k vs 376k de la v1).
- Las imagenes de la v2 salieron de las ya hechas: 0 USD de APIMart.
- Cambiar el destino de anuncios activos con creativo nuevo en el MISMO anuncio: sin perder datos, Meta aprobo los 3.

## Proceso optimo para el proximo "lanza/modela X con quiz"
1. Leer quiz-landing (ya trae molde, psicologia, compuertas). No buscar quizzes de referencia.
2. Plan del quiz en quiz.md: 7-9 preguntas, cada una con emocion o dato; tabla pregunta -> imagen unica ("que muestra, que emocion").
3. Un solo agente arma quiz + venta en un HTML; mide con red 4G lenta (servidor y pagina) y recorre con recorrer-quiz.js antes del auditor.
4. Copy de anuncios: cifras sacadas del quiz publicado.
5. Postcompra: 8 precios distintos, downsell < upsell, antes de publicar.
6. Chat por etapa: oferta+portada / tienda+quiz / libro / videos / Meta.

APRENDIZAJE: una herramienta que se arma a mano dos veces se guarda en ~/herramientas en el mismo dia; y la orden al agente nunca debe pisar una regla de congruencia ("copia identica" no aplica a cifras que cambiaron).

## Relacionado
- [[referencias-quizzes-ganadores-para-modelar]]
- [[ingenieria-inversa-lanzamiento-test-apego-ansioso-ro-2026-11-27]]
- [[2026-11-27-quiz-corto-rapido-con-fomo-no-copiar-largo-del-competidor]]
