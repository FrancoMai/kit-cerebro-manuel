# Propuesta aprendiz 2026-11-19: 3 fallos de lanzamiento (oferta nueva Italia, salud)
Accion: ADD (3 lineas de checklist, sin leccion larga). Recurrencia: no confirmada (1ra vez cada una; mirar si "claim de tratamiento" ya aparecio en otras ofertas de salud).

## 1. Bump con claim de tratamiento + ficha sin lineas fijas
- Senal: congruencia-auditor CORREGIR en etapa A. Causa raiz: oferta-investigador no copio a la ficha las lineas fijas (reloj 15 min, cero testimonios, citas solo para copy) ni filtro verbos de tratamiento en nombres de bump.
- Checklist (<=220): "2026-11-19 oferta-investigador: la ficha lleva reloj 15 min, cero testimonios y citas solo para copy; nombres/promesas de bumps nombran el deseo, nunca tratan ni curan un sintoma. [[lanzamiento-tres-fallos]]"
- Parche: agente oferta-investigador, seccion de la ficha-maestra: agregar esas 3 lineas como campos obligatorios.

## 2. ebook-constructor murio por autocompactado
- Causa raiz: prompt ancho (el agente leyo material de mas para hacer solo la portada).
- Checklist: "2026-11-19 orquestador: al ebook-constructor darle un prompt angosto (una tarea, archivos exactos a leer); la portada suelta se hace directo con APIMart (~0,015 USD) sin agente. [[lanzamiento-tres-fallos]]"

## 3. Hook apimart_imagen.py freno por "no criterio del dueno"
- Causa raiz: el hook exige confirmar que la imagen es pedida por criterio del dueno; en un lanzamiento ordenado por Franco ya hay orden explicita (regla 28/32).
- Checklist: "2026-11-19 orquestador: en lanzamiento ordenado por Franco, la imagen APIMart de portada va con CRITERIO_OK=1 en el primer intento; no reintentar sin la variable. [[lanzamiento-tres-fallos]]"

## Linea de INDEX
- **Estas por lanzar una oferta nueva (ficha, ebook, portada APIMart)** -> [[lanzamiento-tres-fallos]] ficha con lineas fijas y bumps sin claim de tratamiento; prompts angostos al ebook-constructor; CRITERIO_OK=1 en APIMart.

## APRENDIZAJE: toda ficha trae reloj, cero testimonios y citas solo para copy; bumps sin verbos de tratamiento; prompts angostos a constructores.
