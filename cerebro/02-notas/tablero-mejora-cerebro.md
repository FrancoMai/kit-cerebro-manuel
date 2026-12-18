---
type: nota
created: 2026-12-14
tags: [cerebro-ia, finanzas]
status: activa
moc: pendiente
source: "tablero-mejora.py (automatico)"
---
# Tablero de mejora del cerebro (semana 2026-12-07 a 2026-12-13)

## Punto clave
Mide si los cambios del cerebro mejoran el negocio (regla MEJORA COMPROBADA, [[ficha-regla-forma-trabajo]]). Se regenera cada lunes 03:25 AR.

## Negocio
- Ventas Impultienda (todas las tiendas, con y sin UTM): 326 ventas, 11226.28 USD — fuente: Impultienda estadisticas por tienda (109/109 tiendas leidas; USD con open.er-api.com)
- Gasto Meta: 9516.70 USD — fuente: Meta Graph insights (meta_ads.py, solo lectura) act_<CUENTA_META>+act_<CUENTA_META>
- Ganancia neta: 1125.81 USD — calculo: ventas Impultienda x 0,948 - gasto Meta (regla 29)
- AOV: 34.44 USD por venta (ingresos incluyen upsells post-compra) — fuente: Impultienda estadisticas
- Conciliacion: logs/impul-ventas.json (solo ventas con UTM de campana) da 317 ventas, 10996.02 USD; diferencia 230.26 USD = ventas sin UTM/organicas, upsells y 0 campanas que el robot de UTM no pudo leer ("fallas"). La version vieja del tablero usaba solo ese archivo.
- Ofertas ganadoras (algun mercado con ROAS real >=1,8 desde el lanzamiento) en las ultimas 10 ofertas nuevas con 40+ USD gastados: 3/10 = 30% (La Mente Estoica, Tablas y Bocados para las Fiestas, Biblia Etiope de 88 libros) — fuente: ventas Impultienda por tienda / gasto Meta por mercado (_staging/torre/ofertas.json)
- Conciliacion con el registro: linea base del 10/12 = 2 de 10 ([[vision-franco-maquina-10-de-10-2026-12-10]]); si difiere, es porque la ventana de 10 ofertas avanzo (entran las nuevas, salen las viejas) o porque una oferta cruzo 1,8 o bajo de 1,8.

| inicio | oferta | mejor mercado | ventas Impultienda USD | gasto Meta USD | ROAS real |
|---|---|---|---|---|---|
| 2026-12-10 | 30 Noches | Brasil | 0.00 | 69.59 | 0.00 |
| 2026-12-10 | Carpeta de Emergencia Familiar | Chequia | 19.86 | 46.36 | 0.43 |
| 2026-12-09 | La Mente Estoica | Japon | 305.91 | 116.95 | 2.62 |
| 2026-12-04 | Tablas y Bocados para las Fiestas | Corea del Sur | 78.29 | 23.92 | 3.27 |
| 2026-12-04 | Biblia Etiope de 88 libros | Ucrania | 87.78 | 46.75 | 1.88 |
| 2026-12-04 | El Libro de los 200 Rituales | Rumania | 0.00 | 51.68 | 0.00 |
| 2026-12-04 | La Botica Olvidada de la Abuela | Rumania | 0.00 | 47.65 | 0.00 |
| 2026-12-04 | Velas Comestibles de Navidad | Rumania | 0.00 | 44.80 | 0.00 |
| 2026-12-02 | Numeros de los Angeles | Rumania | 0.00 | 46.92 | 0.00 |
| 2026-11-30 | Biblia en Historieta | Rumania | 71.62 | 102.27 | 0.70 |

## Costo del set fijo (ultima medicion)
Fuente: _staging\medicion-cerebro\settings-antes-candado.json
| tarea | calidad | tokens | segundos |
|---|---|---|---|
| hooks | None | None | None |

