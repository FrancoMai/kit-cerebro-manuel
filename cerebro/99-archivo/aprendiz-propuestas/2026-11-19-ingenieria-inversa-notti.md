---
type: propuesta-aprendiz
created: 2026-11-19
source: _staging/ingenieria-inversa-notti-fresche/informe.md (seccion 4)
---
# Propuesta: 5 cambios de la ingenieria inversa de un lanzamiento (~308M tokens, ~4h45)

Senal: lanzamiento con relanzamientos de agentes, vueltas de auditor repetidas, 176 Read de cuadros y correccion de Franco que se repitio en la oferta hermana.
Causa raiz (una frase): los trabajadores arrancan pesados y sin autochequeo propio, asi que el auditor y Franco hacen de detector de errores mecanicos.
Recurrencia: SI (3+ strikes de "auditor/Franco encuentra lo que un script podia contar"): va como checklist dentro de los agentes, no agente nuevo.

## Leccion propuesta: 04-lecciones/2026-11-19-trabajador-angosto-y-autochequeo-antes-del-auditor.md
---
type: leccion
created: 2026-11-19
tags: [cerebro-ia, productos-digitales]
status: activa
moc: moc-cerebro-ia
---
# Trabajador angosto y autochequeo antes del auditor
## Punto clave
Un agente con comodines mcp__X__* carga cientos de herramientas y se cae o se relanza. Lo mecanico (contar bloques, 15 min, 3 bumps, subtitulos, 1 musica) lo cuenta un script que corre el trabajador ANTES del auditor; el auditor juzga criterio.
Accion: tools con lista exacta; script con ROJO = no se llama al auditor; video = 1 hoja de cuadros en miniatura; correccion de Franco = se re-chequean todas las ofertas abiertas.
Ejemplo: oferta de menopausia en Italia, 2026-11-19 (5 relanzamientos, 6 vueltas de video).

## Linea de INDEX (area cerebro-ia)
- Agente trabajador relanzado / auditor que encuentra errores contables / Franco corrige algo que se repite en otra oferta -> tools exactas, script antes del auditor, 1 hoja por video, propagar correccion. [[2026-11-19-trabajador-angosto-y-autochequeo-antes-del-auditor]]

## Cambios (5) y lineas de checklist (cada una <=220 chars)

1. ADD. Agentes: landing-constructor, ebook-constructor, postcompra-constructor, meta-armador, clon-tienda, clon-extractor (hoy los 6 tienen `mcp__..__*`).
   Parche: frontmatter `tools:` reemplazar el comodin por la lista exacta de herramientas que usa el procedimiento (~8-15). Verificar arranque <90k con agente de prueba.
   Checklist: "2026-11-19 todo agente: en tools: lista exacta de herramientas MCP; prohibido mcp__<server>__* entero. [[2026-11-19-trabajador-angosto-y-autochequeo-antes-del-auditor]]" (~170)

2. ADD. Mover (copiar, regla 2) `_staging/ingenieria-inversa-notti-fresche/chequeo-landing-nueva.py` a `~/herramientas/chequeo-landing-nueva.py` (78 lineas; probado: landing vieja 5 ROJO, publicada 0).
   Parche: landing-constructor, paso final: "correr `py -3 ~/herramientas/chequeo-landing-nueva.py <url> --idioma xx`; con ROJO corregir, sin ROJO recien llamar a landing-auditor". landing-auditor, paso 0: exigir la salida del script en 0 ROJO. Skill lanzar-oferta paso 5: citarlo.
   Checklist: "2026-11-19 landing-constructor: antes de landing-auditor correr ~/herramientas/chequeo-landing-nueva.py sobre la URL publicada; con ROJO no se audita. [[2026-11-19-trabajador-angosto-y-autochequeo-antes-del-auditor]]" (~200)

3. UPDATE (ya existe hoja de cuadros del mp4 final en video-auditor 17 y creador-creativos l.183; falta prohibir cuadros sueltos).
   Parche: creador-creativos l.183 y video-auditor compuerta 17: "UNA hoja de cuadros por video, en miniatura (miniatura.py), 1 Read; prohibido leer cuadros sueltos; ffprobe/ffmpeg a archivo + grep; re-auditar solo el video cambiado".
   Checklist: "2026-11-19 creador-creativos/video-auditor: 1 hoja de cuadros en miniatura por video (1 Read), nunca cuadros sueltos; re-auditar solo el video que cambio. [[2026-11-19-trabajador-angosto-y-autochequeo-antes-del-auditor]]" (~190)

4. UPDATE aprendiz.md l.12 ("Antes de proponer: Grep...").
   Parche: agregar "con 3 palabras clave en INDEX, CLAUDE.md y el agente afectado; pegar las lineas que matchean; match = UPDATE; medir cada linea de checklist con len()/wc -c <=220 antes de entregar".
   Checklist: "2026-11-19 aprendiz: grep 3 palabras en INDEX, CLAUDE.md y agente afectado; match = UPDATE, no ADD; medir largo de cada linea (<=220) antes de proponer. [[2026-11-19-trabajador-angosto-y-autochequeo-antes-del-auditor]]" (~190)

5. ADD. Skill lanzar-oferta, seccion orquestador.
   Parche: "Correccion de Franco sobre una oferta = anotarla en `_staging/correcciones-vivas.md`, sumarla al script de chequeo si es contable, y re-chequear en el mismo turno TODA oferta abierta en paralelo."
   Checklist: "2026-11-19 orquestador: correccion de Franco en una oferta se anota en correcciones-vivas y se aplica/re-chequea en todas las ofertas abiertas en el mismo turno. [[2026-11-19-trabajador-angosto-y-autochequeo-antes-del-auditor]]" (~200)

No incluidos (fuera del pedido): mejoras 4, 8, 9, 10 del informe.
