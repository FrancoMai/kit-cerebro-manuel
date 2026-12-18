# Propuesta: investigar-mercado, citas y rutas de fuentes

Fecha: 2026-11-11
Accion: ADD (lecciones nueva + linea en INDEX). No es NOOP: la skill ya tiene el texto, pero ningun indice de lecciones lo senala para un agente que cita.
Origen: correccion de Franco sobre la skill investigar-mercado (cuatro huecos).

## Senal de deteccion
Estas por citar una frase de una pagina de mercado (voz de cliente, foro, anuncio, landing) y la fuente sale de WebFetch, WebSearch o de un resumen del modelo; o una ruta de la skill (~/fuentes/...) no existe.

## Causa raiz
La cita se tomo del resumen que devuelve el modelo y no de la pagina completa validada por verbatim.py; y ante una ruta inexistente se la reemplazo por otra sin buscar la fuente real.

## Prueba (2026-11-11)
Una frase obtenida con WebFetch no estaba en la pagina y verbatim.py la marco [error]. La compuerta funciono; WebFetch no es fuente de citas.

## Leccion (propuesta para 04-lecciones/2026-11-11-cita-solo-de-pagina-validada-no-del-resumen.md)

---
type: leccion
created: 2026-11-11
tags: [ofertas]
status: activa
recurrencias: 1
validada: 2026-11-11
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-11 (correccion a investigar-mercado)"
---

# Cita solo de la pagina completa validada por verbatim.py

## Punto clave
- WebFetch y WebSearch sirven para encontrar y leer, NUNCA para citar: su salida es un resumen del modelo y puede traducir o inventar frases.
- Toda cita sale de la pagina completa y pasa `verbatim.py` (match literal). Si no matchea, va como [error] y se descarta.
- Si una ruta de una skill no existe (ej. ~/fuentes/...), buscar la fuente real antes de inventarla o reemplazarla. Si no aparece, decirlo.

## Caso
En investigar-mercado: el corpus de voz de cliente estaba en otra carpeta y la ruta de la skill no existia; las citas de YouTube, FB e IG daban [skip] sin navegador; la ruta de creativos no existia y se uso la Biblioteca de Anuncios. Una cita de WebFetch no estaba en la pagina: verbatim.py la marco [error].

## Accion
Antes de citar: (1) fuente = pagina completa, no resumen; (2) verbatim.py antes de usarla; (3) ruta inexistente: buscar, no inventar; (4) sin navegador, la cita queda pendiente, no se completa de memoria.

## Linea de INDEX (propuesta)
- **Estas por citar una frase de una pagina de mercado o por usar una ruta de fuente de investigar-mercado** → [Cita de WebFetch o resumen, o ruta de skill inexistente] la cita sale de la pagina completa validada por verbatim.py; si la ruta no existe, buscar la fuente real antes de inventarla ‖ [[2026-11-11-cita-solo-de-pagina-validada-no-del-resumen]]

## Linea de checklist (propuesta, max 220 caracteres)
2026-11-11 | investigar-mercado y agentes que citan | Cita solo de la pagina completa validada por verbatim.py, nunca del resumen de WebFetch; ruta inexistente: buscar la fuente real antes de inventarla. [[2026-11-11-cita-solo-de-pagina-validada-no-del-resumen]]

## Parche de skill (no aplicado; solo informativo)
La skill investigar-mercado ya contiene el texto (lineas 104-123 y 161-165 de SKILL.md). No hace falta parche de procedimiento.

## Advertencias (no aplicadas, regla 10 y 36)
- Las copias de corpus a ~/fuentes/voz-cliente/airfryer-pl y nuggets-pl son infraestructura del kit. CLAUDE.md (regla 36) dice que ~/fuentes no se usa para guardar conocimiento. Franco decide si el corpus queda ahi o se mueve a 02-notas/ o a _staging/.
- Cambio de la skill: Franco hizo un respaldo (SKILL.md.respaldo-20261108-215440) y la version vigente es la suya; esta propuesta no la reescribe.
