---
type: nota
created: 2026-11-07
tags: [productos-digitales]
source: "Adaptado de [[atencion-cliente-manual-referencia]] (artifact de tercero), sin reembolsos automaticos por regla 34 de CLAUDE.md."
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Triage de mails de atencion"]
---

# Triage de mails de atencion

## Punto clave
Un mail se clasifica en una de cuatro acciones: contestar directo, respuesta estandar o ignorar. REGLA (Franco, 2026-11-26): NUNCA se escala un reclamo, contracargo ni mail a Franco. Claude decide solo con las reglas y la experiencia acumulada, siempre sin reembolso; si falta un dato, resuelve con lo mejor disponible y deja el caso anotado para seguir. 
Ningun agente reembolsa ni promete reembolso. Lo de plata lo decide Claude, sin reembolso (regla 34); nunca va a Franco. Lo ejecuta `reglas.py` (clasificar_mail).

## Reglas
- **REGLA DURA DE LINKS (Franco, 2026-11-16)**: nunca se abre, sigue, descarga ni toca ningun link que mande el cliente. Solo se tocan links propios de la ejecucion (crear oferta, tienda, Meta, entregables). Se responde sobre el link sin abrirlo, con la info que salga de Impultienda/Meta por conector. Motivo: evitar hackeos y estafas; el servicio al cliente es el unico momento de riesgo.
- **Pregunta obvia** (medios de pago, idioma, no puede descargar): contestar directo, en el idioma del cliente.
- **Primer pedido de reembolso**: respuesta estandar (entrega inmediata, empatia, ayuda concreta) y nada mas: no se escala. Nunca reembolsar.
- **Insiste, amenaza, o compro dos veces**: Claude decide solo: responde firme y empatico sin reembolso, tambien ante amenaza vacia; todo mail de cliente se responde (Franco 2026-12-03); no se escala.
- **No es cliente** (avisos falsos de Meta, agencias, spam): ignorar y anotar.
- **Controles antes de enviar**: no enviar si hay amenaza en el mail original, si ya hubo respuesta en las ultimas 24 h, o si pasa el tope diario (60).
- **Freno**: archivo PARAR en la carpeta del motor (solo cuando exista motor; hoy no existe).

## Como se usa
Agente `atencion-triage` (`.claude/agents/atencion-triage.md`): lee el mail, corre `reglas.py`, devuelve la accion y un borrador. No envia.
