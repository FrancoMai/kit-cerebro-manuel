---
type: nota
created: 2026-11-26
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "Claude, sesion 2026-11-26 (lanzamiento modelado Ieslea de Craciun RO)"
---
# Ingenieria inversa: lanzamiento Ieslea de Craciun RO (2026-11-26)

## Punto clave
Salio LANZADA en una sesion (3/3 anuncios aprobados, chequeo verde), pero con 3 vueltas en landing, 3 en videos y 2 en postcompra.
Casi todo el retrabajo vino de 4 causas evitables: libros IA que se generan tarde y pisan portadas, textos fijos del checkout,
musica de V2/V3 sin medir antes del auditor, y un auditor que pidio algo contra la regla 71. El chat llego a ~337k tokens.

## Que salio bien (repetir)
- Paso M con UN modelo-espia y modelo.md corto: guio oferta, ganchos y bumps sin copiar texto.
- Tandas paralelas B / B2 / D despues de la portada aprobada.
- Sellos por pieza: no se reauditaron ebook, portada ni oferta.
- meta-armador dejo META-VERIF y registro-pruebas en el mismo paso: meta-auditor APROBAR en 1 vuelta.
- meta-vigia en segundo plano: 3/3 ACTIVE sin intervencion.

## Errores y causa raiz -> arreglo
| Error | Vueltas | Causa raiz | Arreglo para la proxima |
|---|---|---|---|
| Libros IA de bumps/postcompra en "generando" al auditar la landing | +1 landing | landing-constructor no tiene `impultienda_generar_ebook`; se lanzo despues | El ORQUESTADOR dispara los 13-16 libros IA (estilo collage) apenas se crean los productos, en paralelo con todo; reponer portadas en el mismo paso |
| Generar libro IA piso portadas de bumps y bonos | +1 agente | leccion 2026-11-14 conocida, no estaba en el prompt | Prompt del que genera: "guardar URL de portada antes, reponer despues, verificar 1 por 1" |
| Aviso fijo del checkout "Vei primi produsul..." y "il primesti pe e-mail" | +1 landing | pre-vuelo de textos fijos no se hizo al inicio | En el PRIMER prompt del landing-constructor: `disenar_checkout ocultar_ayuda_email=true` + telefono/direccion off + grep de "e-mail" en el HTML |
| Musica V2/V3 a <18 dB de la voz | +1 video | mezcla con base de MV por defecto; earshot corrido despues | Base MV 0,035 en mezclar.py para guiones con voz suave; earshot de TODOS antes del auditor, y re-earshot si se remezcla (JSON mas viejo que el mp4 = invalido) |
| Jurado V2 AJUSTAR (palabra clave mal pronunciada, clip de oveja, tono) | +1 video | voz no transcripta frase por frase al generarla; clip elegido por tema y no por accion | Transcribir cada frase al generarla (faster-whisper); palabra del producto en el idioma = frase regenerada si no aparece literal |
| postcompra-auditor pidio sacar el juego a los downsells | +1 auditor | auditor con criterio viejo | Regla 71 en el prompt del auditor: "upsell Y downsell llevan juego; CLAUDE.md manda" |
| Subagente uso rm en su temporal | - | prompt sin PROHIBIDO rm | Todo prompt de trabajador: "PROHIBIDO rm/del; temporales en scratchpad" |
| Subagentes no pueden lanzar auditores | - | limite del harness | Ya en la skill: auditores los lanza siempre el orquestador |
| Firecrawl sin creditos para ver la landing desde RO | - | cuenta agotada | `firecrawl-rotar.py` ANTES de la etapa B, no al necesitarlo |
| Chat ~337k tokens | - | todo en un solo chat, reportes largos de agentes | Reportes de agentes 4-6 lineas; salida a archivo; estado.md como unica memoria |

## Orden optimo (proxima oferta)
1. Pre-vuelo unico: grep de numeros en CLAUDE.md del disco, saldo APIMart, Firecrawl rotado, cuenta francia.
2. M modelo-espia -> A oferta + congruencia -> 2b portada.
3. Tanda: landing (prompt con checkout fijo, carrusel, recorte) | ebook | guiones + auditor previo + jurado | productos 5+4+4.
4. Apenas existen los productos: orquestador genera libros IA collage + repone portadas + portadas postcompra APIMart (una tanda).
5. Render con earshot de los 3 -> video-auditor posterior una sola vez.
6. postcompra-auditor (con regla 71 en el prompt) + landing-auditor en la misma tanda.
7. meta-armador -> meta-auditor -> chequeo verde -> activar -> meta-vigia.
Meta estimada: landing y videos en 1-2 vueltas, sin agentes de arreglo sueltos.

Relacionadas: [[ingenieria-inversa-lanzamiento-manifestacion-oculta-it-2026-11-25]] [[ingenieria-inversa-lanzamiento-rodilla-it-2026-11-22]] [[2026-11-14-generar-ebook-pisa-portada-del-producto]]
