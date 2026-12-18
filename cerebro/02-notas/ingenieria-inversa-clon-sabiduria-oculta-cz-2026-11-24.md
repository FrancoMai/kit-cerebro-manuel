---
type: nota
created: 2026-11-24
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-23/24 (clon S/O Chequia, ingenieria inversa pedida por Franco)"
---

# Ingenieria inversa: clon Sabiduria Oculta Chequia (2026-11-23/24)

## Punto clave
El clon salio completo y activo (tienda CZK, 4 anuncios, A/B postcompra, 13 libros + principal), pero costo 22 corridas de `claude -p`, 3 vueltas de clon-auditor y 3 de meta-auditor, y un chat de ~270k. Casi todo el desperdicio vino de UNA causa: los subagentes no tienen los conectores de Impultienda y Meta. Arreglando eso y armando Meta "a la primera" el proximo clon baja a ~1/3.

## Que se hizo (orden real)
1. Extractor (diff contra GR) -> traduccion + precios (1 USD = 22,2 CZK en vivo) -> 13 imagenes editadas con PIL -> 4 videos con OCR limpio.
2. Tienda duplicada, Impul Pay CZK, Europe/Paris, 1 pixel + CAPI, 13 libros IA, portadas despues (orden correcto, 0 portadas pisadas).
3. A/B postcompra: A literal 8/8, B 4/4 con precio mayor y juego "caja tocable".
4. Meta: 1-1-4 (como el original), activada a 15 USD. Libro I-II de Franco cargado al dia siguiente (Drive por rclone + cargar_entregable tipo ebook).

## Errores y su costo
| Error | Costo | Causa raiz |
|---|---|---|
| Agentes (general-purpose, meta-armador) crearon 0 anuncios | 2-3 corridas perdidas | sin herramientas `ads_*` en el subagente |
| clon-auditor dejo puntos "SIN VERIFICAR" | 1 vuelta extra | sin conector Impultienda; tuvo que ir por `claude -p` |
| Texto legal de Whop marcado como defecto | 1 vuelta extra | el auditor no miro si el ORIGINAL lo tiene igual |
| Meta: falto prefijo "PS - ", 2 mejoras IA, miniaturas 160 px | 2 vueltas de meta-auditor | el armado no corrio el checklist fijo antes de auditar |
| start_time 03:38 en vez de 00:00, no editable (error 1487057) | aceptado | conjunto creado sin start_time de manana 00:00 |
| `claude -p` en segundo plano con ruta relativa | 1 corrida | salida a ruta relativa |
| Libro principal pedido "para manana" | 1 sesion extra de carga | no se pidio en el primer mensaje |
| `cargar_entregable` tipo producto vs ebook | casi error | el principal es `ebook_ia`: va `tipo: ebook` |

## Mejoras (aplicar desde el proximo clon)
1. **Todo lo que toca Impultienda o Meta va por `claude -p --allowedTools "mcp__claude_ai_Impultienda,mcp__claude_ai_Facebook_Ads,ToolSearch"`, nunca por Agent.** Salida a ruta ABSOLUTA y respuesta pedida en <=5 lineas.
2. **Meta en UNA corrida con checklist incorporado:** nombre "PS - ads N <oferta> <pais> dd/mm/aa", start_time manana 00:00 hora de la cuenta, enhance_cta + inline_comment, miniatura = cuadro a 0,1 s (portada) en alta, sin catalogo, UTM. Autochequeo por lectura antes de llamar a meta-auditor.
3. **Auditores con regla "si el original lo tiene igual = AVISO, no falla"** y con conector desde la primera vuelta (por `claude -p`).
4. **Libro del mercado: pedirlo en el primer mensaje.** Carga: rclone a carpeta Drive, `rclone link`, firecrawl para ver que abre sin sesion, `cargar_entregable` tipo ebook.
5. **Chat del orquestador <150k:** relays de 5 lineas, el detalle a `estado.md`; no leer outputs largos al chat.
6. **Plantillas de imagen de S/O** (base sin texto + cajas) para el siguiente clon: CZ ya rehizo 13 a mano.

## Medicion objetivo para el proximo clon
<=8 corridas, 1 vuelta de cada auditor, chat <150k.
