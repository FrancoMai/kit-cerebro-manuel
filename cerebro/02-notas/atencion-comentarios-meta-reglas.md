---
type: nota
created: 2026-11-07
tags: [meta-ads, productos-digitales]
source: "Adaptado de [[atencion-cliente-manual-referencia]] (artifact de tercero). Reglas de respuesta; los endpoints no estan verificados en vivo."
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Comentarios de Meta: reglas de respuesta"]
---

# Comentarios de Meta: reglas de respuesta

## Punto clave
Comentarios de anuncios y de posteos organicos (Facebook e Instagram). Respuesta corta en el mismo idioma del comentario.
Antes de publicar, el filtro descarta cualquier respuesta con links, precios en numeros o "escribinos por privado".

## Reglas por tipo
- **Pregunta de compra** (formato, idioma, para quien, que trae): responder ahi mismo, completo.
- **Palabra clave del anuncio**: en organico, privado con el link de la tienda + respuesta publica corta.
  Privado desde comentario: 7 dias (ver [[atencion-mensajes-ventanas-meta]]).
- **Elogio o emojis**: respuesta calida y corta.
- **Negativo, reclamo o spam**: ocultar primero. Borrar solo si Franco lo pide. Las etiquetas sin texto se dejan.
- **Duda sobre plata, reembolso o queja seria**: no responder. Escalar a Franco.

## Control del filtro (chequeo en `reglas.py`)
- Sin links, sin precios en numeros, sin "por privado".

## Pendiente
- Un solo criterio para anuncios y organicos (el manual usa dos). Decision de Franco.
