---
type: nota
created: 2026-11-25
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "medido en la sesion 2026-11-25 (logs y estado.md de _staging/oferta-sabiduria-oculta-dk)"
---

# Ingenieria inversa: clon Sabiduria Oculta -> Dinamarca (2026-11-25)

## Punto clave
Orden 07:27 -> campana publicada 08:59 (1 h 32) -> libro principal cargado 10:09 (2 h 42 en total). El cuello fue el libro: 4 clones (DK, FI, NO, SE) a la vez sobre las mismas 11 claves de Gemini = ~8.000 respuestas 429. La campana se publico ANTES del libro (falla de criterio, salvada por el start_time de manana).

## Medido
- 19 corridas `claude -p` (JP: 11). 1 orquestador (molde JP pasado por sed) + 13 trabajadores suyos + 5 mias (libro a Drive, Impul Pay, MobilePay x2, vigia).
- Auditores: clon-auditor 2 vueltas; meta-auditor 1 CORREGIR (faltaban enhance_cta e inline_comment al crear -> republicar, 4 creativos nuevos y borrar los viejos).
- Repetido de JP: subida de portadas con urllib 403 sin User-Agent (ya arreglado en JP y se volvio a escribir el script de cero).
- Vigia meta-vigia: 4/4 activos al primer control (15 min). OK.
- MobilePay: 3 corridas para cerrar que NO se puede (Stripe: cuenta de EE.UU.; Impul Pay: Impultienda no lo ofrece). Ya queda en [[regla-impulpay-o-stripe-por-pais]]; no se investiga de nuevo.
- Chat principal: 176k, sobre todo por 3 re-armados del Monitor (tope 30 min) y relays.

## Mejoras (aplicadas en la skill clonar-oferta)
1. **Libro primero y con claves propias:** cuando hay varios clones a la vez, repartir las claves de Gemini por clon (o en fila, uno detras del otro). Nunca 4 traducciones sobre las mismas 11 claves.
2. **Publicar en Meta SOLO con la linea LIBRO-PRINCIPAL: OK** en estado.md (el orquestador lo chequea con grep antes de publicar, no por instruccion suelta).
3. **El trabajador de libros termina CARGANDO el libro** (rclone a Drive + cargar_entregable), no solo con el PDF: ahorra una corrida.
4. **Payload de Meta con advantage_plus_creative_features (enhance_cta + inline_comment) desde la creacion:** evita el CORREGIR y la republicacion.
5. **Scripts reutilizables, no reescritos:** subir_portadas con User-Agent y montar libro latino quedan como molde en el clon anterior; copiar, no rehacer.
6. **Espera en el chat principal: un solo `until grep ... ; do sleep 60; done` en segundo plano** (sin tope de 30 min), no Monitor re-armado.
7. **Plantilla del orquestador:** `_staging/oferta-sabiduria-oculta-dk/worker-clon.txt` sirve de molde; se genera con sed cambiando pais, idioma, moneda, subdominio y fecha.
