# Propuesta 2026-11-11: orquestacion paralela, sin reintentos y con autochequeo

Accion: ADD (grep en INDEX: sin leccion previa de paralelismo/reintentos/cuota de agentes). Recurrencia: 3+ strikes (9 reintentos, 3 auditorias de ebook, 2 resultados de 40k tokens en contexto) -> causa raiz + checklist en el orquestador y en cada trabajador, no agente nuevo.

## Senal de deteccion
Un agente muere con "Autocompact is thrashing"; se relanza el mismo agente con el mismo prompt; un auditor devuelve CORREGIR por algo medible; se espera a un agente antes de lanzar otro independiente; una herramienta devuelve >5k chars al chat; se agoto el limite de 5 h.

## Causa raiz
El orquestador delega con prompts anchos que mandan leer HTML, PDF o INDEX enteros (el agente se llena y muere), reintenta igual, no hace que el trabajador se autoverifique con script y serializa trabajo independiente. Todo consume la misma cuota de 5 h.

## Leccion propuesta (archivo 04-lecciones/2026-11-11-orquestacion-paralela-sin-reintentos-y-autochequeo.md)
```
---
type: leccion
created: 2026-11-11
tags: [cerebro-ia, meta-ads, ofertas]
status: activa
moc: moc-cerebro-ia
validada: 2026-11-11
---
# Orquestar en paralelo, sin reintentos ciegos y con autochequeo
## Punto clave
La cuota de 5 h la gastan por igual el chat y los subagentes. Se pierde en reintentos, en salidas gigantes releidas cada turno y en auditores que cazan lo que un script atrapa. Caso: oferta higado graso PL, 35 agentes, 9 reintentos (landing x4, ebook x3, portada x2, etapa A x2).
## Accion
1. Una sola tanda con todos los agentes independientes (max 3-4 a la vez). Prompts cortos: objetivo, lista de lectura exacta, seccion PROHIBIDO (HTML/PDF/INDEX enteros; usar grep o rangos). Solo se espera lo que tiene dependencia real (videos necesitan PDF y landing; portada primero).
2. Nunca reintentar el mismo agente con el mismo prompt. Tras 1 caida: leer la causa, achicar el prompt (partir en pasos o entregar el dato ya extraido) y recien ahi relanzar.
3. El trabajador corre un script de autochequeo ANTES de pedir auditor: tiempos de receta, cruce ingredientes-lista de compras, conteo de bloques e imagenes, prohibiciones (testimonios, PDF, texto legal). Si falla, corrige; el auditor solo ve lo que paso el script.
4. Ninguna salida >5k chars entra al contexto del orquestador: redirigir a archivo y grep/head. ver_landing y leer_html se guardan en archivo.
5. Presupuestar: antes de lanzar tandas, estimar agentes x costo; si la cuota esta justa, priorizar el camino critico.
```
(aprox. 1.450 caracteres)

## Linea de INDEX
- [cerebro-ia] Senal: agente muere por "Autocompact thrashing", reintento igual, auditor CORREGIR por algo medible, salida >5k chars, cuota 5 h agotada -> Una tanda paralela (max 3-4), prompts cortos con PROHIBIDO, sin reintento igual, autochequeo por script antes del auditor, salidas largas a archivo. [[2026-11-11-orquestacion-paralela-sin-reintentos-y-autochequeo]]

## Linea de checklist (<=220 car.)
2026-11-11 orquestador y trabajadores: lanza independientes en una tanda (max 4), sin reintento igual (causa raiz y prompt angosto), autochequeo por script antes del auditor, salidas >5k a archivo. [[2026-11-11-orquestacion-paralela-sin-reintentos-y-autochequeo]]

## Parches (para que el orquestador los aplique tras el PASA)
- Cada agente constructor (landing-constructor, ebook-constructor, portada): en su procedimiento, agregar "PROHIBIDO leer HTML/PDF/INDEX completos; grep o rangos" y "correr autochequeo.py antes de devolver".
- Crear (decision del orquestador) script de autochequeo por tipo (ebook: tiempos, cruce ingredientes-lista, imagenes por pagina; landing: bloques, imagenes, prohibiciones).

## Fila para registro-pruebas-meta-ads
No aplica (no es prueba de Meta).
