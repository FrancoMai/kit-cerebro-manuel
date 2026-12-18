# Propuesta 2026-11-24 | UPDATE de skill clonar-oferta, seccion "Trampas medidas"

Senal: clon a nuevo idioma; tienda duplicada con todo en idioma de origen; generar_ebook usa nombre+descripcion del producto.
Causa raiz: generar_ebook toma nombre y descripcion tal como estan; si siguen en el idioma de origen, el libro sale en ese idioma.
Medido (clon Japon, 2026-11-24): duplicar_tienda funciona de nuevo (soporte libero espacio). Orden correcto: 1) duplicar, 2) editar_producto con titulos/descripciones traducidos, 3) recien ahi generar libros. En paralelo con claude -p y --allowedTools de Impultienda/Meta (traduccion, cobro, tienda+libros, imagenes+videos, imagenes de tienda, Meta): imagenes+videos+OCR+cobro+landing en ~20 min.
Parches exactos a clonar-oferta/SKILL.md:
- Linea 130 (duplicar_tienda "sin almacenamiento"): agregar "(2026-11-24 ya anda; probar duplicar primero, crear_tienda solo si da el error)".
- Seccion Trampas, linea nueva: "Tienda duplicada = todo en idioma de origen: traducir titulos/descripciones (editar_producto) ANTES de generar_ebook, que los usa. Lanzar en paralelo workers claude -p (traduccion, cobro, tienda+libros, imagenes+videos, Meta), cada uno con su --allowedTools."
INDEX: "[productos-digitales] Clon con tienda duplicada -> traducir titulos (editar_producto) antes de generar_ebook; workers claude -p en paralelo."
Checklist (<=220): "2026-11-24 | clon-tienda | Tras duplicar_tienda traduci titulos y descripciones antes de generar_ebook (usa nombre+descripcion); si no, el libro sale en idioma de origen. [[procedimiento-clonar-oferta-otro-mercado]]"
Recurrencia: no (1ra vez). Prueba Meta: sin fila de registro aun (Japon no activado).
