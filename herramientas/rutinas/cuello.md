# Cerebro-Cuello-Botella (semanal, domingo) - Franco 2026-12-11 punto 6
Fecha: {HOY}. Solo lectura del cerebro salvo los archivos de salida. Nunca toques CLAUDE.md, MEMORY, skills ni agentes.
Lee (grep dirigido, nunca carpetas enteras): 01-diario/ de los ultimos 7 dias, HOT.md, _staging/torre/pendientes-chats.json, ordenes.jsonl, bloqueos.jsonl, avisos.jsonl, y en ~/herramientas/logs/ las lineas con ERROR/error/fallo de los ultimos 7 dias (`grep -il` primero).
Escribi 02-notas/cuello-de-botella-{HOY}.md (frontmatter: type: analisis, created, tags: [cerebro-ia], status: activo, moc: pendiente; "## Punto clave") con:
1. Donde se va el tiempo de Franco (lo que tuvo que hacer, responder o corregir) y de las maquinas (tareas largas, reintentos, colas).
2. Problemas que se repiten, con conteo (veces en 7 dias) y fuente (archivo:fecha).
3. El cuello de botella actual n.1 y por que (con numeros).
4. 3 temas que faltan en el cerebro (preguntas que se repitieron sin nota/skill que las responda).
5. UNA accion concreta para esta semana (quien/que/criterio de terminado).
Despues: `py -3 -c "import sys;sys.path.insert(0,r'~/herramientas');import telegram;telegram.encolar(open(r'{CARPETA}/telegram.txt',encoding='utf-8').read())"` tras escribir en {CARPETA}/telegram.txt exactamente 3 lineas (cuello n.1, problema mas repetido, accion). Al final escribi VEREDICTO-FINAL en {CARPETA}/estado.md.
