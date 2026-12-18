---
type: nota
created: 2026-11-24
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-24 (relanzamiento Fegato IT, orden de Franco)"
---
# Ingenieria inversa: relanzamiento Fegato IT (2026-11-24)

## Punto clave
Relanzar = 4 piezas (regla 1,5x, ticket, 2 videos del ganador, Meta en la misma campana). Salio completo y bien, pero lento y caro: ~230k tokens en el chat y ~1,6M en agentes. El 80 % del desperdicio fue el tramo de videos (4 reanudaciones, auditores perdidos, controles corridos antes del render final) y reportes largos de agentes leidos enteros por el orquestador.

## Que se hizo (orden real)
1. Datos: Meta por anuncio (1 ganador de 3) + Impultienda (ticket 24,20 vs front 21,84 = 1,1x). 2 llamadas: bien.
2. Regla TICKET MINIMO 1,5x en CLAUDE.md + memoria.
3. En paralelo: postcompra-constructor (precios + 3 bumps + 5 post-compra) y creador-creativos (2 videos).
4. Ticket: APROBAR en ronda 3, ticket esperado 39 EUR (2,2x). Una sola tirada: bien.
5. Videos: PS-5 aprobado; PS-4 necesito 5 renders y 4 reanudaciones.
6. Meta: misma campana, 2 perdedores borrados, 2 nuevos, 15 USD. Bien al primer intento.
7. Cierre: 2 controles quedaron "SIN VERIFICAR" y se pasaron a Franco (error).

## Errores y causa raiz
| # | Error | Causa | Arreglo aplicado |
|---|---|---|---|
| 1 | creador-creativos cerro 4 veces con el auditor hijo corriendo; el veredicto se perdio | lanzaba el auditor en segundo plano y terminaba el turno | auditor hijo SIEMPRE en primer plano; no cerrar con hijos vivos |
| 2 | jurado y congruencia corridos antes del render final: invalidos, otra vuelta | no se compara hora del control vs hora del mp4 | regla: todo control posterior al ultimo render (comparar mtime) |
| 3 | video-auditor bloqueo por reusar clips, cosa que Franco autorizo | el prompt del auditor no traia las autorizaciones | toda orden/autorizacion de Franco va escrita en el prompt del auditor y en la tabla |
| 4 | gancho con planos que no coincidian con la voz; paginas <2 s | sin autochequeo antes del auditor | autochequeo previo: cada palabra del gancho = su plano; paginas 2-7 s |
| 5 | congruencia bloqueo por falta de brief-franco.md (oferta vieja) | ofertas previas al 2026-11-20 no lo tienen | en RELANZAR el orquestador crea el brief con la orden del dia antes de los agentes |
| 6 | yo lance un video-auditor y un congruencia-auditor duplicados mientras el creador tenia los suyos | apuro por cerrar | un solo dueno por auditoria: o el trabajador o el orquestador |
| 7 | meta-armador no puede lanzar meta-auditor (no tiene la herramienta Agent) | diseño | lo lanza el orquestador apenas vuelve el armador |
| 8 | auditor dejo SIN VERIFICAR (pixel, mobile, IN_PROCESS) y se paso a Franco | orquestador delego el cierre | leccion [[2026-11-24-controles-sin-verificar-los-cierra-el-orquestador]] |
| 9 | un agente borro con rm una carpeta propia | regla 2 no en su prompt | recordatorio "nunca rm" en prompts de agentes de video |
| 10 | "19,99 EUR" de Franco era MAS caro que el vivo (19,90) | Franco recordaba el precio en USD | leer precio vivo antes de aplicar; si la orden es "bajar", bajar de verdad y avisar en 1 linea |
| 11 | test A/B pausado viejo bloquea reusar su producto en post-compra | limite de Impultienda | antes de rearmar la escalera: listar tests y usar productos nuevos si hay test pausado |
| 12 | start_time de un conjunto ya iniciado no se edita | limite de Meta | reusar campana = arranca en el momento; aceptado |

## Tokens: donde se fueron y como ahorrar
- Reportes de agentes de 40-80 lineas leidos enteros x 12 vueltas. Pedir SIEMPRE: "devolve maximo 10 lineas: veredicto, rutas, IDs, 1 pendiente".
- Cada notificacion "esperando su trabajo" generaba un turno con respuesta a Franco. Ante notificacion interina: no responder nada largo.
- Un solo agente de video para 2 videos: PS-5 esperaba a PS-4. Mejor 1 agente por video en paralelo.

## Lo que salio bien (repetir)
- Diagnostico en 3 llamadas (Meta por anuncio + Impultienda ventas + productos).
- Reusar campana con el ganador intacto: aprobacion de Meta en minutos, aprendizaje del pixel conservado.
- Patron ganador escrito en un archivo antes de guionar ([[patrones-ganador]] en _staging de la oferta).
- Ticket subido sin tocar landing: 1,1x -> 2,2x esperado (medir el 2026-11-26).

## Receta RELANZAR (para la proxima)
Ver skill lanzar-oferta, seccion "MODO RELANZAR".
