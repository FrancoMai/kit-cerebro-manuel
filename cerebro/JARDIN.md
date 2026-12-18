# JARDIN — bitacora de curaduria

## Diagnostico 2026-11-23
antes: rotos: 11 (8 reales) | inbox: 0 | moc-pendiente: 0 | frontmatter incompleto: 0 | squeeze: 1 (ofertas 53 notas) | lecciones-viejas: 0
despues: rotos: 10 (7 reales) | resto igual
Los 7 rotos propuestos el 2026-11-07/08 ya no aparecen (resueltos en otra sesion).
Falsos positivos: fragmentos de codigo en surfeo-por-horario-pico-manual-operativo-de-terceros y 2026-10-13-meta-ads-pixel-de-la-landing-igual-al-de-la-campana.
Sin remoto: pull/push omitidos. Snapshot pre-curacion c8ca8f9. Parada: siguiente items solo con decision de Franco.

## Diagnostico 2026-11-07
antes: rotos: 10 (5 reales) | inbox: 0 | moc-pendiente: 17 | squeeze: 2 | caducados: 0 | lecciones-viejas: 0
despues: rotos: 10 (sin cambios, 5 reales) | inbox: 0 | moc-pendiente: 10 | squeeze: 2 | caducados: 0 | lecciones-viejas: 0
Falsos positivos del escaneo de rotos (no son enlaces): "x" (plantilla de CLAUDE.md/AGENTS.md/jardin.md),
fragmentos de codigo o regex en 02-notas/surfeo-por-horario-pico-manual-operativo-de-terceros.md,
04-lecciones/2026-10-13-meta-ads-pixel-de-la-landing-igual-al-de-la-campana.md y _adjuntos/anuncios-video/references/estilo.md.
Sin remoto: pull omitido (regla 1). Arbol tracked limpio al inicio: no hizo falta snapshot.
Proximo prioritario (corrida siguiente): moc-pendiente restante, 10 notas ya listadas en un MOC; solo falta el campo moc.

## Diagnostico 2026-11-08
antes: rotos: 11 (6 reales) | inbox: 0 | moc-pendiente: 0 | squeeze: 2 | caducados: 0 | lecciones-viejas: 0
despues: igual (ningun item ejecutable bajo la adenda: todo roto real exige crear nota o quitar enlace)
Nuevo roto real: feedback-estructura-libro-biblia-esqueje (memoria personal, no nota) en 04-lecciones/2026-11-07-ebook-sin-ilustracion-no-sigue-la-referencia.md.
Falsos positivos: [[CLAUDE]] (CLAUDE.md raiz) en memoria-de-claude-sobre-franco, y fragmentos de procedimiento-jardin-semanal-windows. Resto igual que 2026-11-07.
Sin remoto: pull omitido. Snapshot pre-curacion ya commiteado (644fccc).

## Para aprobar
- [x] RESUELTO 2026-11-23 (8 notas creadas en 02-notas con el mismo nombre). Enlaces a memorias personales (no son notas del vault): feedback-video-clips-distintos-sin-repetir, feedback-creativos-6-compuertas-video, feedback-video-definitivo-4-v3-es-el-molde, feedback-portada-de-libro-y-landing-estructura-ganadora, feedback-ganchos-virales-probados-siempre (en 02-notas/formato-edicion-video-obligatorio-2026-11-16.md); feedback-garantia-7-dias-ofertas-nuevas (reglas-de-franco-para-agentes); feedback-cuenta-meta-solo-francia (leccion 2026-11-15); feedback-sin-marca-de-agua-sello-portada (leccion 2026-11-16, ni siquiera existe en memoria). No se quitan: llevan el porque de reglas duras. Opciones: crear nota atomica por cada una o dejar asi.
- 2026-11-23 enlace roto 2026-11-19-trabajador-angosto-y-autochequeo-antes-del-auditor en reglas-de-franco-para-agentes.md (linea de chequeo-landing-nueva.py): la leccion nunca existio y ninguna leccion real cubre ese script. Opciones: escribirla via /aprende o quitar el enlace.
- 2026-11-23 squeeze: tag ofertas con 53 notas sin moc-ofertas (sigue la propuesta del 2026-11-07).
(propuestas que el jardinero no puede ejecutar solo: borrar, fusionar, renombrar, mover
o crear un MOC. Cada una con fecha y razon. Esta es la cola de decisiones del dueno.)
- 2026-11-07 enlace roto feedback-portada-upsell-distinta-y-coherente en 02-notas/checklist-preivuelo-lanzamiento.md y 04-lecciones/2026-10-31-upsell-no_reusa-portada-principal.md — apunta a una memoria personal, no a una nota del vault; no hay destino. Opciones: crear la nota atomica o quitar el enlace.
- 2026-11-07 enlace roto feedback-checkout-sin-telefono en 04-lecciones/2026-10-31-checkout-sin-telefono.md — mismo caso que el anterior (memoria personal, no nota del vault).
- 2026-11-07 enlace roto criterio-operacion-del-dueno en 02-notas/decisiones-oferta-2026-10-30.md — no existe. Posible destino: 02-notas/reglas-operacion-de-lautaro.md, pero no es seguro; lo decide el dueno.
- 2026-11-07 enlace roto perros-subnicho-pirotecnia-2026-11-02 en 02-notas/razas-perros-mas-comunes-argentina-2026-11-04.md y 02-notas/voz-cliente-perros-pirotecnia-2026-11-04.md — nota inexistente (hueco). Opciones: crear la nota o anotar el hueco en HOT.md.
- 2026-11-07 enlace roto pricing en 02-notas/reglas-ofertas-upsells-carritos-2026-11-07.md — es nombre de una skill, no una nota. Quitar el enlace o crear la nota de pricing.
- 2026-11-07 squeeze: tag ofertas con 35 notas y tag cerebro-ia con 26 notas, sin moc-<tema>.md propio (hoy cubiertos por moc-productos-digitales y moc-cerebro-ia, este ultimo con 9 enlaces). Propuesta: evaluar moc-ofertas y completar moc-cerebro-ia. Crear un MOC requiere confirmacion del dueno.
- 2026-11-08 enlace roto feedback-estructura-libro-biblia-esqueje en 04-lecciones/2026-11-07-ebook-sin-ilustracion-no-sigue-la-referencia.md — memoria personal, no nota del vault (mismo caso que los feedback-* del 2026-11-07). Opciones: crear la nota o quitar el enlace.

