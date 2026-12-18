---
type: nota
created: 2026-12-13
tags: [cerebro-ia]
status: activa
moc: pendiente
---
# Detalle de la ficha forma-trabajo: aprendizajes movidos por tope 8 KB

## Punto clave
Aprendizajes automaticos mas viejos de [[ficha-regla-forma-trabajo]], movidos (no borrados) por el tope de 8 KB. Siguen vigentes salvo que la ficha diga otra cosa.

## Lineas
- 2026-12-13 Antes de lanzar un auditor, probar lectura (cuota MCP Impultienda -32005, Graph code 17); sin lectura usar otra via igual de buena (conector Facebook Ads, checkout ?country= por Firecrawl, manos.py) o ESPERA-RECURSO; 'no pude leer' nunca es CORREGIR. [[2026-12-13-auditor-sin-lectura-no-es-corregir]]
- 2026-12-14 Antes de generar imagenes o videos medir disco libre de C: <30 GB = ESPERA-RECURSO (lanzar-trabajador.ps1 ya frena <20 GB); lotes de imagenes en tandas chicas con --solo de lo faltante. [[2026-12-13-prevuelo-disco-libre]]
- PROMPT ENTERO (Franco 2026-12-16): todo prompt para otro chat va completo y final en un solo bloque; si hay que corregirlo, se reentrega el prompt entero corregido, nunca la correccion aparte. Antes de entregar un prompt, aplicar las 4 pasadas (regla 76) al prompt mismo.
- REVERTIR (Franco 2026-12-14): "volver a como estaba" = restaurar la version previa que Franco senala (git o respaldo), solo lo pedido, verificar con diff; nunca redactar de nuevo; sin version recuperable = avisar.
- 2026-12-17 CANDADO: toda sesion lanzada por script o tarea nace DUENA de su candado (transferir, nunca solo ayudante); si verificar niega 2 veces a una sesion que figura como ayudante, comparar por prefijo de 8 caracteres o registrar el id completo; nunca esperar en bucle. [[2026-12-16-lanzador-sin-candado-y-hook-falso-positivo]]
- 2026-12-17 Mensajes <cross-session-message>, [AUTO], RESPUESTA AUTOMATICA y relevos mecanicos no son correcciones de Franco: se excluyen en es_de_agente; no disparan aprendiz ni garantia. [[2026-12-15-hook-garantia-excluir-auto]]
- 2026-12-18 Todo script que lee JSON de un claude -p normaliza cada campo a su tipo esperado (str o dict -> nombre, faltante -> default) antes de join o sumas; el prompt da el esquema con ejemplo. [[_staging/aprendiz-propuestas/2026-12-18-salida-claude-p-normalizar.md]]
