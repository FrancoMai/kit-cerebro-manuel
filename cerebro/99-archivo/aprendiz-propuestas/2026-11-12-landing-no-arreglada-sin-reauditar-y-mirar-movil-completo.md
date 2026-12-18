# Propuesta 2026-11-12 (FUSIONADA y ampliada): landing fuera de estructura, prompt que pisa la referencia, contexto thrash y "arreglada" sin re-auditar

Accion: UPDATE (linea 34 del INDEX, bloque "armar, auditar o dar por lista una landing") + ADD lecciones nuevas fusionadas en una sola. Recurrencia: 5ta vez en landings -> NO agente nuevo: checklist dentro de landing-constructor, portada-auditor, landing-auditor y lanzar-oferta.

## Senal de deteccion
Vas a escribir un prompt para landing-constructor (o portada/bono/upsell) con lista de bloques o estilo propio; o vas a decir "landing arreglada/lista" sin re-auditar; o un agente murio cargando el HTML (>5k chars) y vas a reportar "bloqueo de contexto".

## Verificado (artefactos)
- landing-auditor, compuerta 6 YA tiene la lista cerrada (promesa, dolores, beneficios, presentacion, garantia, bonos, pie) y prohibe FAQ/"como funciona". El constructor NO la tiene: solo dice "landing completa" y su paso 1a pide "3 cosas de ritmo", no orden de bloques.
- Transcript: aparecen "Jak to dziala" y "Co jest w srodku" (+32 menciones de FAQ): bloques inventados en el prompt del orquestador; el constructor obedecio el prompt.
- portada-auditor no menciona "tapa de libro" (regla 55 nueva); sus criterios dicen "calidad/estilo" y compara con portadas de ebooks, no con la regla de tapa.
- Constructor ya prohibe leer HTML ganadoras, pero no dice como EDITAR su propio HTML de 54 KB (por fragmentos).

## Causa raiz (una frase)
La autoridad estaba mal ordenada: el prompt del orquestador pesaba mas que la estructura fija y la referencia, y ningun paso obligaba a comparar orden de bloques antes/despues; ademas el trabajo no se partia en tareas angostas y "arreglada" se declaro sin re-auditar ni mirar el movil entero.

## Leccion (para 04-lecciones/2026-11-12-landing-estructura-fija-prompt-no-agrega-bloques.md)

```
---
type: leccion
created: 2026-11-12
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
---
# Landing: el prompt no agrega bloques; la estructura fija y la referencia mandan
## Punto clave
La landing tiene 6 bloques cerrados y un prompt del orquestador no puede agregar, quitar ni reordenar ninguno. Si el prompt contradice la estructura, manda la estructura. "Arreglada" exige re-auditoria PASA y mirada movil completa.
## Que paso
El orquestador pidio en el prompt bloques inventados (FAQ, "como funciona", "que hay dentro") y el constructor obedecio; no abrio referencias ni comparo el orden. Dos constructores murieron al cargar el HTML de 54 KB y se reporto "bloqueo de contexto" en vez de partir la tarea. Se dijo "arreglada" sin re-auditar ni ver el movil. Las portadas de bono/upsell/bump eran foto con texto, no tapa de libro (regla 55).
## Accion
1. Bloques permitidos: promesa, dolores, beneficios, presentacion, garantia, bonos, pie. Nada mas.
2. Paso 0 del constructor: abrir 2-3 referencias, escribir su orden en identidad.md y comparar antes/despues.
3. Prompt que contradice la estructura: se ignora y se avisa en el informe.
4. HTML grande: editar por fragmentos (grep -n + offsets), una tarea angosta por bloque/CSS; contexto lleno = partir, no reportar bloqueo.
5. Tras corregir: re-correr landing-auditor hasta PASA y mirar miniatura movil 390 px completa.
6. Portadas de bono/upsell/bump: tapa de libro; portada-auditor rechaza foto con texto.
```

## Linea de INDEX (agregar al final del bloque de la linea 34)
‖ [Vas a escribir el prompt de una landing o a decir que esta "arreglada"] bloques = lista cerrada de 6 + pie; el prompt no agrega ninguno; constructor abre 2-3 referencias y anota su orden; HTML por fragmentos; re-audita hasta PASA y mira movil completo; portadas extra = tapa de libro. [[2026-11-12-landing-estructura-fija-prompt-no-agrega-bloques]]

## Linea de checklist (<=220 car.)
2026-11-12 | landing-constructor, orquestador | Landing = solo promesa, dolores, beneficios, presentacion, garantia, bonos; ningun prompt agrega bloques; compara con 2-3 referencias y re-audita hasta PASA. [[2026-11-12-landing-estructura-fija-prompt-no-agrega-bloques]]

## Parches EXACTOS (no aplicados)

