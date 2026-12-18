# Propuesta: atencion al cliente, descarga fallida y libro gratis

Fecha: 2026-11-12
Accion: ADD (lecciones) + UPDATE (linea 19 de 02-notas/procedimiento-atencion-gmail-<mail-soporte>.md)
Recurrencia: 2da vez en atencion Gmail (2026-10-23 boton de descarga; 2026-11-07 reenvio sin verificar). Si se repite, 3er strike = checklist en el agente/procedimiento, no agente nuevo.

## Senal de deteccion
Cliente que no pudo descargar el libro, o que pide reembolso, o que no se sabe que producto compro.

## Causa raiz
El procedimiento de atencion mezclaba dos casos (descarga fallida vs. reembolso) y ofrecia libro gratis como respuesta general, sin verificar la orden ni el link de Drive del producto comprado.

## Leccion (propuesta)
---
type: leccion
created: 2026-11-12
tags: [ventas, productos-digitales]
status: activa
moc: moc-productos-digitales
source: "correccion de Franco, sesion 2026-11-12"
---
# Descarga fallida: link de Drive, no libro gratis

## Punto clave
- Problema de descarga = entregar el contenido del producto comprado: link de la carpeta de Drive de ESE producto, verificado en la orden.
- Libro gratis = solo para quien pide reembolso y no tiene solucion. Nunca como respuesta a un problema de descarga.
- Quien insiste en reembolso: no responder nada mas.

## Accion
1. Buscar la orden en Impultienda y el producto exacto comprado. Si no se sabe, verificarlo; no mandar varias carpetas.
2. Pasar el link de la carpeta de Drive de ese producto.
3. Enviado = verificado en Enviados. Correr el auditor solo, sin preguntarle a Franco; si algo no se sabe, usar la logica.

## Como se aplica
Caso de referencia: cliente que no podia descargar, respondido con la carpeta equivocada y con libro gratis. Se corrige con los pasos de arriba.
---

## Linea de INDEX (04-lecciones/INDEX.md, area productos-digitales / atencion)
- **Estas por responder a un cliente que no pudo descargar, pide reembolso o no sabe que compro** → mandá el link de la carpeta de Drive del producto comprado (verificado en la orden); libro gratis solo a quien pide reembolso sin solucion; reembolso pedido = no responder mas. [[2026-11-12-atencion-descarga-drive-no-libro-gratis]]

## Linea de checklist (max 220 caracteres)
2026-11-12 | atencion-cliente | Descarga fallida: mandar el link de Drive del producto comprado verificado en la orden; libro gratis solo si pide reembolso sin solucion. Ver [[2026-11-12-atencion-descarga-drive-no-libro-gratis]]

## Parche exacto de procedimiento (no aplicado)
Agente o skill: 02-notas/procedimiento-atencion-gmail-<mail-soporte>.md, seccion "Reclamos o pedido de reembolso" (linea 19).
Reemplazar "Se responde con ayuda concreta al problema (entrega, descarga, spam) y se ofrece contenido gratis para compensar" por: "Problema de descarga: link de Drive del producto comprado, verificado en la orden. Libro gratis solo a quien pide reembolso y no tiene solucion. Reembolso pedido: no responder mas."
