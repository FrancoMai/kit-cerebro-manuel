---
type: nota
created: 2026-11-28
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-28"
---
# Ingenieria inversa: clon Sabiduria Oculta BG (2026-11-28)

## Punto clave
Velocidad bien (1 worker claude -p, activa en el dia, 0 rechazos). Calidad mal en 3 puntos que Franco tuvo que marcar: precio 14,90 en vez de 19,99, funnel con un salto distinto y checkout "sin comprobar". Las 3 salieron del prompt del orquestador y de aceptar avisos como cierre. Costo extra: 1 worker de arreglos + ~45k tokens de chat.

## Linea de tiempo
1. Orden -> skill clonar-oferta -> molde IL adaptado a BG -> 1 worker (tienda, libros, videos, Meta, auditores, vigia). Bien: 4 llamadas del chat hasta lanzarlo.
2. Worker cerro con META ACTIVA y 2 avisos (funnel, checkout no visto). El orquestador los paso a Franco como "a mano en el panel" y "lo confirma la 1ra venta".
3. Franco: precio mal, el conector SI deja, verifica el checkout.
4. Precio: 2 llamadas (vista previa + confirmar). Funnel: comparar ver_postcompra JP vs BG; conectar_oferta fallo (rama con oferta debajo); se borro en panel y reconecto (worker 2). Checkout: firecrawl con `?country=BG` + stealth = visto.
5. Leccion de precio; Franco aclaro: no tocar reglas, solo aprender POR QUE.

## Errores y causa raiz
| Error | Causa | Arreglo |
|---|---|---|
| Precio 14,90 | El orquestador escribio "D5 este ~17 USD" en el prompt (criterio propio) | Al adaptar molde: solo pais, idioma, moneda, dominio [[2026-11-28-clon-copia-el-precio-no-lo-recalcula]] |
| Funnel distinto | Worker acepto "el conector no deja" y el orquestador lo relayo sin probar | Diff ver_postcompra original vs clon antes de cerrar; rama trabada = borrar en panel y reconectar |
| Checkout sin ver | firecrawl sale por EE.UU. y se rindio | Agregar `?country=XX` al link del checkout (+ proxy stealth): muestra moneda, idioma y medios del pais |
| Relay de avisos | El orquestador paso a Franco lo que el worker dijo, sin cuestionar | Todo AVISO del worker se prueba 1 vez antes de mostrarlo; "no se puede" sin probar 2 vias no se dice |
| Regla de precio duplicada | Ante la correccion se quiso cambiar CLAUDE.md, skill y 10 moldes | Si la regla ya existe (regla 70: el original manda), la leccion es sobre el POR QUE del desvio, no regla nueva |

## Razonamiento que sirvio
- Comparar las dos tiendas lado a lado (ver_postcompra) mostro el salto exacto en 1 lectura.
- Probar la herramienta antes de afirmar: conectar_oferta dio el motivo real (oferta creada debajo).
- Delegar lo de Chrome a un worker para no cargar el chat principal.

## Mejoras para el proximo clon (calidad, velocidad, tokens)
1. Prompt del worker: copiar el molde y reemplazar SOLO pais/idioma/moneda/dominio/subdominio; releerlo buscando cualquier numero que no salga del original.
2. Paso final del worker (antes de AUDITORES OK): diff de precios (principal, bumps, postcompra) y de ramas del funnel contra el original; checkout con `?country=XX`. Sin avisos abiertos.
3. Chat principal: no leer las 2 tiendas enteras desde aca (~15k tokens): pedirlo al worker.
4. Abrir cada clon en chat nuevo (este llego a 195k).
