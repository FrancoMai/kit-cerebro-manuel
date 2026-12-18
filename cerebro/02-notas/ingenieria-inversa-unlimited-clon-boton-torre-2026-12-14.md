---
type: nota
created: 2026-12-14
tags: [cerebro-ia, productos-digitales]
status: activa
moc: pendiente
source: "yo, sesion 2026-12-14 (chat Unlimited + clon por boton + torre)"
---
# Ingenieria inversa: plan Unlimited, clon por boton, torre al dia y ofertas a medias (2026-12-14)

## Punto clave
El cuello no era Impultienda sino la VISIBILIDAD: avisos viejos en la torre, trabajadores muertos sin nadie que los retome y datos que solo se verificaban si Franco preguntaba. Arreglo = verificar en vivo primero, mecanismos sin IA que cierran/retoman solos, y a Franco solo lo que unicamente el puede hacer.

## Que se hizo (orden real)
1. ver_plan (Unlimited activo) + listar_clones (saldo) en vivo ANTES de tocar nada: cimiento correcto.
2. Pixel CP CEREBRO 2: el estado.md ya decia LANZADA; los 4 avisos de la torre eran viejos -> cerrados.
3. lanzar_clon_paises con varios paises fallo ("no se pudo consultar"); con 1 pais anduvo -> regla DE A 1 PAIS.
4. Biblia RO bloqueada por upsell >300 USD (precio RON cargado como USD) y principal por link de Drive -> 299 USD y PDF subido; efecto colateral: subir PDF quita el link de entrega (RO entregaba 1 libro en vez de 4) -> repuesto tras el clon.
5. Regla del clon por el boton de Impultienda guardada en todos los moldes (fuente: [[ficha-regla-clonar]]).
6. Torre: reconciliar_pendientes.py (aviso se cierra solo contra estado.md; boton bloqueado si dato >15 min).
7. Fork/trabajador murieron por error de cobro de Claude (403 oauth_org_not_allowed) -> Pesebre FR quedo huerfana; colgados.py solo veia vivos quietos -> colgados.huerfanas (40 min, 2/dia). Prueba real: S/O EE retomada sola 23:00 y cerrada LANZADA 23:01.

## Errores y su causa
- Preguntar a Franco por la declaracion: correcto la 1ra vez (la tool lo exige), pero debio pedirse junto con la orden general para no gastar un ida y vuelta.
- Lanzar 2 clones con varios paises 2 veces iguales antes de probar 1 pais (regla 2 intentos iguales = otra via).
- Subir PDF sin leer que pisa el link de entrega: leer `link_anterior_quitado` del resultado y reponer en el mismo paso.
- Prometer "el vigilante lo cubre" sin que existiera el caso huerfano: verificar el mecanismo antes de prometer (regla 9).
- Fork de vigilancia de horas con modelo caro: un sondeo de horas va en script sin IA (vigilante), nunca en un agente.

## Mejoras para la proxima (calidad, velocidad, tokens)
- Antes de clonar: ver_clon_paises de 1 pais por tienda en paralelo; leer `bloqueos` y `pdfs_para_subir` y arreglarlos antes de lanzar.
- Toda espera larga (clon, aprobacion) = marcador en estado.md + vigilante, cero agentes esperando.
- Un solo mensaje final; no repetir "nada cambio" en cada aviso de hook.
- Chat paso 150k por leer resultados enteros de Impultienda (listas de ebooks): pedir solo lo necesario.

## Razonamiento que sirvio
Primero distinguir "lo puede hacer Claude" vs "solo Franco" (plata: tokens; derechos: declaracion). Todo lo demas se resuelve sin preguntar. Y desconfiar de la torre: la fuente es el estado.md y la API en vivo.

## Actualizacion 23:10
Franco (23:03, otro chat) dejo SIN efecto el clon por boton mientras Impultienda cobre tokens: clon manual como antes (fuente [[ficha-regla-clonar]]). Lo de bloqueos y link de entrega vale solo si se vuelve al boton. Leccion: un ESPERA-RECURSO que deja de valer se anula en el estado.md, si no el vigilante nunca retoma (caso Pesebre HR/PT, retomados a mano 23:10).
