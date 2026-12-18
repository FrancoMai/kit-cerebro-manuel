# Propuesta aprendiz 2026-11-18: clon de landing con imagenes cambiadas

Accion: ADD (INDEX linea 37 cubre clonar seccion por seccion y copia literal de texto, no las imagenes; no hay senal para portadas en clon). Recurrencia: 1ra vez de esta causa (emparentada con portadas intocables, linea 39).

Senal: Estas por clonar o traducir una landing a otro mercado y vas a poner o generar imagenes de portada/libros.
Causa raiz: el clon trato las imagenes como contenido a rehacer en vez de copiarlas literal, y no tomo las portadas desde los productos de Impultienda.

## Leccion propuesta: 04-lecciones/2026-11-18-clon-landing-misma-imagen-solo-traducir-texto.md

---
type: leccion
created: 2026-11-18
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-18"
---
# Clon de landing: misma imagen, solo se traduce el texto

## Punto clave
En una replica a otro mercado (regla 62a) cada imagen de la landing es la MISMA del original. Si tiene texto, APIMart traduce SOLO el texto sin tocar nada mas. Los libros correctos son las portadas cargadas en los productos de Impultienda.

Caso (ejemplo): al clonar una landing de Italia a Portugal se reemplazaron las portadas por otros libros.

Accion: (1) listar cada `img` del original y su URL; (2) bajar la portada desde el producto de Impultienda (no generar otra); (3) imagen sin texto = misma URL; con texto = APIMart editar con prompt "traduci solo el texto a <idioma>, no cambies nada mas"; (4) comparar original y clon una por una (misma composicion y libro); distinto = BLOQUEA.

## Linea de INDEX (area productos-digitales)
- [productos-digitales] Estas por clonar/traducir una landing a otro mercado -> mismas imagenes del original; portadas desde los productos de Impultienda; con texto, APIMart traduce solo el texto. [[2026-11-18-clon-landing-misma-imagen-solo-traducir-texto]]

## Linea de checklist (<=220)
2026-11-18 | landing-constructor, landing-auditor | En un clon traducido usa la misma imagen del original y las portadas de los productos de Impultienda; con texto, APIMart traduce solo el texto. [[2026-11-18-clon-landing-misma-imagen-solo-traducir-texto]]

## Parche propuesto (no aplicado)
- Agente landing-constructor, seccion de clon/replica (regla 62a): agregar paso "Imagenes: copiar URL original; portadas desde impultienda producto; texto en imagen -> APIMart solo traduccion".
- Agente landing-auditor: compuerta nueva "clon: cada img coincide con la del original (mismo libro y composicion)"; distinta = BLOQUEA.

APRENDIZAJE: en un clon a otro mercado ninguna imagen se reemplaza; solo se traduce su texto.
