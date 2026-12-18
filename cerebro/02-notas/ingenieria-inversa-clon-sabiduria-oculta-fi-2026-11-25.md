---
type: nota
created: 2026-11-25
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "sesion 2026-11-25, _staging/oferta-sabiduria-oculta-fi/estado.md y logs"
---
# Ingenieria inversa: clon Sabiduria Oculta JP -> Finlandia (2026-11-25)

## Punto clave
Orden 07:28 AR -> Meta programada 09:01 -> auditores 09:10 (~100 min, 13 corridas claude -p, 1 vigia, 0 rechazos de Meta).
Lo que costo tiempo y tokens: worker jefe que se corto antes de auditar, Gemini sin cupo para los libros, el chequeo-lanzamiento que no reconoce clones y 8 B post-compra que duplicar_tienda deja sin poder borrar.

## Linea de tiempo
- 07:28 orden; 07:30 worker-libros + worker-clon (molde JP adaptado con sed).
- 07:32 traduccion OK; 07:36 cobro+pixel+UTMIFLOW OK; 08:01 tienda; 08:06 imagenes+videos+OCR OK; 08:40 libros: Gemini 429 en 11 claves -> traduccion Claude (10 agentes).
- ~09:01 Meta publicada (start 26/11 00:00 Paris), worker jefe termina SIN auditores.
- 09:05 meta-auditor APROBAR; clon-auditor CORREGIR ({{ page.title }} visible + 8 B sueltas). 09:10 re-chequeo: page.title OK, 8 B imposibles de borrar (reportado a Impultienda).
- +15 min vigia: 4/4 ACTIVE, 0 rechazos.

## Errores y causa raiz
1. Worker jefe `claude -p` dijo "sigo cuando esten los videos" y despues no siguio ni corrio auditores. Causa: un claude -p muere al responder. Franco no vio agentes en el panel y pregunto si se estaba trabajando.
2. Espera del chat principal con pgrep (no existe en Git Bash): salio al instante.
3. Libros por Gemini: cupo agotado (429 x11) a la manana; se perdio ~1 h antes de pasar a Claude.
4. chequeo-lanzamiento en rojo para clones (pide sellos de oferta nueva).
5. duplicar_tienda copia las B de post-compra sin sus tests; al crear tests nuevos quedan 8 B sueltas que ni panel ni conector borran.
6. `{{ page.title }}` literal en landings duplicadas (viene del original).

## Mejoras (aplicadas en la skill clonar-oferta)
- Prompt del worker jefe: prohibido cerrar sin escribir AUDITORES-X y META-X: ACTIVA; auditores dentro del worker.
- Chat principal espera con `until grep` sobre estado.md; avisa a Franco en 1 linea que los procesos corren aparte (no se ven en el panel).
- Libros: chequear cupo de Gemini con 1 llamada; si da 429, traduccion Claude en paralelo desde el minuto 1.
- Tests A/B tras duplicar: crearlos REUSANDO las B copiadas si el conector lo permite; si no, aceptar las B sueltas como AVISO (no visibles al cliente), no gastar vueltas en Chrome.
- Grep `{{` en la landing publica en el barrido previo al auditor.
- Pendiente de herramienta: chequeo-lanzamiento.py debe aceptar el sello de clon (origen: en estado.md).
