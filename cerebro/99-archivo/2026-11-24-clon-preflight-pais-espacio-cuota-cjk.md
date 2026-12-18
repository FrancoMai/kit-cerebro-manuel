Reemplazada por [[2026-11-24-clon-pre-vuelo-pais-espacio-cuota-cjk]] el 2026-11-25 (aplicada).
# Propuesta: pre-vuelo de clon (pais con Meta, espacio del plan, cuota de traduccion, libros CJK)
Accion: ADD (sin match en INDEX ni clonar-oferta). Recurrencia: no (1ra vez).

Senal: "clona/replica X en <pais>" o duplicar_tienda falla por espacio, o traduccion con 429 en todas las claves, o texto CJK cortado en PDF.
Causa raiz: clonar-oferta no tiene paso 0 que mida limites externos (alcance de Meta, espacio del plan, cuota de IA, tipografia del idioma) antes de gastar.

## Leccion (04-lecciones/2026-11-24-clon-pre-vuelo-pais-espacio-cuota-cjk.md)
---
type: leccion
created: 2026-11-24
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Clon: pre-vuelo antes de gastar
## Punto clave
Antes de clonar se miden 4 limites: Meta llega al pais, espacio del plan, cuota diaria de traduccion y tipografia del idioma. Ejemplo: China continental bloquea Meta (se fue a Taiwan + Hong Kong); duplicar_tienda fallo por el tope de 3 GB que suma libros de todas las tiendas; Gemini gratis dio 8 de 358 paginas en 40 min.
## Accion
1. Pais sin Meta (China, Iran, Corea del Norte...) = avisar y proponer mercados vecinos del mismo idioma.
2. impultienda_ver_plan + ver_recursos: espacio libre >= tamano de libros a duplicar.
3. Paginas x llamadas / cuota diaria de las claves: si no entra en el dia, arrancar el libro en el minuto 1 o repartir en dias.
4. Idiomas sin espacios (chino, japones, tailandes): insert_htmlbox + subset_fonts (insert_textbox no corta; sin subset 14 MB/pagina). Molde: script montar_zh.py del clon TW.

## Linea INDEX (productos-digitales)
- **Vas a clonar una oferta a otro pais** -> pre-vuelo: Meta llega al pais, espacio del plan, cuota diaria de traduccion, CJK con insert_htmlbox. [[2026-11-24-clon-pre-vuelo-pais-espacio-cuota-cjk]]

## Linea checklist (clonar-oferta)
- 2026-11-24 clonar-oferta: verifica Meta en el pais, espacio del plan y cuota de traduccion; CJK con insert_htmlbox. [[2026-11-24-clon-pre-vuelo-pais-espacio-cuota-cjk]]

## Parche
skill clonar-oferta, SKILL.md, paso 0 (antes de clon-extractor): agregar los 4 chequeos de la Accion. clon-traductor: regla CJK del punto 4.
