# Propuesta 2026-11-12: umbral de autocompactado

Accion: ADD (lin. 79 del INDEX es de otra causa: editar landing; se enlaza, no se fusiona). Recurrencia: 2da senal de "constructor cae por contexto" (la 1ra, la leccion de landing, trataba el sintoma). A la 3ra: checklist dentro de validar-agentes.py, no agente nuevo.

## Senal de deteccion
Subagente o chat cae con "Autocompact thrashing", o el contexto "llega al limite" tras leer un archivo mediano.

## Causa raiz
`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=15` en ~/.claude/settings.json: el % es de la ventana; en un subagente de 200k son 30k, que se cruzan con un solo HTML de 54 KB, y compacta en bucle.

## Leccion (archivo: 04-lecciones/2026-11-12-autocompactado-umbral-relativo-a-ventana-chica.md)
```
---
type: leccion
created: 2026-11-12
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
# Umbral de autocompactado relativo a la ventana mas chica
## Punto clave
CLAUDE_AUTOCOMPACT_PCT_OVERRIDE es un porcentaje de la ventana de cada agente. Con 15, un subagente de 200k compactaba a 30k y entraba en bucle (Autocompact thrashing). Fijado en 50 (respaldo settings.json.bak-2026-11-12); rige en sesiones nuevas.
## Accion
- Nunca bajar el valor de 40; calcularlo contra la ventana MAS CHICA de cualquier agente.
- Chat principal: el aviso a ~150k lo da hook-contexto-largo.py; compactar con /compact.
- Tareas grandes: partirlas (leer por trozos, salida >5k chars a archivo + grep).
- Caida de agente: revisar primero settings.json antes de reintentar.
```

## Linea de INDEX
- **Un agente cae por "Autocompact thrashing" o vas a tocar CLAUDE_AUTOCOMPACT_PCT_OVERRIDE** -> el % es de la ventana del agente mas chico; nunca <40 (hoy 50); partir tareas grandes y mandar salidas a archivo. [[2026-11-12-autocompactado-umbral-relativo-a-ventana-chica]]

## Linea de checklist (<=220)
2026-11-12 | todos los agentes | Antes de cambiar el umbral de autocompactado, calcularlo contra la ventana mas chica: nunca <40%; tarea grande = leer por trozos y salida a archivo. [[2026-11-12-autocompactado-umbral-relativo-a-ventana-chica]]

## Parche sugerido
validar-agentes.py: agregar chequeo que lea CLAUDE_AUTOCOMPACT_PCT_OVERRIDE de ~/.claude/settings.json y falle si es <40.
