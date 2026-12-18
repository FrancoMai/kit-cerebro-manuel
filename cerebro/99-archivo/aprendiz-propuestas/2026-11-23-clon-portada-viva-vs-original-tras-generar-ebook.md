# Propuesta: portada viva vs original tras generar_ebook (clon)
Accion: UPDATE de [[2026-11-14-generar-ebook-pisa-portada-del-producto]] + linea en skill clonar-oferta (Trampas). Recurrencia: 2da vez de la misma causa (generar_ebook pisa portada); no 3 strikes aun.

Senal: clon con libros de bumps/upsells hechos con impultienda_generar_ebook y un cierre que dice "las portadas ya estaban".
Causa raiz: se verifico la portada por proxy (estado de ayer) y no la portada VIVA contra la original despues de generar_ebook.

## Agregado a la leccion (Punto clave)
Despues de CADA impultienda_generar_ebook, re-subir la portada (en clon: la original traducida, identica salvo texto) y comparar
la portada viva contra la original con `miniatura.py --par`. "Ya estaba" sin comparacion lado a lado = no verificado.
Ejemplo: clon a Grecia 2026-11-23, portadas de upsells/bumps distintas a las del original; Franco lo detecto.

## Linea INDEX (reemplaza la 88)
- [productos-digitales] Usaste impultienda_generar_ebook -> resubir portada (clon: original traducida) y comparar viva vs original con miniatura.py --par. [[2026-11-14-generar-ebook-pisa-portada-del-producto]]

## Linea checklist
- 2026-11-23 | clonar-oferta, clon-tienda | Tras cada generar_ebook, resubi la portada original traducida y compara viva vs original (miniatura.py --par). [[2026-11-14-generar-ebook-pisa-portada-del-producto]]

## Parche skill clonar-oferta, seccion Trampas (agregar linea)
- generar_ebook pisa la portada: despues de cada uno, re-subir la portada original traducida y comparar viva vs original con `py -3 ~/herramientas/miniatura.py --par <viva> <original>`; clon-auditor lo exige.
