ACCION: UPDATE de 04-lecciones/2026-11-24-bot-luca-gasto-del-dia-en-curso-y-corrida-puntual.md (misma causa; INDEX sin match en "dias cerrados" ni "va USD", pero la leccion existe). No es ADD.

SENAL: Franco corrige "el bot me hizo decir algo falso: cuenta solo dias cerrados y su 'va X USD' no incluye hoy". (Texto del hook cortado; resto NO VERIFICADO, no se completa.)

CAUSA RAIZ: Claude repitio como estado actual un numero de un reporte automatico sin decir que ventana de tiempo cubre (solo dias cerrados, sin hoy).

LECCION (agregar a la existente, bajo "Que hacer"; <=1.500 caracteres):
## Punto clave
Todo numero de un reporte automatico (bot, log, resumen) tiene una ventana: dias cerrados o incluye hoy. Sin decirla, el numero parece el estado actual y engana a Franco.
## Accion
- Al citar un dato de un reporte automatico, escribir la ventana en la misma frase: "hasta ayer (dias cerrados)" o "incluye hoy".
- Si la decision es sobre plata y la ventana no incluye hoy, contrastar con la fuente en vivo antes de afirmar.
- Nunca presentar el "va X" de un reporte como gasto o ventas actuales.
Caso (ejemplo): el bot dijo "va 37,72 USD" y Meta mostraba 47,48.

LINEA DE INDEX (UPDATE de la linea existente de la leccion; sumar al final): "; al citar un reporte automatico decir su ventana (dias cerrados o con hoy)"

LINEA DE CHECKLIST (len ~150):
2026-11-24 | todos los agentes | Al citar numeros de un reporte automatico, decir que ventana cubre (dias cerrados o con hoy); no darlos como estado actual | [[2026-11-24-bot-luca-gasto-del-dia-en-curso-y-corrida-puntual]]

PARCHE A AGENTES/SKILLS: ninguno propuesto (no hay detalle suficiente de que linea del bot o agente cambiar; el reporte logs/bot-luca-ultimo.md podria rotular "va X (sin hoy)", NO VERIFICADO si ya lo hace; decision de Franco/orquestador).

RECURRENCIA: 2da vez de la misma causa (leccion previa el mismo dia, ahora Franco corrige de nuevo). Al 3er strike: checklist dentro del bot/reporte (rotular ventana en la salida), no agente nuevo.
