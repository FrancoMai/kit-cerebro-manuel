# Propuesta aprendiz: atencion cubre todos los buzones, todas las paginas y 2 veces por dia

Accion: ADD (leccion nueva) + UPDATE linea 41 de INDEX no; linea nueva aparte. Sin recurrencia (1ra vez de esta causa).
Fuente: Franco, sesion 2026-11-30.

## Senal de deteccion
Cliente reclama "no respondieron" / "no llego el libro" dias despues; mail llegado despues de la corrida diaria espera ~24 h.

## Causa raiz
El alcance de la tarea de atencion se definio por buzon y horario fijos (solo Emprende, 1 pagina, 1 corrida 02:30), no por "todo mail de cliente en <12 h".

## Leccion propuesta (04-lecciones/2026-11-30-atencion-cubrir-todos-los-buzones-y-paginas.md)
---
type: leccion
created: 2026-11-30
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-30"
---
# Atencion: cubrir todos los buzones, todas las paginas, 2 corridas
## Punto clave
Atencion mide cobertura, no ejecucion: todo mail de cliente (cualquier buzon donde escriba) se contesta en <12 h. Antes de culpar al bot, mirar log + horario (1 comando).
## Accion
1. Diagnostico: atencion-diaria.log + horario de la tarea antes de abrir Gmail.
2. Corridas 02:30 y 14:30. Leer TODAS las paginas de 7 dias e hilos donde el cliente re-escribio; contestar hasta su "gracias".
3. Cuenta personal (u/0): solo clientes, conector Gmail `in:inbox -from:<proveedores>` y su reply (mas barato que Chrome).
3b. Emprende: Chrome de trabajo (turnos.py) -> borradores json -> atencion-auditor -> enviar-cdp.js -> verificar en #sent.
4. Links de libros: tabla unica idioma->link Drive, nunca buscar en Drive cada vez.
5. Nunca preguntar a Franco (regla 28 y nunca escalar).
Ejemplo: pedido de libro NL 4 dias sin respuesta en u/0.

## Linea de INDEX (area productos-digitales / atencion)
- **Atencion o cliente dice que nadie respondio** -> [[2026-11-30-atencion-cubrir-todos-los-buzones-y-paginas]] todo buzon (u/0 solo clientes), 7 dias todas las paginas, 02:30+14:30; primero log+horario.

## Linea de checklist (<=220)
2026-11-30 atencion-triage: atiende todo buzon con clientes, 7 dias todas las paginas y re-mensajes, 2 corridas/dia. [[2026-11-30-atencion-cubrir-todos-los-buzones-y-paginas]]

## Parches (no aplicados)
- agente atencion-auditor, seccion formato de salida: devolver el texto corregido en el campo que lee enviar-cdp.js (no inventar campos como `anca_texto_corregido`).
- herramientas/atencion-diaria.prompt.md: ya corregido por el chat (u/0, paginas, 14:30).
- nota procedimiento-atencion-gmail-<mail-soporte>: agregar tabla idioma->link Drive de libros.
- CLAUDE.md regla 72: anotar Atencion 14:30 en "Fuera de franja por orden de Franco".

APRENDIZAJE: atencion se mide por cobertura (todo buzon, toda pagina, respuesta <12 h), no por que la tarea corrio.
