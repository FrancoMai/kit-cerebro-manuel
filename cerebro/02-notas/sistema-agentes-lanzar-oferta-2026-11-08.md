---
type: nota
created: 2026-11-08
tags: [cerebro-ia, meta-ads, productos-digitales]
source: "yo, sesion 2026-11-08 (Franco pidio el mismo sistema de agentes que Luca, autonomo y auditado); modelo de origen: [[metodo-mentor-luca-resumen]]"
status: activa
moc: "moc-cerebro-ia"
aliases: ["Sistema de agentes de lanzamiento"]
---

# Sistema de agentes de lanzamiento (modelo Luca, con el cerebro de Franco)

## Punto clave
Orquestador (la sesion, skill `lanzar-oferta`) + un trabajador y un auditor por etapa + un `aprendiz`. Nada avanza sin APROBAR; error repetido 3 veces = causa raiz y checklist. Franco solo da oferta + presupuesto y la orden "lanza X".

## Flujo
Oferta -> (landing + ebook + videos en paralelo) -> Meta -> cierre. Cada paso: trabajador -> auditor -> arreglo (max 3 vueltas) -> siguiente. Tabla completa en la skill `lanzar-oferta` ("Mapa de agentes").

## Agentes (en `.claude/agents/` del cerebro)
- Trabajadores: `oferta-investigador` (usa espia-ofertas, desarme-completo, quien-cobra, cloaker-xray), `landing-constructor`, `ebook-constructor`, `creador-creativos`, `buscador-anuncios-ganadores-ps`, `meta-armador`.
- Fuente unica de reglas: [[reglas-de-franco-para-agentes]]. Todo agente la lee primero; `aprendiz` le agrega cada correccion de Franco ("Checklist aprendido") y asi no se repite.
- Auditores (solo lectura): `landing-auditor`, `ebook-auditor-previo`, `ebook-auditor`, `meta-auditor`, `congruencia-auditor`, mas `jurado-anuncios` (skill) y `atencion-auditor` (clientes).
- Mejora: `aprendiz` (lecciones, INDEX, parches propuestos).

## Por que asi
- Un subagente no puede llamar a otros: el orquestador es la sesion principal.
- Los auditores relean desde el conector (artefacto), no confian en quien armo (regla 9).
- Ahorro de tokens (regla 49): cada agente recibe la ruta de `oferta.md` y lo aprobado, no el chat.
- Plata: todo se arma en PAUSA; activar exige la orden de Franco (reglas 14 y 28).

## Limites honestos
- Reduce errores y los atrapa antes de gastar; no promete cero errores. Lo que no audita un agente (voz en polaco, gusto de Franco) va en una lista "esperando a Franco".
- Los agentes nuevos se cargan al abrir un chat nuevo. No se probaron todavia en una oferta real: la primera corrida es la prueba, y el `aprendiz` ajusta lo que falle.
- GARANTIAS POR HOOK (2026-11-08, `herramientas/hook-garantias-agentes.py`, registrado en settings.json): (1) correccion de Franco -> el turno no cierra sin llamar a `aprendiz`; (2) activar en Meta se bloquea sin orden de Franco + APROBAR de meta/landing/congruencia-auditor (las marcas las guarda el hook; crear/editar en Meta invalida la del meta-auditor; "sin auditor" lo salta). Secuencia estricta y `estado.md` por oferta: ver skill lanzar-oferta.
- Limites honestos: los hooks cargan al abrir chat nuevo; nombres de campos de SubagentStop supuestos (hay respaldo por transcript), probar en la primera corrida real; marcas globales, no por oferta; el Stop bloquea una sola vez (la marca se reinyecta en el mensaje siguiente). Orden de etapas B/B2/D y ebook-auditor-previo antes de gastar: procedimiento, no hook.
- `portada-auditor` (creado por otro chat): auditor de portadas previo/posterior; se usa en B2 y en upsells antes de gastar APIMart.
