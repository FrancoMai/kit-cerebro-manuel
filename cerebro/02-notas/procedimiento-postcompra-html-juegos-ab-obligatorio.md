---
type: nota
created: 2026-11-11
tags: [productos-digitales, ofertas]
source: "yo, sesion 2026-11-11 (Franco: orden de hacer todo postcompra en HTML con juego, estructura de la plantilla 01 y A/B siempre)"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Postcompra HTML con juego y A/B obligatorio"]
---

# Postcompra: HTML + juego + A/B, obligatorio en toda oferta

## Punto clave
Todo postcompra de toda oferta se hace como HTML propio con un juego dopamínico que le haga sentir al cliente que GANA la oferta. La estructura es la de la plantilla 01 (promesa, 2-3 dolores, 2-3 beneficios) para que sienta que lo NECESITA. Siempre con test A/B de postcompra. Mejora el procedimiento de [[procedimiento-postcompra-impultienda-juegos-y-ab]] (que queda para la parte tecnica de Impultienda).

## Reglas de Franco (2026-11-11)
1. HTML propio (`guardar_html_postcompra` + `alternar_html_postcompra`), nunca la oferta comun.
2. Juego del pack `_staging/of-006-lunchbox-nuggets/post-compra/juegos/` (ruleta, cartas, raspadita, tragamonedas, caja, dado; adaptador `adaptar_juegos.py`). El juego es lo primero que ve tras la promesa o donde tenga mas sentido.
3. PROHIBIDO: trivia/multiple choice (elegir respuesta) y todo juego donde haya que escribir. Todo juego debe ser imposible de fallar: cualquier resultado lleva a ganar la oferta.
4. Estructura (plantilla `_staging/postcompra-html/plantilla-upsell-01-ganadora.html`): barra "tu compra aun no esta completa", promesa con imagen, JUEGO, 2-3 dolores, tarjetas de por que, 2-3 beneficios, bloque de oferta (tachado, precio, boton verde #40C350, rechazo), "tu acceso incluye". Adaptar a nicho, oferta, mercado, idioma e identidad de la oferta; inspirarse, no copiar.
5. Debe leerse como NECESIDAD: "sin esto tu proceso o resultado queda incompleto".
6. Downsell: de la plantilla de downsell de Franco solo vale la IDEA del titulo ("Fue el precio lo que te freno? Llevatelo a mitad de precio" = rebaja real, ej. -50%). Estructura y enfoque: los de la plantilla 01. Mismo producto, mismo contenido, solo cambia el precio.
7. A/B siempre: una variable con sentido (otro upsell, u otra forma de mostrarlo: juego distinto, orden, angulo). Se arma en el panel (Marketing, Tests A/B). El de Nuggets es ejemplo de proceso, NO molde de diseno (Franco: se puede mejorar mucho).
8. Cada A/B se registra con hipotesis y resultado, y el aprendizaje alimenta al agente y al auditor.

## Estandar vigente (Franco, 2026-11-11, sobre Kuchnia y Chleby)
- Banner superior de espera: "{first-name}, poczekaj! Twoje zamowienie nie jest jeszcze gotowe." (idioma del mercado). Nunca "pedido confirmado".
- Upsell: promesa + 2-3 dolores + 2-3 beneficios + juego de caja + scroll suave al desbloqueo (~2 s) + contador visible "Oferta jednorazowa konczy sie za: 15:00" hecho en JS (15 min, sessionStorage). `{timer}` se descarta.
- Downsell: CON juego (regla 71 de CLAUDE.md: upsell Y downsell llevan juego; Ieslea RO 2026-11-26), beneficios (dolores opcionales, breves); titulo "si fue el precio", -50% real. (Antes decia "sin juego": derogado 2026-11-26.)
- Se guarda en 2 pasos (confirmar:false -> token -> confirmar:true) con `store_id`, `oferta_id`, `html`; se activa con `alternar_html_postcompra` (`activo`:true). Se verifica leyendo el HTML guardado (contador, "15:00", banner, tokens). Funnel activo, modo siempre.
- El A/B lo activa Franco en el panel (no hay tool MCP).

## Sin verificar
Render real del juego, contador y scroll en celular (los scripts no corren en la vista previa del editor): lo confirma Franco abriendo la vista previa.
