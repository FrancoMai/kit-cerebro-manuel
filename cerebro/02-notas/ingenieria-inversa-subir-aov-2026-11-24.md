---
type: nota
created: 2026-11-24
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-24 (pedido de Franco: subir AOV en todas las ofertas activas)"
---
# Ingenieria inversa: subir el AOV en todas las activas (2026-11-24)

## Punto clave
El resultado salio (bumps al 40-60% y escalonados, bumps antes del pago, post-compra escalonado, robot diario vivo), pero en 9 vueltas con Franco y ~2,1M tokens de agentes. Casi todo el costo vino de prompts incompletos que obligaron a re-mandar al mismo agente. Proxima vez: UN prompt completo por frente con el checklist de abajo.

## Que paso (orden real)
1. Diagnostico con datos de Impultienda (estadisticas + metricas_postcompra de 4 tiendas): bien y barato. Hallazgo clave: toma de bump cae cuando el bump cuesta mas del ~50% del principal (India 50% vs Hungria 9%); bumps abajo del pago en celular.
2. Agente 1 bajo bumps con escalones fijos 0,45/0,50/0,55 -> en tiendas con 5 bumps quedaron 3 precios iguales (Franco lo marco como error).
3. Filtro "campana ACTIVE con gasto" dejo afuera Alemania, Chequia y Filipinas (nacidas hoy) -> segunda vuelta.
4. Italia S/O sin precio fijo local mostraba centimos raros -> tercera vuelta (Markets + mercado EUR).
5. Post-compra se dejo quieto "por el test de 1 dia"; Franco pregunto si se habia aplicado en todas -> cuarta vuelta, y despues la regla de escalonado obligo a cambiarlo igual (tests reiniciados).
6. Verificacion mobile en 3 de 16 tiendas -> Franco pidio las 13 restantes -> aparecio que 4 de 5 bumps S/O no tenian descripcion (tampoco el original) -> el agente freno por regla 70 -> otra vuelta para autorizar copy.
7. Robot: primero "solo mide y propone", despues "ejecuta solo", despues "desde 1 venta": 3 vueltas para una sola definicion.
8. Bumps y post-compra cambiados el mismo dia -> el robot queda 48 h sin pieza libre; 4 tests quedaron con 2 variables (diseno + precio).
9. Cierre: CLAUDE.md compartido con otro chat y linea vieja/nueva no separables con stage-mio -> quedo sin commitear; HOT sin refrescar.

## Errores y causa raiz
- Precios iguales: el prompt dio porcentajes y no la regla "distintos y decrecientes en orden de muestra + contar repetidos". [[2026-11-24-precios-bumps-upsells-distintos-escalonados]]
- Alcance parcial: "todas las activas" se tradujo a un filtro tecnico (gasto>0) y se separo pre de post compra. Para Franco "todas las activas" = toda tienda con campana ACTIVE, pre Y post compra, siempre.
- Verificar 3 de N: muestra chica escondio fallas (descripciones vacias) que despues costaron otra vuelta.
- Definiciones del robot en cuotas: no se le pregunto/propuso de entrada el modo (vivo, desde 1 venta, revierte -15%).

## Mejoras (que cambia la proxima vez)
- Checklist AOV en UN prompt por frente: lista blanca = campana ACTIVE (gaste o no); bumps 40-60% del principal, distintos y decrecientes, tachado x4, precio local por pais (leer precios_que_no_cambian antes) y moneda del pais verificada; post-compra decreciente (cada downsell < oferta rechazada) incluida la cola de bumps al final del funnel; descripcion en cada bump (si falta, escribirla: copy es de Claude); "Pago despues de los bumps" + fila "Agregar todas" + descripcion entera; verificar en celular TODAS las tiendas tocadas (firecrawl mobile + location), contar repetidos = 0.
- Lista blanca una sola vez, en archivo (_staging/<tarea>/tiendas.md), y todos los agentes la leen: evita 3 mapeos Meta->tienda.
- Un agente por frente y sin SendMessage de seguimiento: cada reanudacion relee todo su contexto (el de precios llego a 462k). Mejor prompt completo que 3 correcciones.
- No tocar bumps y post-compra de una tienda el mismo dia si hay tests vivos: o todo junto y declarado, o alternar dias. Nunca cambiar precio dentro de un test de otra variable (abrir test nuevo).
- Robot: al crear una automatizacion, proponer de entrada modo vivo + umbral + reversa en una sola pregunta.
- Cierre: si un archivo compartido trae lineas ajenas mezcladas con un reemplazo propio, guardarlo desde el chat duenio o anotar el pendiente en HOT; refrescar HOT en el mismo /orden.

## Numeros
- AOV 7 dias al arrancar: 22,26 USD (39 ventas). Toma de bump 9-50% segun tienda. Revision: 2026-11-26 (robot) y reporte Telegram 06:00.
- Tokens de agentes: ~2,1M en 10 agentes; el diagnostico propio fue <20k.
