---
type: nota
created: 2026-11-29
tags: [meta-ads, productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-29"
---
# Ingenieria inversa: clon Sabiduria Oculta Brasil + campana idioma pt-BR (2026-11-29)

## Punto clave
El trabajo tecnico salio en 1 sola corrida (tienda, cobro, libros, videos y 8 anuncios aprobados sin rechazos). El error fue de lectura: arme 2 campanas cuando Franco pidio 1 (idioma pt-BR CON Brasil). La orden literal de Franco manda sobre la estructura de cualquier regla automatica, y antes de lanzar se le escribe en 1 linea cuantas campanas van, en que paises y que se excluye.

## Razonamiento que sirvio (repetir)
1. "Ampliar idioma" en una oferta activa: primero mirar la segmentacion VIVA. Portugal ya iba por idioma PT-PT (locale 31) en 5 continentes: una campana nueva se habria pisado con la vieja. Respuesta: no hacer nada, o sumar los continentes que faltan a la misma campana.
2. Idioma distinto (pt-BR vs PT-PT) = tienda nueva por clon, no ampliacion. Brasil nunca habia corrido (grep tabla-rendimiento + _staging).
3. Antes de traducir, buscar si el libro ya existe en ese idioma (mapa-archivos-sabiduria-oculta: libros I/II en BR). Se ahorro la traduccion entera.
4. Paises en una campana de idioma: si casi no hay hablantes ahi (TW/SG para pt-BR) no suman, aunque destrabarlos sea facil. Se decide por tamano del publico, no por la traba.

## Errores y causa
| Error | Causa | Arreglo para la proxima |
|---|---|---|
| 2 campanas en vez de 1 | se aplico la regla "Idioma X SIN el pais" a una orden directa que decia "incluyendo" | frase literal de Franco copiada en el prompt del trabajador + linea "N campanas, paises, exclusiones" en la respuesta antes de lanzar |
| Le escribi a Franco "dos campanas" y no me di cuenta | no compare mi resumen con su frase | releer el pedido literal antes de mandar el resumen |
| Trabajador no arranco (1ra vez) | `< $null` no existe en PowerShell | lanzar con `$null \| & claude.exe -p ... *> salida.txt` |
| Dije "TW/SG piden tramite especial" como bloqueo | relaye el aviso del trabajador sin probarlo | es `regional_regulated_categories` (TAIWAN_UNIVERSAL / SINGAPORE_UNIVERSAL) en el conjunto; todo AVISO se prueba antes de pasarlo |

## Eficiencia (tokens y velocidad)
- Bien: 1 trabajador `claude -p` hizo todo con los auditores adentro (molde SK); el chat solo leyo el cierre (VEREDICTO-FINAL, CIERRE-BR). El vigia aprobo los 8 anuncios en la 1ra vuelta.
- Mal: el chat principal ya venia en ~145k al arrancar el clon y termino en >200k. Un clon va en un chat nuevo (o despues de /compact), con el chat principal solo como lanzador.
- Mal: cada herramienta de Meta (update, activate) se cargo con ToolSearch por separado; cargarlas juntas en una sola llamada.
- Editar el publico de una campana de idioma = 1 update del conjunto + 1 activate con object_ids + 1 lectura en vivo. No hace falta relanzar nada.
- Campana multipais: Meta muestra en Lugares avisos que la API no trae. Se leyeron con run.js (scroll del editor) y se excluyeron IN/SG/TW/TH/MY/HK; las casillas financieras quedan sin marcar. [[2026-11-29-multipais-avisos-regionales-de-meta-se-revisan]]

## Como pedir para que no haya dudas (sugerencia a Franco)
"N campanas, idioma X, con/sin pais Y". Claude contesta en 1 linea con eso antes de lanzar; si no coincide, Franco frena ahi.

## Relacionado
[[2026-11-29-orden-incluyendo-idioma-es-una-sola-campana]] · [[regla-ampliacion-de-idioma]] · [[ingenieria-inversa-clon-sabiduria-oculta-sk-2026-11-28]]
