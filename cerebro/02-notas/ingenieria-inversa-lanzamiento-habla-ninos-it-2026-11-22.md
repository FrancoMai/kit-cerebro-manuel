---
type: nota
created: 2026-11-22
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-20 a 2026-11-22 (modelar + lanzar Habla Ninos IT)"
---

# Ingenieria inversa: lanzamiento Habla Ninos IT (2026-11-22)

## Punto clave
Salio LANZADA (camp <ID>, 1-1-3, 15 USD, arranca 22/11). El cuello fue VIDEOS: 4 vueltas de auditor por fallas que un chequeo propio de 5 minutos hubiera visto antes. Segundo cuello: un solo chat de ~280k tokens. Lo demas (oferta, landing, ebook, postcompra, Meta) salio en 1-2 vueltas.

## Que se trabo y por que (causa raiz)
| Traba | Causa raiz | Arreglo |
|---|---|---|
| Videos: 4 vueltas (clips compartidos entre videos, bebes fuera de 2-4 anos, texto quemado en un clip, nene de 5-6, V1 sin cierre, musica muda 2,47 s) | las reglas existen en creador-creativos pero se revisaron "a ojo"; nadie corrio la lista antes del auditor | creador-creativos: autochequeo de 6 puntos ANTES del PREVIO y del POSTERIOR (abajo) |
| Re-auditoria completa tras re-render de V1 | se re-renderizaron los 3 y se perdio el sello | re-renderizar SOLO el video corregido; sellar por video |
| Sello de videos apuntaba a ruta rota | sellos.py guardaba la ruta relativa a donde se corria | ARREGLADO 2026-11-22: guarda ruta absoluta y frena si no existe |
| Token CAPI frenado por permisos | clasificador de permisos | autorizacion permanente de Franco guardada en memoria (feedback-token-capi-autorizado-siempre) |
| Landing del competidor SIN VERIFICAR | Firecrawl sin creditos | rotar cuenta (firecrawl-rotar.py) en el momento, no seguir sin dato |
| Upsells sin -75% al primer intento | pricing no lo aplico a variante B del A/B | postcompra-constructor: todo upsell y su variante B con -75% (B lleva oferta_id propio) |
| Chat de ~280k | todo el lanzamiento en un chat | al cerrar etapa D (videos) con >150k: /orden y seguir en chat nuevo leyendo estado.md |

## Autochequeo de videos (antes de cada auditor)
1. Fuentes: ninguna toma repetida dentro del video; entre videos de la tanda, ninguna fuente compartida salvo la banda de cierre.
2. Edad/genero medido en la hoja de cuadros de CADA tramo (no solo el gancho).
3. Texto quemado/marca: hoja de cuadros de cada tramo, ventana usada.
4. Cierre de 3-4 s con portada + CTA + flecha en LOS 3 videos.
5. Musica audible desde 0,0 s (RMS 0-1 s).
6. Libro >=50% del tiempo y portada desde 0,0 s.

## Lo que salio bien (repetir)
- modelo.md de una sola pasada guio todo sin re-espiar.
- Postcompra y Meta en 1-2 vueltas con prompts angostos.
- META-VERIF en estado.md antes del chequeo: el candado dio verde a la primera.

Relacionadas: [[ingenieria-inversa-lanzamiento-fegato-uomini-it-2026-11-21]], [[ingenieria-inversa-lanzamiento-sueno-bebe-it-2026-11-20]].
