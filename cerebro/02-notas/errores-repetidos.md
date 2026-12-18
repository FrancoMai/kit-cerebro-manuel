---
type: nota
created: 2026-12-12
tags: [cerebro-ia, aprendizaje]
status: activa
moc: pendiente
source: "Franco, 2026-12-12 (via coordinador)"
---
# Errores repetidos (lista viva)

## Punto clave
La arma el bucle nocturno Cerebro-Aprendizaje-Diario desde las correcciones de Franco (logs/correcciones-franco.jsonl del hook GARANTIA), propuestas del aprendiz y el diario. Error que aparece 2+ veces = se resuelve con hook, script o compuerta de auditor (nunca solo texto). RESUELTO solo si no se repite en 14 dias.

## Lista
| error | veces | fechas | arreglo (hook/script/compuerta) | estado |
|---|---|---|---|---|
| Tarea o trabajo trabado avisa URGENTE a Franco en vez de resolverse | 3+ | 2026-11-09, 2026-12-02, 2026-12-12 | script autorreparar.py en lanzar-trabajador.ps1 y fichas-continuar.ps1 + salud-tareas -> reparador 04:00 | EN OBSERVACION hasta 2026-12-26 |
| Regla copiada en moldes que se desactualiza respecto de la ficha | 2+ | 2026-12-11, 2026-12-12 | hook-candado-reglas.py (bloquea copia) + sacar-copias.py | EN OBSERVACION hasta 2026-12-26 (hook pendiente de registrar) |
| VEREDICTO-FINAL LANZADA sin APROBAR de todos los auditores (o con un CORREGIR reinterpretado) | 7+ | 2026-12-12 (25 de 31 ofertas), 2026-12-13 (6 propuestas del aprendiz) | hook-veredicto-gates.py (PreToolUse Edit/Write: corre chequeo-lanzamiento.py y bloquea LANZADA si NO LISTO; probado con oferta-alma-gemela-ro = bloqueo) | EN OBSERVACION hasta 2026-12-27 |
| Auditor devuelve CORREGIR solo por no poder leer (cuota MCP, Graph code 17) | 2 | 2026-12-12, 2026-12-13 | linea en ficha forma-trabajo (detalle) + falta compuerta en el auditor | ABIERTO |
| Disco C lleno frena armado de oferta (HACCP RO, Ecografia RO) y se pide a Franco liberar espacio | 6+ | 2026-12-13, 2026-12-14, 2026-12-15 | prevuelo de disco en lanzar-trabajador.ps1 (<20 GB = ESPERA-RECURSO, exit 4; probado 14/12 con umbral forzado) + linea en ficha-detalle forma-trabajo | EN OBSERVACION hasta 2026-12-28 |
| Cuenta asignada (CP CEREBRO 2) sin acceso al pixel de la tienda al armar anuncios | 2 | 2026-12-13 (Ecografia RO, 2 chats) | PREGUNTAR: chequeo en hook-armado-meta.py (shared_accounts) pendiente de decision | ABIERTO |
| Mensaje automatico de la torre ([AUTO]/RESPUESTA AUTOMATICA/relevo) leido como hecho de Franco o registrado como correccion suya | 55+ | 2026-12-14, 2026-12-15, 2026-12-16 (19 AUTO), 2026-12-17 (30 relevos/AUTO en cola) | es_de_agente ampliado en hook-garantias-agentes.py 2026-12-17 (cross-session, [AUTO], RESPUESTA AUTOMATICA, relevo mecanico, pedido de trabajador; probado 5 casos auto=True, 1 de Franco=False; respaldo en _staging/aprendizaje-diario-2026-12-17/respaldo) | EN OBSERVACION hasta 2026-12-31 |
| Clonar con el boton de Impultienda (cobra tokens) en vez del clon manual | 2 | 2026-12-14 (varios chats) | regla 70 + ficha clonar + skill clonar-oferta (CLON MANUAL) | EN OBSERVACION hasta 2026-12-28 |
| Tareas nocturnas sin reporte: Clarity-Diario "sin analisis tras 2 vueltas", Upsells-AB (OAuth vencido + aov-medicion.json.tmp inexistente), Analista-Anuncios sin resumen; Upsells-AB TypeError por JSON de claude -p sin normalizar | 4 | 2026-12-16, 2026-12-18 | reparador 04:00 / autorreparar.py; aov_diario.py normaliza fallas str o dict (reparador 2026-12-18) + linea ficha forma-trabajo (normalizar JSON de claude -p) | ABIERTO |
| Trabajador lanzado por tarea queda como ayudante y candado-oferta.py verificar le dice NO ES TUYA | 4 | 2026-12-10, 2026-12-11, 2026-12-16, 2026-12-17 (este mismo trabajo) | linea en ficha forma-trabajo 2026-12-17; falta arreglo en candado-oferta.py (ayudante = puede escribir / transferir al lanzar) | ABIERTO |
