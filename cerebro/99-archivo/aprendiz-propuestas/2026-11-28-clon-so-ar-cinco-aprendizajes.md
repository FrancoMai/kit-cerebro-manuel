# Propuesta aprendiz 2026-11-28: clon S/O JP -> AR (5 aprendizajes)
Fuente: _staging/oferta-sabiduria-oculta-ar/estado.md. Recurrencia: ninguna llega a 3 strikes.

## 1) Auditor no lee CAMBIO DE ORDEN (ADD)
- Senal: auditor marca falla algo que Franco cambio a proposito a mitad de camino.
- Causa raiz: los auditores juzgan contra la regla general sin leer las ordenes nuevas del estado.md.
- Leccion: `04-lecciones/2026-11-28-auditor-lee-cambio-de-orden-antes-de-juzgar.md`
---
type: leccion
created: 2026-11-28
tags: [cerebro-ia, productos-digitales]
status: activa
moc: moc-cerebro-ia
---
# Auditor lee CAMBIO DE ORDEN antes de juzgar
## Punto clave
Una orden de Franco a mitad de camino (CAMBIO DE ORDEN en estado.md) manda sobre la regla general. Antes de dar CORREGIR, el auditor hace grep "CAMBIO DE ORDEN" en el estado.md y no marca como falla lo que Franco pidio.
Ejemplo: Franco prendio Transferencia en una tienda clon para probar; el auditor la marco como 2da pasarela.
Accion: paso 0 de todo auditor de clon/oferta: grep "CAMBIO DE ORDEN" en _staging/<oferta>/estado.md.
- INDEX: `- **Vas a auditar una oferta o clon** -> grep "CAMBIO DE ORDEN" en su estado.md; lo que Franco cambio a proposito no es falla. [[2026-11-28-auditor-lee-cambio-de-orden-antes-de-juzgar]]`
- Checklist (clon-auditor, meta-auditor, landing-auditor): `2026-11-28 auditores: antes de juzgar, grep "CAMBIO DE ORDEN" en estado.md; lo ordenado por Franco no se marca falla. [[2026-11-28-auditor-lee-cambio-de-orden-antes-de-juzgar]]`
- Parche: clon-auditor y meta-auditor, seccion Paso 0, agregar esa linea al final.

## 2) start_time: orden escrita manda sobre patron (UPDATE INDEX linea 140)
- Senal: meta-auditor exige start_time manana 00:00 cuando la orden del clon dice "al activar".
- Causa raiz: el auditor aplica el patron por defecto aunque la orden escrita del pedido diga otra cosa.
- UPDATE: en la leccion 2026-11-26-bidcap-copiar-por-partes-no-campana-entera y en INDEX linea 140, agregar: "salvo orden escrita del pedido (ej. start_time = al activar): manda la orden".
- Checklist (meta-auditor): `2026-11-28 meta-auditor: start_time por defecto manana 00:00 Paris; si la orden escrita del pedido fija otro, manda la orden, no el patron. [[2026-11-26-bidcap-copiar-por-partes-no-campana-entera]]`

## 3) Clon sin voz si el original no tiene voz (ADD checklist, sin leccion nueva)
- Causa raiz: el worker siguio el prompt (agregar voz) en vez del original (regla 70: el original manda).
- Checklist (clon-videos): `2026-11-28 clon-videos: si el video original no tiene voz (solo musica), el clon tampoco; el original manda sobre el prompt (regla 70). [[procedimiento-clonar-oferta-otro-mercado]]`
- Parche: clon-videos, seccion reglas, agregar la linea.

## 4) Ramas post-compra en tienda nueva (UPDATE INDEX linea 93)
- Senal: rama rechaza apunta a la oferta equivocada y conectar_oferta_postcompra no deja cambiarla porque ya tiene oferta debajo.
- Causa raiz: se crearon las ofertas fuera del orden de ramas del original.
- UPDATE INDEX linea 93, agregar: "‖ [Tienda nueva con crear_tienda] crear las ofertas en el orden de ramas del original y ver_postcompra despues de cada una (rama con oferta debajo ya no se reconecta)."
- Checklist (clon-tienda, postcompra-constructor): `2026-11-28 funnel post-compra en tienda nueva: crear ofertas en el orden de ramas del original y verificar con ver_postcompra antes de crear la siguiente. [[2026-11-08-impultienda-postcompra-otro-idioma-revisar-widgets-y-ramas]]`
- Parche: clon-tienda, paso 7, sumar la verificacion por oferta.

## 5) Mercado hispano: libro original en espanol, no traducir (ADD checklist)
- Causa raiz: el flujo de clon asume traducir siempre, y los libros de S/O ya existen en espanol original.
- Checklist (clon-traductor, skill clonar-oferta): `2026-11-28 clon a mercado del idioma original del libro: usar los PDF originales, no traducir ni regenerar. [[procedimiento-clonar-oferta-otro-mercado]]`
- Ejemplo (solo en la nota de procedimiento): S/O, PDF en Downloads/.../LIBROS PDF ORIGINALES.
