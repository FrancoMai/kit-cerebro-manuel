---
type: nota
created: 2026-11-30
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-30 (Franco pidio ingenieria inversa del chat)"
---

# Ingenieria inversa: modelado "Numerele Ingerilor" RO con quiz (2026-11-30)

## Punto clave
Salio LANZADA (camp <ID>, CBO 15 USD, inicio 01/12, <tienda>.impultienda.ar), pero Franco encontro 4 fallas DESPUES de "lanzada" (mejora IA de destino prendida, copy con emoji/oferta en titulo, B6 sin portada, bonos con emoji). Causa comun: la regla estaba en notas, pero los moldes decian otra cosa y ningun script media lo publicado. Arreglo: compuertas mecanicas en payload-meta.py y chequeo-lanzamiento.py.

## Que paso (en orden)
1. Trabajador `claude -p` denegado por el clasificador: todo se hizo en el chat con agentes; el chat llego a ~325k y se compacto.
2. Ruta `~` fallo en PowerShell: usar `$env:USERPROFILE`.
3. postcompra-auditor CORREGIR: nombre de D1 con "-50%" chocaba con el badge {discount} (doble descuento en pantalla).
4. landing-auditor CORREGIR por garantia en checkout: se aplico ocultar_garantia, la re-auditoria vio cache de Firecrawl; Chrome de trabajo confirmo que estaba bien.
5. chequeo-lanzamiento en rojo porque los APROBAR no se grabaron en sellos: hubo que relanzar 3 auditores.
6. Un agente uso rm (regla 2) y el jurado intento leer la carpeta de otra oferta (el hook del candado lo freno).
7. alta_clarity.py no saca el token de API (portapapeles de Windows bloqueado): Clarity cargado, token pendiente.
8. Post "lanzada", Franco corrigio: (A) "optimizar destino" prendido via degrees_of_freedom_spec.creative_features.standard_enhancements OPT_IN, invisible si solo se mira advantage_plus_creative_enhancements; (B) texto principal corto, titulo y descripcion con emoji y oferta (la plantilla copy-anuncios.md del creador y la leccion "titulo literal" lo propagaron); (C) quiz-landing: B6 presentacion sin portada; (D) bonos con emoji en vez de las portadas que YA estaban en portada/extras.
9. Re-arreglo: 3 anuncios reemplazados (regla 65), 1 agente de landing, 1 verificacion visual en Chrome (el viewport se pierde entre comandos: viewport + captura en el mismo script) y vigia de nuevo. Vigia 3/3 ACTIVE.

## Razonamiento que llevo a cada solucion
- Fallas A-D no eran de "no saber la regla": la regla existia. Si 4 piezas distintas fallan igual, el problema es que nada MIDE lo publicado contra la regla. Por eso compuerta en script (payload-meta.py verificar, chequeo-lanzamiento.py compuertas) y no otra linea de texto ([[2026-11-30-regla-sin-script-se-repite-compuerta-mecanica]]).
- Cache de Firecrawl: si el auditor contradice un cambio recien hecho, primero se descarta cache (maxAge 0 o Chrome) antes de rehacer.
- Badge {discount}: el nombre del producto nunca lleva el porcentaje; lo pone la plantilla.
- Sellos: un APROBAR que no queda grabado en sellos.json no existe para el chequeo; el auditor graba su sello al terminar.

## Costo
- 38 agentes lanzados (11 general-purpose, 3 landing-auditor, 3 meta-vigia, 2 de cada auditor/constructor clave); ~13 fueron re-auditorias, rehechos o correcciones post-lanzamiento (~1/3).
- ~6,4M tokens de subagentes (42 resultados unicos; el mayor 413k, varios 250k). Duracion del chat ~4 h 45 min (12:18-17:03 UTC).
- Cuellos de botella: ebook + 16 portadas extras + libros collage en serie; re-auditorias por cache y sellos; correcciones post-lanzamiento (~1 h).

## Mejoras para la proxima (calidad, velocidad, tokens)
1. Correr `chequeo-lanzamiento.py compuertas` y `payload-meta.py verificar` ANTES de decir LANZADA (skill lanzar-oferta, paso final).
2. Copy de anuncios: titulo y descripcion CON emoji y la oferta de hoy (-75%, sin estrellas), texto principal LARGO que le habla al avatar: corregir plantilla copy-anuncios.md del creador-creativos (hecho si lo cubre la compuerta).
3. Meta: verificar standard_enhancements en degrees_of_freedom_spec, no solo advantage_plus_creative_enhancements (meta-auditor).
4. quiz-landing: B6 lleva portada del principal y bonos con su portada de portada/extras, nunca emoji (SKILL quiz-landing).
5. Nombre de producto sin "-X%" (postcompra-constructor).
6. Auditor que contradice un cambio recien hecho: re-verificar sin cache (Firecrawl maxAge 0 o Chrome) antes de rehacer.
7. Cada auditor graba su sello en sellos.json al dar APROBAR (evita relanzar 3 auditores).
8. Prompts de agentes: prohibido rm, solo la carpeta propia; rutas con `$env:USERPROFILE`. Arreglar alta_clarity.py para leer el token sin portapapeles.
