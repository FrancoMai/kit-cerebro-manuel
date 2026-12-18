# Propuesta 2026-11-24 - script contra API ajena sin datos de prueba; trabajo largo
Accion: UPDATE de [[2026-11-20-lanzar-nunca-terminar-turno-con-pasos-pendientes]] (parte B) + ADD corto (parte A). Recurrencia: 1ra vez la parte A; parte B es repeticion de la leccion existente (2da vez: Franco tuvo que decir "sigue" dos veces) -> a la 3ra, checklist dentro del orquestador.
Senal: se escribe un parser/script con nombres de campos de una API que aun no devolvio datos; o el turno termina porque un proceso largo corre.
Causa raiz: se dio por hecho el esquema de respuesta sin una llamada real, y la espera de un proceso largo se trato como fin de turno.

## Leccion (archivo 04-lecciones/2026-11-24-api-campos-sin-verificar-no-se-dan-por-hechos.md)
---
type: leccion
created: 2026-11-24
tags: [cerebro-ia, productos-digitales]
status: activo
moc: moc-productos-digitales
---
# Campos de API sin verificar: marcar y probar en la primera corrida
## Punto clave
Un script cuyos nombres de campo salen de memoria o doc sin respuesta real puede correr "bien" y producir vacio. Eso no es exito (regla 9).
## Accion
1. Sin datos aun: marcar el script "SIN VERIFICAR" en su cabecera y en la nota del procedimiento.
2. Primera llamada con datos: volcar un ejemplo crudo (<5k chars, a archivo), comparar nombres reales y corregir.
3. El script falla fuerte si falta un campo esperado (no devuelve 0 en silencio).
4. Proceso largo en curso: no cerrar turno; encadenar el siguiente paso o dejar tarea programada con hora y avisar en una linea.
Caso: clarity_diario.py con campos sin verificar mientras Franco tuvo que pedir "sigue" dos veces.

## INDEX
- Script con campos de API que aun no devolvio datos -> marcar SIN VERIFICAR, volcar respuesta real y corregir; que falle fuerte [[2026-11-24-api-campos-sin-verificar-no-se-dan-por-hechos]]

## Checklist (<=220)
- 2026-11-24 | agente con scripts de API | Sin respuesta real marca SIN VERIFICAR; en la 1ra corrida compara campos reales y falla fuerte si falta uno. [[2026-11-24-api-campos-sin-verificar-no-se-dan-por-hechos]]

## Parche (orquestador/lanzar)
Leccion 2026-11-20-lanzar-nunca-terminar-turno...: agregar linea "proceso largo en curso = encadenar siguiente paso o programar y avisar; Franco no debe decir 'sigue'".
