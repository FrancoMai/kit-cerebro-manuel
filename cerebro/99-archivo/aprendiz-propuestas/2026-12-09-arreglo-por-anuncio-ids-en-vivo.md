# Propuesta aprendiz 2026-12-09: arreglo por anuncio con IDs leidos en vivo

Accion: ADD (leccion) + UPDATE (herramienta arreglar-mejoras-ia.py y moldes). Recurrencia: 1ra vez de esta causa.

## Senal de deteccion
Tarea programada que corre un arreglo con --anuncio <ids> y verificacion final ROJO / codigo 1 porque un anuncio de la campana no estaba en la lista.

## Causa raiz
La lista de IDs se copio a mano en vez de leerse en vivo de Meta, y nadie conto lista = anuncios de la campana.

## Leccion (04-lecciones/2026-12-09-arreglo-por-anuncio-ids-leidos-en-vivo.md)
---
type: leccion
created: 2026-12-09
tags: [meta-ads]
status: propuesta
moc: pendiente
---
# Arreglo por anuncio: IDs leidos en vivo, nunca a mano
## Punto clave
Todo arreglo programado sobre anuncios saca la lista de IDs leyendo en vivo TODOS los anuncios de la campana o conjunto (o pasa --campana), y antes de programar cuenta lista = anuncios vivos. Lista copiada a mano = anuncio olvidado.
## Caso
Tarea de arreglo de mejoras IA armada con 7 IDs a mano; la campana tenia 8. El faltante siguio con mejoras IA prohibidas, verificacion ROJO. Se reprogramo solo con el faltante.
## Accion
1. Leer anuncios vivos de la campana por Graph API (effective_status != DELETED/ARCHIVED). 2. Generar el .cmd desde esa lectura. 3. Contar e imprimir N lista = N vivos; si difiere, no programar.

## Linea de INDEX
- Arreglo programado con --anuncio y un anuncio queda afuera -> IDs leidos en vivo de la campana (o --campana) y contar lista = vivos [[2026-12-09-arreglo-por-anuncio-ids-leidos-en-vivo]]

## Linea de checklist (meta-armador / meta-vigia, 2026-12-09)
2026-12-09 meta-armador: arreglo por anuncio = IDs leidos en vivo de toda la campana (o --campana); contar lista = anuncios vivos; nunca a mano. [[2026-12-09-arreglo-por-anuncio-ids-leidos-en-vivo]]

## Moldes a cambiar (salida de propagar-regla.py buscar arreglar-mejoras-ia)
- ~/herramientas/arreglar-mejoras-ia.py linea 52: `ap.add_argument("--anuncio", nargs="+", required=True)` -> grupo mutuamente excluyente `--anuncio` / `--campana ID` (con --campana lee GET /<camp>/ads?fields=id,effective_status y arregla todos los no DELETED/ARCHIVED; imprime "N anuncios vivos = N procesados"). Lineas 8-9 docstring: sumar `py -3 arreglar-mejoras-ia.py --campana ID --confirmar  (preferido: todos los anuncios de la campana)`.
- ~/herramientas/escala-vuelta.ps1 linea 37: texto "Arreglo: py -3 ...arreglar-mejoras-ia.py --anuncio ..." -> "Arreglo: py -3 herramientas/arreglar-mejoras-ia.py --campana <id> --confirmar".
- ~/herramientas/payload-meta.py linea 290: "ROJO antes de arrancar = arreglar-mejoras-ia.py --confirmar" -> "ROJO antes de arrancar = arreglar-mejoras-ia.py --campana <id> --confirmar (nunca IDs a mano)".
- ~/herramientas/chequeo-lanzamiento.py linea 79: "(arreglar con arreglar-mejoras-ia.py)" -> "(arreglar con arreglar-mejoras-ia.py --campana <id>)".
- .claude/agents/{meta-armador,meta-auditor,meta-vigia,analista-anuncios,clon-auditor,clon-extractor}.md linea 9-11 (bloque "MEJORAS IA, MECANICO"): sumar al final " Arreglo = arreglar-mejoras-ia.py --campana <id>; IDs a mano prohibidos."
- Patron viejo para `propagar-regla.py viejo`: "arreglar-mejoras-ia.py --anuncio" (solo en instrucciones de arreglo masivo; --anuncio sigue valido para 1 anuncio puntual con la cuenta hecha).
- Cerrar: `propagar-regla.py cerrar "arreglo por anuncio = IDs en vivo / --campana, contar lista = vivos"`.

## Nota
Hasta que exista --campana, el .cmd se genera desde la lectura en vivo y el arreglo del 2026-12-10 00:00 debe verificarse con `payload-meta.py vivo --campana <id>` = VERDE (8/8).
