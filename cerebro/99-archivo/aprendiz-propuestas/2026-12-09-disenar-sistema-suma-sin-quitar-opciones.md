# Propuesta aprendiz 2026-12-09: un sistema nuevo SUMA, no quita como trabaja Franco

Accion: ADD (leccion) + UPDATE (regla 10 en reglas-de-franco-para-agentes linea 22) + checklist. Recurrencia: 3er strike de la misma causa (ampliar alcance por inferencia en vez de advertir, regla 10): [[2026-11-19-quitar-elemento-puntual-cambiar-lo-minimo]], propuesta 2026-12-09-meta-alcance-solo-lo-que-franco-nombro, y esta. 3 strikes = checklist en el molde que falla (orquestador/chat principal), no agente nuevo.

## Senal de deteccion
Estas por disenar o redactar un sistema, modo o flujo que cambia COMO trabaja Franco (chats, paneles, horarios, herramientas) y el texto dice "solo", "siempre", "nunca", "unico", "se retiran", "cerrar los viejos".

## Causa raiz
Claude leyo "hacelo mas simple / mejor" como "reemplaza lo de hoy" y escribio exclusividad que Franco nunca pidio, aplicandola en vez de advertirla.

## Leccion (04-lecciones/2026-12-09-sistema-nuevo-suma-sin-quitar-opciones.md)
```
---
type: leccion
created: 2026-12-09
tags: [cerebro-ia]
status: validada
moc: moc-cerebro-ia
source: "Franco, correccion 2026-12-09"
---
# Sistema nuevo: suma, no quita opciones a Franco

## Punto clave
Un sistema, modo o flujo nuevo se SUMA a como trabaja Franco hoy; no le quita opciones (abrir varios chats, paneles, herramientas) salvo que el lo pida con esas palabras. Toda exclusividad ("solo", "nunca", "unico", "cerrar lo viejo") va como advertencia de una linea, no aplicada (regla 10).

## Accion
1. Antes de entregar el diseno, buscar "solo/siempre/nunca/unico/retirar/cerrar" y por cada uno preguntarse: Franco lo pidio literal?
2. Si no: reescribir como "convive con" o "opcional", y listar la exclusividad aparte como advertencia.
3. Lo que Franco marca "a futuro / no prioridad" queda como nota, no condiciona el diseno.

Caso: modo GERENTE (2026-12-09). El diseno decia "nunca abre otro chat", "chat dueno = siempre el gerente", "cerrar chats viejos", "solo el gerente toca reglas". Franco: quiere seguir abriendo varios chats; el gerente funciona mejor pero no excluye. La nube: solo a futuro.
```

## Linea de INDEX (seccion cerebro-ia)
- **Vas a disenar un sistema que cambia como trabaja Franco** -> se suma a lo de hoy; "solo/nunca/unico/cerrar lo viejo" = advertencia, no aplicada (regla 10). [[2026-12-09-sistema-nuevo-suma-sin-quitar-opciones]]

## Linea de checklist (02-notas/reglas-de-franco-para-agentes.md, "## Checklist aprendido")
- 2026-12-09 | orquestador / quien disena | Sistema nuevo suma, no quita: "solo/nunca/unico/cerrar lo viejo" sin orden literal = advertencia, no aplicada. [[2026-12-09-sistema-nuevo-suma-sin-quitar-opciones]]

## Moldes a cambiar
`propagar-regla.py buscar "chat dueno"` / `"gerente"` / `"nunca abre otro chat"`: los unicos moldes que dicen otra cosa estan en la nota de diseno (hook-candado-oferta.py y hook-completitud.py solo la nombran en un comentario historico: sin cambio).
- 02-notas/reglas-de-franco-para-agentes.md linea 22, UPDATE: "- Franco decide plata fuera del tope, marca y alcance; el agente propone al lado, no aplica (reglas 10, 14). Un sistema nuevo se SUMA a como trabaja hoy: quitar opciones solo si el lo pide. PRECIOS: ... (resto igual)"
- 02-notas/diseno-modo-gerente-unico-y-torre-de-control-2026-12-09.md:
  - l.7 source: "Franco pidio simplificar la operativa; el gerente convive con chats sueltos (Franco 2026-12-09 ~20:15)".
  - l.13: "Franco puede hablar con el GERENTE o abrir chats sueltos como hoy; conviven. El gerente no construye: ..." (resto igual).
  - l.25: "6. ESCRITORES DE REGLAS: el gerente y los chats de Franco (via /orden, /aprende); el hook niega esas rutas solo a sesiones trab-*, que proponen en _staging/aprendiz-propuestas."
  - l.48: "- CANDADO / MODO HIBRIDO: chat dueno = el chat de Franco que tomo la oferta (gerente o suelto); sin cambio de regla."
  - l.49: "- Regla 33: vale en el gerente y en cada chat suelto; la torre es la vista principal; panel-ceo y el artifact siguen salvo que Franco diga retirarlos."
  - l.67: "5. Recien ahi: interruptor prendido y reglas de CLAUDE.md actualizadas. Los chats sueltos siguen abiertos."
  - l.71: "- PC: VS Code, una pestana fija "gerente" (/rename gerente) + la torre al lado; Franco puede abrir otros chats cuando quiera."
  - l.75: dejar "no es prioridad; solo tenerla en cuenta a futuro" (ya esta).
- Patron viejo para `propagar-regla.py viejo`: "Nunca abre otro chat" y "pasa a ser SIEMPRE el gerente".
- Cierre: `propagar-regla.py cerrar "Sistema nuevo suma, no quita opciones a Franco (regla 10)"`.