## Cambios del cerebro esta semana (para atribuir)
- 2026-12-14 orden: contracargos diario 14/12, #5639445 S/O PT respondido
- 2026-12-13 guardado-auto: margen de error 0 y Luca sin subir 13/12
- 2026-12-13 guardado-auto: Claude audita todo, torre fiable (13/12)
- 2026-12-13 guardado-auto: criterio de duplicados y rechazados en auditoria de campanas (13/12)
- 2026-12-13 orden: limpieza de disco segunda parte 2026-12-13 (41,5 -> 71,8 GB)
- 2026-12-13 guardado-auto: limpieza de disco opcion 1 sin romper nada (13/12)
- 2026-12-13 orden: costo de ilustraciones por oferta y estado de lanzamientos 13/12
- 2026-12-13 guardado-auto: criterio limpieza de disco e iCloud-Liberar (13/12)
- 2026-12-13 orden: 5 ofertas ronda 2 Studio Facile en cola 14/12, regla subnicho con demanda y plata, Firecrawl por API directa, leccion modelar con datos
- 2026-12-13 orden: rescate AOV 1 producto + agregar todas + moneda unica (reglas, moldes, avance cola)
- 2026-12-13 orden: contracargos semanal 2026-12-13 (76/48 = 61,3%, playbook actualizado)
- 2026-12-13 orden: contracargos diario 2026-12-13 (0 nuevos, #4920871 ganado)
- 2026-12-13 aprende: archivar 315 propuestas del aprendiz procesadas
- 2026-12-13 guardado-auto: auditores antes de lanzar confirmado por Franco
- 2026-12-13 orden: HOT hilo torre en vivo + autoresolutor
- 2026-12-13 orden+aprende: torre resolutor automatico (nada espera a Franco), ESPERA-RECURSO, auditores antes de lanzar; lecciones trabajo-trabado r2 y heredoc r4
- 2026-12-12 aprende: piloto de cambio masivo en ficha anuncios-meta
- 2026-12-12 aprende: decisiones PREGUNTAR del aprendiz y compactar INDEX
- 2026-12-12 guardado-auto: orden idiomas 14/12 al diario
- 2026-12-12 guardado-auto: criterio escala mira lo ya intentado y feedback de envio en la torre
- 2026-12-12 guardado-auto: mercados todos por datos, anuncios sin dias, estado vivo, torre liviana
- 2026-12-12 resuelto-auto: alarma memoria de chats
- 2026-12-12 orden: cola de ofertas (en cola) y tope 10 campanas por cuenta
- 2026-12-12 orden: un solo Chrome de trabajo 9333, sin pedir login (ojos.py y montar-impultienda blindados)
- 2026-12-12 orden: criterio de pais y 5 ofertas de Navidad elegidas (tanda 3)
- 2026-12-12 orden: banco de ideas sin filas duplicadas 234-235
- 2026-12-12 orden: 5 ideas de Navidad elegidas por Franco + competencia tanda 3
- 2026-12-12 orden: 10 ideas de Navidad al banco de ideas (2026-12-12)
- 2026-12-12 orden: hook-regla77 hace cumplir la regla 77 (todo en el mensaje final)
- 2026-12-12 aprende: regla de forma que choca con el prompt del entorno va por hook (regla 77)
- 2026-12-12 orden: ventas conciliadas (Impultienda manda, bot nunca frena), Tablas ganadora, acierto de ofertas e investigacion sin cortes
- 2026-12-12 orden: corrige linea pegada en diario 12/12 (pasarelas)
- 2026-12-12 orden: pasarelas y gasto de Meta hoy (Stripe vs Impul Pay, activa = gasto Meta)
- 2026-12-12 resuelto-auto: respaldo CP al dia (arreglo BadGzipFile)
- 2026-12-12 guardado-auto: bot Luca nunca frena por datos incompletos (diario)
- 2026-12-12 guardado-auto: bot Luca cruza todas las fuentes antes de decidir (Franco 12/12)
- 2026-12-12 resuelto-auto: alarma orden sin dueno era prueba de carga
- 2026-12-12 orden: INDEX enlaza lecciones 11-12/12 (permiso, hook, autorreparacion)
- 2026-12-12 orden: fichas de reglas inyectadas por hooks, bucle de aprendizaje nocturno, autorreparacion, mejora comprobada y tablero de negocio (videos Claude 11-12/12)
- 2026-12-12 orden: reporte Telegram lee CP CEREBRO por Graph (MCP no habilitado), CP CEREBRO 2 sigue por MCP
- [ficha] 2026-12-12 10:33 agregar anuncios-meta v2026-12-12: Vigia/apelaciones: antes de apelar un rechazo, releer effective_status por Graph API y sacar del pedido los DELETED/ARCH
- [ficha] 2026-12-13 02:51 compactar forma-trabajo: 1 lineas -> ficha-detalle-forma-trabajo
- [ficha] 2026-12-13 02:51 agregar forma-trabajo v2026-12-13: Antes de lanzar un auditor, probar lectura (cuota MCP Impultienda -32005, Graph code 17); sin lectura usar otra via igua
- [ficha] 2026-12-13 02:51 agregar anuncios-meta v2026-12-13: Anuncios nunca se crean ni rehacen entre 00:00 y 00:30 AR (Graph code 17 por saturacion): programar 00:35; tras code 17
- [ficha] 2026-12-14 02:51 compactar forma-trabajo: 1 lineas -> ficha-detalle-forma-trabajo
- [ficha] 2026-12-14 02:51 agregar forma-trabajo v2026-12-14: Antes de generar imagenes o videos medir disco libre de C: <30 GB = ESPERA-RECURSO (lanzar-trabajador.ps1 ya frena <20 G
- [ficha] 2026-12-14 02:51 agregar anuncios-meta v2026-12-14: Antes de reportar una oferta+pais de un plan (relanzar, renovar, escalar) como pendiente o faltante, listar por API en C
- [autorreparacion] 2026-12-12 10:29 zz-prueba-autorreparar-2026-12-12: NO ES TU CANDADO (candado de chat-ajeno-prueba), 3 intentos -> carpeta propia zz-prueba-autorreparar-2026-12-12-auto-1029 -> AUTORREPARADO
- [autorreparacion] 2026-12-14 01:20 Cerebro-Escala-Presupuesto: error 1 en la corrida 2026-12-14 01:00 (visto por la torre) -> NO RESUELTO
