---
type: nota
created: 2026-11-30
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
moc: moc-ofertas
source: "yo, sesion 2026-11-30 (ingenieria inversa pedida por Franco del chat donde 2 audios de WhatsApp se volvieron el molde aprobado de quiz, test-atasament-anxios RO)"
---

# Ingenieria inversa: quiz v3, de 2 audios al molde aprobado (2026-11-30)

## Punto clave
Hicieron falta 4 vueltas con Franco para llegar al molde, que ahora esta en la skill quiz-landing, seccion MOLDE APROBADO. Hubo 3 errores, y los 3 eran evitables:
- Primero se le mostro una version plana, sin el estilo pro.
- Se uso una metafora (la planta) en vez de un dato claro.
- Se llenaron pantallas con texto de relleno en lugar de crear ganas de comprar.
La proxima vez, el quiz sale en 1 vuelta si se copia el ejemplo vivo y se pasan los 6 filtros de abajo antes de mostrarlo.

## Lo que paso (vuelta por vuelta)
| Vuelta | Que pidio Franco | Que habia fallado | Causa de fondo |
|---|---|---|---|
| 1 | Aplicar los 2 audios | Funcionaba bien, pero los testimonios se veian de aficionado | Se busco cumplir el pedido, no que se viera pro |
| 2 | Testimonios pro | Salieron perfectos | Las tarjetas .tc (estrellas, avatar, check) |
| 3 | Pantalla 57% seca, la planta no tenia sentido; el resumen era relleno | Una metafora decorativa y un resumen de todas sus respuestas | Se lleno la pantalla en vez de buscar la emocion |
| 4 | El 57% era ambiguo; al final faltaba "necesito desbloquear el plan" | El porcentaje no decia "57 de 100 lo lograron"; el cierre no creaba la sensacion de que le falta algo | Se explico, pero no se hizo SENTIR la falta |

## Razonamiento que funciono (para reusar)
- **Un porcentaje solo no dice nada.** Hay que decir quien, cuantos, en cuanto tiempo y que lograron: "De 100 como vos, 57 lo lograron en 21 dias", con 3 resultados escritos como hechos.
- **Las ganas de comprar vienen de lo incompleto.** Se le da un paso gratis y util, se le muestran los titulos de lo que sigue y se esconde el detalle (borroso, con candado). Un contador "1 de 4" y el boton "Desbloquea" cierran la idea. Es la curiosidad de cuando falta una pieza.
- **Menos es mas en el resultado.** Una sola respuesta suya, la mas fuerte, ya hace que se sienta personalizado. Repetirle todas sus respuestas es friccion.
- **"No toques nada mas" se cumple al pie de la letra.** Se cambia solo lo que se pidio, con reemplazos puntuales en guardar_html.

## Errores de proceso y costo
- **Gemini dio 503 en 12 intentos.** Se perdieron minutos antes de pasar a Whisper. Regla: 2 errores 503 seguidos significan cambiar a Whisper enseguida.
- **curl de la tienda bloqueado por Cloudflare.** Se lee siempre con impultienda_leer_html en partes de 12k. No se prueba curl.
- **El chat llego a ~226k tokens.** Se leyo el HTML de ~46k caracteres varias veces. Conviene leerlo 1 sola vez a un archivo en _staging, editar ahi y publicar con reemplazos chicos.
- **No se probo en el navegador antes de mostrarlo.** El JS se probo con node, pero Franco fue el que encontro los problemas de estetica. Antes de mostrar hace falta una captura mobile y una miniatura.

## 6 filtros antes de mostrarle un quiz a Franco
1. Cada numero dice quien, cuantos, en cuanto tiempo y que lograron.
2. No hay metaforas ni imagenes decorativas sin sentido.
3. En el resultado no hay ningun bloque que solo repita sus respuestas.
4. Hay algo gratis y util, y lo demas esta visible pero bloqueado.
5. Los testimonios tienen el estilo .tc del molde.
6. Se reviso con captura mobile y miniatura.

## Accion aplicada
El molde quedo en CLAUDE.md (QUIZ), en la skill quiz-landing (MOLDE APROBADO), en modelar-oferta, en landing-constructor, en landing-auditor y en [[referencias-quizzes-ganadores-para-modelar]].
Pendiente: pasar al molde los quizzes activos (Alma Gemela RO y Numerele Ingerilor RO).
- 2026-12-10 (resolutor, orden de Franco por la torre): Alma Gemela RO NO se pasa al molde: su campana <ID> (cuenta francia) figura ACTIVA pero gasto solo 29-30/11 y 0 desde entonces (Graph en vivo). Se rehace solo si vuelve a gastar.
