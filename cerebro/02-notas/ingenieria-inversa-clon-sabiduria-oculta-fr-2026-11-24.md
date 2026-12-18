---
type: nota
created: 2026-11-24
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-24 (clon S/O Francia, ingenieria inversa pedida por Franco)"
---

# Ingenieria inversa: clon Sabiduria Oculta Francia (2026-11-24)

## Punto clave
El clon salio activo el mismo dia (tienda EUR, 4 anuncios, 14 libros, A/B postcompra) aunque `duplicar_tienda` fallo por espacio. Costo: ~12 corridas de `claude -p`, 3 vueltas de clon-auditor (+1 final como subagente), 2+1 de meta-auditor. Las vueltas extra vinieron de 3 causas: precios copiados de otro clon y no del original vivo, mejoras IA no verificadas tras publicar, y el sello que solo nace si el auditor corre como subagente.

## Que se hizo (orden real)
1. Traduccion FR desde la tabla DE (1 corrida) y medios: 13 imagenes + 4 videos adaptando los scripts de DE (1 corrida, OCR limpio).
2. `duplicar_tienda` -> "No te alcanza el almacenamiento" (la copia mide TODOS los PDF de la cuenta; Recursos marcaba 167 MB/3 GB). Rodeo: `crear_tienda` + armado completo igual a Italia (1 corrida larga: 14 productos, landing HTML, 5 bumps, funnel 8 A + 4 A/B, Stripe copiado de DE por panel, pixel, 13 libros IA, portadas despues).
3. Libros I-II en frances de Franco: rclone a Drive (sin pasar por Franco) + entregable.
4. Meta directo (orquestador): campana + conjunto + 4 anuncios inline, miniaturas 1080x1920 a 0,1 s; catalogo quitado.
5. Auditorias y activacion; despues: mejoras IA, precios y texto del 5 en 1 corregidos.

## Errores y causa raiz
| Error | Costo | Causa raiz |
|---|---|---|
| duplicar_tienda sin espacio | rearmado completo (corrida mas cara) | plan Max 3 GB contado con PDF de 11 clones; no hay plantilla para crear desde cero |
| Precios EUR de bumps y postcompra distintos de Italia | 2 vueltas de clon-auditor | se copio precios-de.md (otro clon de ayer); Italia cambio precios el 24/11 y solo fija bumps |
| Texto "9,90 EUR" dentro de la descripcion del 5 en 1 | 1 vuelta | traductor arrastro un precio del clon DE; el original no escribe precio |
| Mejoras IA (enhance_cta, inline_comment) ausentes tras publicar | meta-auditor BLOQUEAR + re-revision de Meta | el borrador no las muestra y se activo sin releer el creativo publicado |
| Sello de clon-auditor no se genera por `claude -p` | chequeo-lanzamiento en rojo, 1 corrida extra | el gate lo escribe el hook SubagentStop: solo existe si el auditor corre como subagente (Agent) |
| "Pendientes" entregados como si fuera listo | Franco tuvo que corregir | se cerro con widgets postcompra y checkout FR sin leer |
| Worker de postcompra murio sin escribir nada | 1 corrida perdida | la sesion se corto; el prompt no pedia escribir avances parciales |
| Borradores NL de otro chat contados como sobrantes | 1 vuelta de meta-auditor | el auditor barre la cuenta sin distinguir creaciones de otros chats |

## Mejoras priorizadas (calidad > velocidad > tokens)
1. **Precios del clon = script contra el original VIVO** (`listar_productos` + `ver_markets` del original): copia que items tienen precio fijo y cuales convierten; nunca la tabla de otro clon. Evita 2 vueltas.
2. **Auditores de clon siempre como subagente** (Agent clon-auditor/meta-auditor, o `claude -p` que lance el Agent): asi nace el sello y chequeo-lanzamiento sale verde en la primera.
3. **Post-publicacion fija en el mismo paso de activar**: leer `advantage_plus_creative_enhancements` del creativo publicado; si faltan, prenderlas y publicar; escribir la linea META-VERIF solo con eso leido.
4. **Plantilla de tienda S/O lista para crear_tienda** (`_staging/sabiduria-oculta-plantilla/`: landing HTML con tokens, 14 productos con textos por idioma, mapa de funnel y precios del original vivo): con la cuenta llena, crear desde cero cuesta 1 script y no una corrida larga. Plan B estructural: pasar a Unlimited (50 GB) ya decidido para 2026-12-14.
5. **Barrido de precios escritos en textos** (grep de "€|$|zl|Kc" + numero en descripciones de productos y HTML) antes del auditor.
6. **Workers con avance en disco**: cada `claude -p` largo escribe su .md parcial cada paso, para no perder todo si se corta.
7. **meta-auditor filtra por creacion** (ids de estado.md), no por toda la cuenta.

## Pendiente de verificar (no visible por robot)
- Widgets fijos del postcompra A (botones, contador): ver postcompra-fr.md del clon.
- Recuadro de Stripe (Apple/Google Pay, Klarna) no se dibuja para firecrawl; tarjetas Visa/MC/Amex si.