## Hecho
- [x] 2026-11-23 enlace roto en reglas-de-franco-para-agentes (regla de tools exactas) -> [[2026-11-11-agentes-no-reintentar-igual-y-salidas-grandes-a-archivo]], que dice lo mismo.
- [x] 2026-11-07 moc pendiente -> moc-meta-ads en 7 notas ya listadas en 03-mocs/moc-meta-ads.md (tope de 7 items de la corrida): agente-buscador-anuncios-ganadores-2026-11-04, agente-creador-creativos-2026-11-05, apimart-precios-oficiales-2026-11-02, coherencia-anuncio-pagina-producto-2026-11-04, decisiones-oferta-2026-10-30, estructuras-anuncio-oferta-2026-10-30, jurado-clientes-ideales-argentina-2026-11-04. Un commit por nota, cambio de una linea cada uno.

## Diagnostico 2026-12-11
antes: rotos: 24 (4 falsos positivos de codigo) | inbox: 0 | moc-pendiente: 8 | incompleto: 0 | lecciones-viejas: 0
despues: rotos: 17 | resto igual (tope de 7 items)
Cautela (pedido de Franco): no se borro, movio ni quito NINGUN enlace; solo se reapuntaron enlaces propios al nombre real del archivo.
Arbol sucio al inicio: NO se hizo snapshot porque incluia 440 borrados en _staging (oferta-manifestacion-oculta-it, oferta-higado-graso-pl, etc.) que estan comprimidos en .zip al lado; se commitea solo lo del jardinero.

## Para aprobar
- [x] RESUELTO 2026-12-11 (Franco: a proposito, para liberar espacio; commiteado) 440 archivos borrados sin commitear en _staging/ (oferta-manifestacion-oculta-it 411, higado-graso-pl 20, tipo-de-apego-ro 7, fegato-it 1, dolor-articular-it 1); hay .zip de manifestacion e higado. Confirmar que fue a proposito antes de que /orden los registre (siguen en git historico).
- 2026-12-11 10 enlaces a memorias feedback-* desde 02-notas (claude-md-detalle, tabla-rendimiento, ingenieria-inversa-*, aprendizajes-upsells): no son notas del vault; mismo caso que 2026-11-07. Crear nota o dejar.
- 2026-12-11 enlace roto patrones-ganador en ingenieria-inversa-relanzamiento-fegato-it-2026-11-24: no existe nota con ese nombre.

## Hecho
- [x] 2026-12-11 7 lecciones con enlace propio roto (nombre propuesto != archivo real) reapuntadas: 2026-12-01 token, 2026-12-03 migrar, 2026-12-03 pendientes, 2026-12-04 tareas MCP, 2026-12-05 vigia, 2026-12-05 schtasks, 2026-12-06 vigilante. Quedan 5 iguales para la proxima corrida (12-05 enhance-cta, 12-07 bateria, 12-08 nicho, 12-09 arreglo, 12-10 diagnostico) y 8 moc-pendiente.
- [x] 2026-12-11 (2da tanda, pedido de Franco) 5 lecciones con enlace propio reapuntadas; 9 notas moc-pendiente a su MOC; CLAUDE.md compactado a 39,7 KB (33, 65, 72 textual a detalle); VISION RECTORA guardada. Despues: rotos 12, moc-pendiente 0. Autocapacitacion diaria: Franco dijo "todavia no" (11/12).
