# Propuesta: investigacion de mercado, cero invencion

Fecha: 2026-11-11
Accion: UPDATE de [[2026-11-11-cita-solo-de-pagina-validada-no-del-resumen]] (ampliar su Punto clave y su linea de INDEX). No ADD: la leccion de citas ya existe el mismo dia; esta correccion es la regla general que la contiene.
Recurrencia: 2 (cita de resumen de WebFetch, y ahora invencion de datos en la investigacion). Tercera vez = checklist dentro de investigar-mercado, no agente nuevo.
Conflicto: existe otra propuesta del mismo dia, `_staging/aprendiz-propuestas/2026-11-11-investigar-mercado-fuentes-y-verbatim.md`, con ADD de la misma leccion. Si entra una, no entra la otra: esta la reemplaza.

## Senal de deteccion
Estas armando una investigacion de mercado (avatar, segmento, citas, cifras, URLs, competidores, comentarios) y vas a completar un campo con algo que no leiste en una fuente real, o una cita sale de un resumen de WebFetch/WebSearch.

## Causa raiz
El modelo llena huecos de la investigacion con texto plausible (frases, datos, rutas) en vez de dejar el hueco abierto; la skill tenia la regla escrita pero ningun indice la senalaba para quien investiga.

## Leccion (UPDATE del Punto clave de 2026-11-11-cita-solo-de-pagina-validada-no-del-resumen)

## Punto clave
- En investigacion de mercado nada se inventa: ni citas, ni datos, ni URLs, ni comentarios, ni avatar, ni segmento, ni por Claude ni por ninguna IA.
- Cada dato del archivo sale de una fuente leida (pagina, foro, YouTube, Biblioteca de Anuncios). Sin fuente leida no entra.
- Lo no encontrado va a "Preguntas abiertas" y no se completa de memoria ni por suposicion.
- Citas: solo de la pagina completa, validadas con verbatim.py. WebFetch y WebSearch sirven para encontrar y leer, no para citar. Una frase que no pasa se descarta, no se corrige a mano.
- Ruta de fuente inexistente: buscar la real; si no aparece, decirlo.

## Linea de INDEX (UPDATE de la linea existente, estas por citar... de investigar-mercado)
- **Estas por completar una investigacion de mercado (avatar, segmento, citas, datos, URLs) o por citar una frase de WebFetch/WebSearch** → cada dato sale de una fuente leida y validada; lo no encontrado va a Preguntas abiertas, nunca se completa. [[2026-11-11-cita-solo-de-pagina-validada-no-del-resumen]]

## Linea de checklist (max 220 caracteres)
2026-11-11 | investigar-mercado | Cada dato, cita, URL, avatar o segmento sale de fuente leida; lo no hallado va a preguntas abiertas, nunca se completa. [[2026-11-11-cita-solo-de-pagina-validada-no-del-resumen]]

## Estado de la skill (no aplicado, solo informativo)
`~/.claude/skills/investigar-mercado/SKILL.md` ya tiene la seccion "REGLA DURA: cero invencion (Franco, 2026-11-11)" y el paso 2 con WebFetch/verbatim. No hace falta parche de procedimiento. Pendiente de Franco (regla 36): las copias de corpus en ~/fuentes/ son infraestructura del kit; no se usan para guardar conocimiento.

## Advertencia (no aplicada, regla 10)
La correccion de Franco dice "sin nombre de oferta" y la leccion no lo nombra: el caso (nuggets / airfryer) queda solo como ejemplo en el cuerpo de la leccion, si hace falta.
