---
type: leccion
created: 2026-11-24
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
validada: 2026-11-25
---
# Clon: pre-vuelo antes de gastar y herramienta existente antes de escribir una

## Punto clave
Antes de clonar se miden 4 limites: Meta llega al pais, espacio del plan, cuota de traduccion y tipografia del idioma. Y antes de escribir un script se busca en ~/herramientas: en el clon TW se escribio un traductor pagina por pagina existiendo traducir-gemini.py, y se perdieron horas y cupo.

## Accion
1. Pais sin Meta (China continental, Iran, Corea del Norte) = avisar y proponer vecinos del mismo idioma (China -> Taiwan + Hong Kong).
2. impultienda_ver_plan: espacio libre >= PDFs a duplicar (la copia mide los libros de TODAS las tiendas).
3. Libro: arrancarlo en el minuto 1, en paralelo, con ~/herramientas/traducir-gemini.py y modelo flash-lite (los flash comunes dan 429 sin cupo gratis).
4. Idiomas sin espacios (chino, japones, tailandes): molde ~/herramientas/libro-cjk (insert_htmlbox + subset_fonts).
