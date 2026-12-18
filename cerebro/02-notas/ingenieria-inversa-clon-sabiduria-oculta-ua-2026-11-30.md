---
type: nota
created: 2026-11-30
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "Claude, sesion 2026-11-30 (clon S/O JP -> UA)"
---
# Ingenieria inversa clon Sabiduria Oculta Ucrania 2026-11-30
## Punto clave
Record de velocidad: orden -> LANZADA en ~60 min (worker 44 min, 1 sola corrida, auditores en 1 vuelta, 4/4 anuncios aprobados a los 15 min, 0 rechazos). Molde vigente: `_staging/oferta-sabiduria-oculta-ua/worker-clon.txt`. Lo que costo de mas: una corrida extra por 2 avisos que el worker debio cerrar solo.

## Razonamiento que funciono
1. Skill clonar-oferta -> molde = ultimo clon aprobado en 1 vuelta (SK), adaptado con reemplazos + grep de restos (0 restos de SK).
2. Molde por familia de idioma: cirilico -> scripts de RS/BG (no de CZ).
3. Riesgos propios del pais metidos en el prompt ANTES de gastar: Meta permite UA? pasarela cobra tarjetas UA? (si no: NO LANZADA con motivo).
4. Chat principal liviano: 1 worker en fondo, leer solo VEREDICTO-FINAL + CIERRE-UA; vigia lanzado por el chat (no por el worker).

## Errores y mejora
| Error | Costo | Mejora |
|---|---|---|
| candado `tomar` fallo: estado.md sin el id | 1 llamada | escribir `id: <slug>` en estado.md antes de `tomar` |
| sed corrido 2 veces (1ra a /dev/null) | tokens | adaptar el molde con UN script .py de reemplazos + grep de restos |
| worker marco "checkout pide direccion" (estaba apagado: campos ocultos en HTML lo engañaron) | 1 corrida extra | medir campos VISIBLES en /checkout?country=XX dentro del worker; un aviso no medido no se reporta |
| 3 bonos de relleno de duplicar_tienda quedaron | misma corrida extra | paso fijo del worker: listar_productos bonus tras duplicar y borrar relleno por panel antes del auditor |
| worker cerro LANZADA con 2 avisos resolubles | regla AR (0 avisos resolubles) | prompt: "aviso resoluble = resolverlo antes de VEREDICTO-FINAL" |
| chat principal arranco en ~150k (contexto fijo) | tokens por turno | clon en chat nuevo; respuestas del chat <=6 lineas |
| borrador ajeno (Corea, otro chat) en la cuenta | nada | AVISO, no se toca (correcto) |

## Para el proximo clon
Copiar worker-clon.txt de UA, cambiar pais/idioma/moneda/fecha con script, agregar los 3 pasos nuevos (id en estado, bonos relleno, campos visibles), lanzar, esperar VEREDICTO-FINAL, lanzar meta-vigia, liberar candado.
