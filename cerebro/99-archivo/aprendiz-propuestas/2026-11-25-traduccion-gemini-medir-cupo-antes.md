# Propuesta aprendiz: medir cupo Gemini antes de traducir un libro grande
Accion: UPDATE (matchea la linea de INDEX "Vas a clonar una oferta a otro pais -> pre-vuelo ... traducir-gemini.py + flash-lite" y memoria feedback-traducir-libros-gemini-primero). Recurrencia: 1ra vez.

Senal: traducir-gemini.py da 429 en todas las claves (o 403 en alguna) a mitad de un libro grande.
Causa raiz: se lanzo una traduccion de ~800k caracteres sin medir el cupo del dia, con otros chats gastando las mismas 11 claves.

## Leccion (archivo 04-lecciones/2026-11-25-traduccion-gemini-medir-cupo-antes.md)
---
type: leccion
created: 2026-11-25
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Traduccion grande con Gemini: medir cupo antes
## Punto clave
Antes de traducir un libro grande con traducir-gemini.py, correr 1 paquete de prueba y mirar cuantas claves responden.
No lanzar dos traducciones de libros el mismo dia en paralelo: comparten las mismas claves y se agota el cupo.
Accion: prueba de 1 paquete; si 3+ claves dan 429, dejarlo para el dia siguiente (tarea 01-04) y seguir con otra parte del clon.
Ejemplo: clon FI, 358 paginas; 11 claves 429 (1 en 403) en flash-lite y flash; salieron 30 paginas.

## Linea de checklist (agente clon-traductor)
2026-11-25 | clon-traductor | Antes de traducir un libro grande, proba 1 paquete y conta claves sin 429; sin cupo, programalo y no corras dos libros a la vez. [[2026-11-25-traduccion-gemini-medir-cupo-antes]]

## Linea de INDEX
- [productos-digitales] traducir-gemini.py da 429 en todas las claves -> medir cupo con 1 paquete antes; nunca 2 libros en paralelo el mismo dia [[2026-11-25-traduccion-gemini-medir-cupo-antes]]
