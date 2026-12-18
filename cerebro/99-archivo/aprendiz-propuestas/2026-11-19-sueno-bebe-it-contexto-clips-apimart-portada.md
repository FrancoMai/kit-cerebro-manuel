# Propuesta aprendiz 2026-11-19: 4 fallos del lanzamiento (oferta nueva Italia, bebe)
Accion: UPDATE linea 82 del INDEX (contexto) + ADD 3 lineas de checklist. Sin leccion larga.
Recurrencia: SI en (1): 2da vez hoy que un constructor muere por contexto (antes ebook-constructor, ver 2026-11-19-lanzamiento-tres-fallos-ficha-ebook-apimart). Es el strike 2 de 3: causa raiz + checklist en el orquestador, no agente nuevo. El 3ro = parche en landing-constructor y ebook-constructor.

## 1. landing-constructor y ebook-constructor mueren por contexto lleno
- Senal: "autocompact thrashing" tras leer salidas grandes de Impultienda.
- Causa raiz: el agente lee respuestas enteras (HTML/listados) en vez de pedir solo lo necesario.
- Checklist (<=220): "2026-11-19 orquestador: a landing/ebook-constructor darles prompt angosto con PROHIBIDOS (no leer HTML/listados enteros) y avance.md por paso para retomar; si cae, no repetir el prompt. [[2026-11-11-agentes-no-reintentar-igual-y-salidas-grandes-a-archivo]]"
- INDEX (UPDATE linea 82): agregar al final "; si cae: general-purpose angosto con PROHIBIDOS y avance.md paso a paso".
- Parche: agentes landing-constructor y ebook-constructor, seccion Reglas: "PROHIBIDO leer salidas de Impultienda >5k chars: a archivo + grep; escribir avance.md tras cada paso".

## 2. creador-creativos bajo 9 clips de TikTok, todos con texto quemado
- Causa raiz: bajo en serie por likes sin mirar los cuadros; la regla 59d pide B-roll sin texto.
- Checklist: "2026-11-19 creador-creativos: antes de bajar clips en serie, mira la hoja de cuadros de cada candidato y descarta los con texto quemado (59d); baja 1, verifica, sigue. [[feedback-creativos-6-compuertas-video]]"
- Parche: agente creador-creativos, paso de descarga de B-roll: insertar "hoja de cuadros del candidato antes de yt-dlp".

## 3. apimart_imagen.py exige --auditar piezas.json y CRITERIO_OK=1
- Causa raiz: los agentes no conocian el requisito del script (2da vez hoy con CRITERIO_OK).
- Checklist: "2026-11-19 todo agente que genera imagen: apimart_imagen.py pide --auditar piezas.json antes de generar y CRITERIO_OK=1 (orden de Franco ya existe); ponelos en el primer intento. [[2026-11-19-lanzamiento-tres-fallos-ficha-ebook-apimart]]"
- Parche: agentes portada-creador y los que llamen apimart_imagen.py: ejemplo de comando con ambos.

## 4. portada-auditor y titulo
- Causa raiz: la portada se rechazaba/dudaba por el titulo, sin criterio claro.
- Checklist: "2026-11-19 portada-auditor: zona superior de color solido para el titulo = valido si el titulo es legible y sin errores de ortografia; no exigir texto sobre la ilustracion. [[2026-11-12-imagen-de-bono-en-landing-es-la-portada-del-producto]]"
- Parche: agente portada-auditor, lista de chequeo del titulo: agregar esa aceptacion.

## Fila para registro-pruebas-meta-ads
No aplica (no hubo prueba de Meta, solo produccion).

## APRENDIZAJE: a constructores darles prompt angosto con PROHIBIDOS y avance.md; mirar cuadros antes de bajar clips; conocer los requisitos de los scripts antes de llamarlos.
