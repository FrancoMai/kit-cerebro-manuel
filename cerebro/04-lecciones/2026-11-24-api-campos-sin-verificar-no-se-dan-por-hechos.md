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
Caso: clarity_diario.py con campos de la respuesta sin verificar.
4. Misma causa en consolas ajenas: antes de pedirle a Franco pasos en Meta o en un tercero (o crear un token), verificar en doc oficial o tutorial del tercero, citar la fuente y mirar que permisos fija la app. Token para un tercero: app y usuario del sistema dedicados, minimo alcance (no el token ancho del bot). Si no se pudo verificar: "no se".
Caso 2: UTMIFLOW; se dijo "marca solo ads_read" sin verificar y la app no deja desmarcar; se resolvio con app nueva dedicada (solo Marketing API, solo cuenta francia).
