---
type: nota
created: 2026-11-21
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-21 (lanzamiento Fegato Uomini 40+ IT)"
---

# Ingenieria inversa: lanzamiento Fegato Uomini 40+ IT (2026-11-21)

## Punto clave
La oferta salio completa, pero la mayor perdida de tiempo y tokens no fue crear: fue re-auditar por pasos que faltaban (jurado post-render, captura movil, sello de meta-auditor). Cada trabajador entrega ya con lo que su auditor va a pedir, y el auditor sella el mismo.

## Que se trabo y por que (causa raiz)
| Traba | Causa raiz | Arreglo aplicado (agente) |
|---|---|---|
| video-auditor reviso la tanda vieja | VIGENTES.json raiz apuntaba a la tanda anterior | creador-creativos copia VIGENTES a la raiz al cerrar; video-auditor solo audita esa |
| POSTERIOR dio CORREGIR: faltaba jurado y congruencia post-render | se corrieron solo sobre el guion | creador-creativos los corre sobre el render final en el mismo paso |
| Ganchos V1/V3 sin dolor: rehechos (~200k tokens, 15 min) | no se chequeo el cuadro 0-3 s antes del previo | creador-creativos verifica dolor en 0-3 s antes del PREVIO |
| landing-auditor CORREGIR: sin captura movil y pill -75% debajo del precio | el constructor no miro en 375 px | landing-constructor entrega captura movil del pais y precio nowrap |
| chequeo-lanzamiento rojo con meta-auditor APROBAR | APROBAR de un auditor reanudado por SendMessage no lo graba el hook; Claude no puede sellar por el auditor (bloqueo de supervision) | meta-auditor corre sellos.py el mismo al aprobar |
| Lectura de anuncios publicados vacia | IDs de borrador != consulta en vivo | leer en vivo con filtering campaign.id |
| 2 videos huerfanos imposibles de borrar | se subieron videos antes de aprobar la tanda; Meta no borra videos por API y la biblioteca pide SMS | meta-armador sube SOLO lo de VIGENTES.json aprobado |
| Conector de creativos "tool definitions changed" | conector cambio a mitad de sesion | rodeo: estado por ads_get_ad_entities; mejoras IA se releen al abrir el chat siguiente |

## Mejoras de velocidad y tokens para la proxima
1. Orden real: videos FINALES aprobados -> recien ahi subir a Meta (evita huerfanos y re-auditoria de meta).
2. Un solo meta-auditor por oferta, NUEVO (no reanudado), despues de la ultima edicion; sella el mismo.
3. Chats largos: este paso 175k. Al llegar a la etapa Meta con >120k, /orden y seguir en chat nuevo leyendo estado.md.
4. Cada trabajador corre la lista de su auditor antes de pedirlo (captura movil, jurado post-render, dolor 0-3 s): una vuelta de auditor menos por etapa.

## Resultado
Campana <ID> ACTIVE, 15 USD/dia, cuenta francia, 3 anuncios (1 aprobado, 2 en revision al cierre), arranca 2026-11-22 00:00 IT.
Relacionadas: [[ingenieria-inversa-lanzamiento-sueno-bebe-it-2026-11-20]], [[payload-dorado-anuncio-meta]].
