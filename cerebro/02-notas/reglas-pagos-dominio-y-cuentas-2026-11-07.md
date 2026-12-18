---
type: nota
created: 2026-11-07
tags: [productos-digitales, meta-ads]
status: activa
moc: "[[moc-productos-digitales]]"
source: "artefacto publico de autor desconocido ('Reglas del cerebro v4', nov 2026), leido por resumen. Aprobado por Franco el 2026-11-07 (orden: instalar lo NUEVO y COMPLEMENTA; excluir el tope de 200 escrituras y la seccion de seguridad de cuenta)."
aliases: ["Reglas de pagos, dominio y cuentas"]
---

# Reglas de pagos, dominio y cuentas (de tercero, aprobadas por Franco)

## Punto clave
Cuatro reglas que el cerebro no tenia: no reintentar pagos en cuentas desactivadas por 24 h, verificar el dominio antes de anunciar, no mostrar anuncios de antes/despues, y no usar persona de IA si el cobro depende de Stripe. Fuente de tercero: validar con un caso real antes de darla por probada.

## Reglas
- **Pagos:** no reintentar cobros en una cuenta de pagos desactivada durante 24 h. Esperar y revisar el motivo antes de volver a intentar.
- **Stripe y PayPal:** el cobro local se confirma antes de prender anuncios (complementa la regla 16: cobro antes que anuncios).
- **Dominio:** antes de anunciar, el dominio de la tienda tiene que estar verificado (Impultienda: `impultienda_verificar_dominio`). Si el dominio es nuevo, se verifica la disponibilidad por RDAP.
- **Anuncios:** nada de "antes y despues" (la fuente lo marca como riesgo de politica de Meta).
- **Personas de IA:** si el cobro depende de Stripe, no se usa persona de IA en el anuncio (ver [[metodo-6c-persona-ia-habla-a-camara]]).

## Relacionado
- [[medios-de-pago-locales-por-pais]] — medios de pago por pais.
- [[procedimiento-conectar-stripe-y-pixel-impultienda]] — conexion de Stripe y pixel.
- [[contracargos-limite-0-80-y-como-responderlos]] — limite de contracargos.