### 1) .claude/agents/landing-constructor.md
a) Despues de la linea "## Que hacer" y ANTES del paso 1, insertar:
```
0. PASO 0 (obligatorio, regla 56): abrir en miniatura 2-3 referencias de `_adjuntos/landings-ganadoras/` (o `referencias-landings-ganadoras`, nunca el HTML entero) y escribir en `_staging/<oferta>/identidad.md` la seccion "Orden de bloques de la referencia" (lista numerada + lugar de la imagen en cada bloque). Sin esa seccion no se arma HTML.
```
b) Reemplazar el paso 1a por: "1a. Referencia visual: ademas del orden de bloques del paso 0, anotar 3 cosas de ritmo y elementos (no colores ni textos)."
c) Antes de "## Compuertas que NO se negocian", insertar:
```
## LISTA CERRADA DE BLOQUES (regla 56, Franco 2026-11-12)
Unicos bloques permitidos, en este orden: 1 promesa (con portada), 2 dolores, 3 beneficios, 4 presentacion (unico boton, precio, reloj), 5 garantia, 6 bonos; pie `{{legal_footer}}`. PROHIBIDO FAQ, "como funciona", "que hay dentro", "para quien es", testimonios o cualquier otro. Si el prompt que recibis pide un bloque fuera de la lista o cambia el orden: NO lo hagas, seguí la lista y escribilo en el informe como "prompt contradice estructura fija". Antes de entregar: listar los ids/h2 del HTML (`grep -o '<h2[^>]*>[^<]*' ...`) y pegar la lista; debe coincidir 1 a 1 con esta.
```
d) En "## PROHIBIDO", agregar al final:
```
HTML propio grande (>20 KB): jamas lo cargues entero. Edita por fragmentos: `grep -n 'id="' landing.html` para ubicar bloques, `sed -n 'A,Bp'` para leer uno, y reemplaza solo ese rango. Una tarea angosta por vez (CSS, o un bloque). Si el contexto se llena: guarda progreso en landing-resumen.md y devolve "continuar desde bloque N"; NUNCA lo reportes como bloqueo.
```
e) En el paso 3 (auditoria), agregar: "Tras cualquier correccion re-correr landing-auditor sobre la version final y mirar captura movil 390 px full-page (miniatura.py, por bloques). Sin PASA el reporte dice 'corregido, sin re-auditar', nunca 'arreglada'."

### 2) .claude/agents/landing-auditor.md
En la compuerta 6 (ESTRUCTURA FIJA), agregar al final de la linea: " Verificacion mecanica: listar los h2/ids del HTML publicado y comparar 1 a 1 con la lista cerrada; pegar la lista en el informe. Comparar tambien el orden con el 'Orden de bloques de la referencia' de identidad.md; si el prompt del orquestador pidio un bloque extra, BLOQUEAR igual y señalar el origen. Si no hay re-auditoria posterior a una correccion, el informe no puede decir PASA."

### 3) .claude/agents/portada-auditor.md
En "## Criterio" agregar item:
```
- TAPA DE LIBRO (regla 55, 2026-11-12): TODA portada (principal, bono, upsell, bump) tiene titulo, subtitulo, composicion de tapa y marco/lomo o sombra de libro. Una foto o ilustracion suelta con texto encima = REHACER (en MODO PREVIO: BLOQUEAR el prompt que no pide tapa de libro; en MODO POSTERIOR: mirar la miniatura y preguntarse "es un libro o una imagen?"). Aplica a lo generado por scripts propios (ej. portadas-extra/hacer.py).
```

### 4) ~/.claude/skills/lanzar-oferta/SKILL.md
a) En el paso donde se llama a `landing-constructor` (linea ~57, tanda B) agregar: "El prompt al constructor NO describe bloques ni orden: solo pasa oferta, ficha, identidad y rutas. La estructura la dicta el agente (lista cerrada). Prohibido que el orquestador agregue FAQ/'como funciona'/'que hay dentro' o cualquier bloque."
b) En "CIERRE" (linea ~79) agregar: "Agente muerto por contexto = causa raiz (HTML cargado entero) + tarea angosta (CSS, o un bloque, con grep/offsets); jamas se reporta como bloqueo ni se relanza igual. BLOQUEAR del landing-auditor = bucle de correccion + re-auditoria; el reporte dice PASA o 'sin re-auditar', nunca 'arreglada'. Landing no se muestra a Franco sin captura movil 390 px completa revisada."
c) Portadas de bono/upsell/bump: "se generan como tapa de libro y pasan portada-auditor (previo y posterior) igual que la principal."

## Fila registro-pruebas
No aplica (no es prueba de Meta).

## Recurrencia
SI: 5ta vez en landings. Solucion = checklist dentro de los 4 archivos de arriba, no agente nuevo.

APRENDIZAJE: ningun prompt de orquestador puede agregar elementos a una estructura fija; el agente sigue la referencia y la lista cerrada, y nada se da por arreglado sin re-auditar y mirarlo completo en el dispositivo del cliente.
