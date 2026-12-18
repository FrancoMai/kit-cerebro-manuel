---
type: nota
created: 2026-11-20
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-20 (ingenieria inversa pedida por Franco)"
---
# Ingenieria inversa: lanzamiento sueno bebe IT (2026-11-19/20)

## Punto clave
El lanzamiento tardo 2 dias y un chat entero (~137k tokens, se trabo) por 6 fallas repetibles: nombre acortado, estado.md sin actualizar, agentes caidos por contexto, entregables de Impultienda generados con descripciones malas, adornos pegados al texto y el conector de Meta caido al final. Las 6 tienen arreglo mecanico (abajo).

## Que salio bien
- Pre-vuelo resuelto solo: CAPI, cobro IT (Impul Pay), 1 pixel con token.
- Postcompra: 6 ofertas + A/B aprobado y sellado en 1 vuelta.
- verificar-ficha.py atrapo el nombre mal escrito al instante.

## Errores y causa raiz
| # | Error | Costo | Causa raiz | Arreglo |
|---|---|---|---|---|
| 1 | Se invento un titulo corto ("Tutta la Notte in 14 Notti") y un plazo que Franco no dio | Rehacer portada, guiones, landing, ficha (3 archivos "nombre-viejo") | Investigador "optimizo" el nombre | Regla nombre literal (2026-11-20, ya en CLAUDE.md y agentes). Antes de cualquier pieza: verificar-ficha ok |
| 2 | estado.md solo tiene 6 filas; landing, ebook, videos y Meta nunca se anotaron | Tras compactar se perdio el hilo; Franco tuvo que preguntar "seguis?" | El orquestador anota de memoria | Fila en estado.md en el MISMO paso que cierra cada etapa; al retomar se lee SOLO estado.md |
| 3 | ebook-constructor cayo por contexto | Una vuelta perdida | Prompt ancho (leia skill + libro) | Constructores siempre angostos: rutas + PROHIBIDO, una pieza por agente |
| 4 | 12 entregables de bonos/upsells generados con descripciones que no coincidian con el titulo; 5 sin descripcion | Regeneracion de 9 (jobs 16526-16534) y contenido sin auditar | La IA de Impultienda usa solo titulo+descripcion | Escribir y chequear la descripcion en italiano ANTES de generar_ebook; encolar de a uno |
| 5 | Luna del hero bajo el titulo, luna del contador cortada | Franco: "no podes volver a cometer este error" | Adorno posicionado en % | Leccion 2026-11-20-landing-ningun-objeto-pegado-al-texto; miniatura 360 px antes del auditor |
| 6 | Conector Meta "Tool definitions have changed" al final; 3 reintentos iguales | Campana sin crear; chat trabado | Conector cambio de version a mitad de chat | 1 intento fallido = pedir /mcp Reconnect enseguida; Meta en chat nuevo y corto |
| 7 | Salidas de agentes en segundo plano llegaban como colas JSONL ilegibles | Tokens y tiempo | Se leia el .output crudo | Agente escribe su resumen de 4-6 lineas en _staging/<oferta>/ y se lee eso |
| 8 | No se pudo auditar el contenido de los 12 PDF de Impultienda | Calidad sin verificar | El conector no da URL del PDF; scripts dl.js/aud.py no quedaron en disco | Guardar los scripts de auditoria en ~/herramientas (no en _staging) y bajar por Chrome de trabajo |
| 9 | meta-armador cayo 3 veces por contexto; el orquestador armo a mano | Anuncios sin el molde: copy corto, titulo sin emoji, descripcion sin estrellas, sin mejoras IA. Franco lo vio; se rehicieron los 3 | Agente de 16k caracteres + skill + payload dorado = no entra; al hacerlo a mano se salto payload-meta.py | Hook frena titulo/descripcion/copy fuera del molde (hecho 2026-11-20). Pendiente: adelgazar meta-armador a <5k |
| 10 | ads_update_entity sin ad_account_id; activar campana con publish_as_active | 2 llamadas fallidas | Parametros no anotados | Anotado en leccion 2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia |
| 11 | Se dijo "listo" sin leer titulo/descripcion publicados | Error llego a Franco | Verificacion por eco, no por artefacto | Cierre de Meta = ads_get_creatives con title, description, body, advantage_plus_creative_enhancements |

## Mejoras para la proxima (calidad, velocidad, tokens)
1. **Un chat por etapa grande**: oferta+portada / landing+postcompra / ebook / videos / Meta. Cada uno arranca leyendo estado.md + ficha. Evita llegar a 140k y trabarse.
2. **Ficha primero, verificador siempre**: ningun agente arranca si verificar-ficha.py no da "ficha ok".
3. **Meta se prepara temprano**: probar el conector (ads_get_ad_accounts) en el pre-vuelo y otra vez antes de armar; si falla, Reconnect de una.
4. **Descripciones de entregables** escritas por el oferta-investigador en la ficha (titulo + 2 lineas en el idioma), asi la IA de Impultienda genera bien a la primera.
5. **Si un agente cae, no se improvisa**: se usa la herramienta del agente (payload-meta.py) desde el orquestador; nunca a mano.
6. **Meta en chat propio y corto** (<60k): leer solo estado.md + copy.txt + salida de payload-meta.py.
7. **Auditar una sola vez**: sellar cada pieza aprobada; tras un cambio chico (ej. sacar "14 notti") reauditar solo esa pieza.

## Enlaces
- [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]]
- [[2026-11-20-lanzar-nunca-terminar-turno-con-pasos-pendientes]]
- [[2026-11-20-landing-ningun-objeto-pegado-al-texto]]
