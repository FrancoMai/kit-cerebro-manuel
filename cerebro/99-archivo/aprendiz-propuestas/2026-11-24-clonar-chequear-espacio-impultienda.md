# Propuesta: espacio de Impultienda al duplicar = soporte humano, no borrar
Accion: UPDATE (reemplaza la version anterior de esta misma propuesta; complementa la leccion "2 intentos iguales = cambiar de via")
Senal: impultienda_duplicar_tienda / "Copiar una tienda" dice "0 MB libres de 3 GB" mientras "Tu uso actual" marca mucho menos (ej. 174 MB).
Causa raiz: el orquestador repitio la misma via (archivar tiendas, quitar PDFs) sin comprobar que movia ESE medidor y no escalo a soporte humano al 2do intento igual.

## Leccion propuesta: 04-lecciones/2026-11-24-espacio-impultienda-duplicar-lo-resuelve-soporte.md
---
type: leccion
created: 2026-11-24
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Espacio al duplicar tienda: lo resuelve el soporte humano
## Punto clave
El medidor de "Copiar una tienda" no es el de "Tu uso actual": borrar o archivar no lo libera. Lo destrabo el soporte de Impultienda por WhatsApp.
## Accion
1. Si duplicar falla por espacio, mira una vez si el uso real es bajo. Si lo es, no borres nada.
2. Al 2do intento igual sin cambio: escribile al soporte humano de Impultienda (WhatsApp del panel) con captura del error y del uso real.
3. Mientras: avanza lo que no depende del duplicado (traducciones, videos).
4. Gemini gratis da 429 a mitad de traducir libros: seguir con Claude (`claude -p`), no esperar la cuota.
Ejemplo: clon a Japon 2026-11-24, horas perdidas archivando tiendas; Franco creyo que Claude alucinaba.

## Linea de INDEX (productos-digitales)
- **Duplicar tienda dice 0 MB libres pero el uso real es bajo** -> no borrar ni archivar; al 2do intento igual, soporte humano Impultienda por WhatsApp. [[2026-11-24-espacio-impultienda-duplicar-lo-resuelve-soporte]]

## Linea de checklist (2026-11-24, clonar-oferta / orquestador)
- Error de espacio al duplicar con uso real bajo: no borres; al 2do intento igual escribi al soporte humano de Impultienda. Gemini 429 al traducir: segui con claude -p.

## Parche
Skill clonar-oferta, paso de duplicar tienda: agregar la linea de checklist tal cual. Retirar de la version anterior el "pedir a Franco archivar tiendas muertas".
