# Propuesta aprendiz 2026-12-06: vigilante distingue estado de falla + scripts leen las 2 cuentas
Accion: ADD (leccion) + UPDATE (moldes). Recurrencia: 1ra vez (falsas fallas del vigilante); 2 cuentas = regla 60 ya existe, falta en moldes.

## Senal de deteccion
salud-tareas.py o aov_diario.py reportan FALLA por una frase de estado ("todavia no es el fallo final") o por una campana con start_time futuro; un script de Meta no ve campanas de CP CEREBRO 2.

## Causa raiz
Los chequeos matchean palabras sueltas y leen una sola cuenta fija, en vez de evaluar el estado real del objeto (caso abierto, campana que no arranco) en todas las cuentas activas.

## Leccion (04-lecciones/2026-12-06-vigilante-estado-no-es-falla-y-dos-cuentas.md)
---
type: leccion
created: 2026-12-06
tags: [cerebro-ia, meta-ads]
status: validada
moc: pendiente
---
# Vigilante: estado no es falla; Meta se lee en las 2 cuentas
## Punto clave
Un vigilante marca falla solo por error real (exit, excepcion, tarea cortada sin cobertura), nunca por una palabra en un texto de estado. Campana con start_time futuro no es falla. Todo script que lee Meta recorre CP CEREBRO y CP CEREBRO 2 (regla 60).
## Caso
Reparador 06/12: regex FALL[OO] tomo "todavia no es el fallo final" (contracargos) -> a RUIDO. aov_diario.py solo leia CP CEREBRO y daba falla a una campana Idioma que arrancaba 07/12. Markets tarde cortado (0x8007012B) lo cubrio la corrida 02:15: falla cubierta = aviso, no alerta.
## Accion
Patron nuevo de falla = probarlo contra logs reales de 7 dias. Lista de cuentas desde una constante compartida, no un ID fijo.

## Linea INDEX
- vigilante da falla por frase de estado o campana futura -> falla solo con error real; script Meta lee CP CEREBRO + CP CEREBRO 2 [[2026-12-06-vigilante-estado-no-es-falla-y-dos-cuentas]]

## Linea checklist (<=220)
- 2026-12-06 salud-tareas: falla solo por error real, nunca por frase de estado ni campana con inicio futuro; todo script Meta lee CP CEREBRO y CP CEREBRO 2. [[2026-12-06-vigilante-estado-no-es-falla-y-dos-cuentas]]

## Moldes a cambiar
Busqueda: `propagar-regla.py buscar <ID>` + grep de scripts con act_<CUENTA_META> sin <ID>.
- herramientas/markets-auto.prompt.md L19: "ads_get_ad_entities ... cuenta act_<CUENTA_META>" -> "en act_<CUENTA_META> y act_<CUENTA_META> (CP CEREBRO 2), sumar ambas".
- Scripts que leen solo CP CEREBRO (revisar si son de LECTURA de actividad y sumar la 2da cuenta; los de CREAR siguen en CP CEREBRO): mercados_tabla.py, luca_bot.py, ampliacion_idioma.py, arreglar-mejoras-ia.py, fix-multianunciante.py, payload-meta.py. (_aud_cy.py y apagar_hoy_16h.py = descartables, no tocar.)
- herramientas/salud-tareas.py: junto a RUIDO, comentario "nuevo patron de falla = probar contra logs 7 dias; tarea cortada con corrida posterior OK = AVISO".
- Patron viejo para `propagar-regla.py viejo`: "cuenta act_<CUENTA_META>, solo campanas ACTIVE" (lectura de una sola cuenta).
