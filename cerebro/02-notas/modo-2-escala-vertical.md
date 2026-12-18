---
type: nota
created: 2026-12-11
tags: [productos-digitales, meta-ads]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-12-11 (orden de Franco) + doc oficial Impultienda (base de conocimiento, area de miembros) + kit de Lautaro 25/11 (origin/main 8ca75c6)"
aliases: ["Modo 2", "Carril profundo", "Escala vertical"]
---

# Modo 2: escala vertical (carril profundo)

## Punto clave
Con "escalemos vertical X" una oferta YA validada y escalada (5+ mercados activos vendiendo, buena ganancia) pasa a modo 2: app en vez de libro, upsells dentro de la app, creativos UGC/animados/formatos de la competencia y robots de escala vertical. El modo 1 (lanzar, modelar, clonar, renovar, luca_bot) no cambia. Lo ejecuta la skill `escala-vertical`; si la oferta no esta escalada, Claude lo recuerda y no hace nada.

## Por que (Franco, 2026-12-11)
"Transformar una oferta que era un 7 en un 10": escalarla a largo plazo, optimizar todo dentro de una aplicacion, ofrecer upsells adentro, variar tipos y formatos de anuncios (UGC, animados) investigando que usa la competencia. Nada de esto puede ensuciar como se opera hoy. Antecedente: [[barrido-nichos-carril-profundo-2026-11-26]] (Luca sigue mandando; solo las que se la bancan van a vertical).

## Que trae de nuevo (lo que no teniamos)
- App: Area de miembros de Impultienda (plan Unlimited): app instalable, entra con el email, modulos con goteo, videos protegidos, ofertas en "Mas para vos", precio por pais, post-compra. Todo por conector.
- Creativos: anunciante-supremo de Lauti (B-roll + voz, UGC cosido con escalera de 6 variantes, Claymation, 3D explicador, viral macro, musical), sets de variantes de un solo eje, tope de costo por anuncio; receta de-link-a-creativos.
- Escala: robots de ejemplo de Lauti (escalera de topes, freno de mano en el dia, cola diaria, auditor de decisiones), en simulacro primero; bot-de-escala, escala-madrugada y jurado ya instalados y dormidos.
- Organico: programar-reels-organicos + meta_organico.py.

## Blindaje del modo 1
- Las skills del kit del 25/11 no se instalan en ~/.claude/skills (se dispararian solas): se leen del repo con `git show origin/main:<ruta>`.
- OJO /actualizar: el instalador del kit copiaria esas 15 skills como activas. Antes de correrlo, decidir con Franco.
- Toda prueba del modo 2 se marca MODO2 en [[registro-pruebas-meta-ads]].

## Pendiente de Franco
Decididas el 2026-12-11 (ver seccion "Decisiones de Franco" de la skill). Camino de la app (Franco, chat cerebro-a7, 2026-12-11): PRIORIDAD ABSOLUTA de la app = que el cliente siga comprando upsells adentro (la experiencia importa, pero eso es el objetivo). Upsells con HTML y juegos en la app son muy importantes para el. Primero se prueba la app de Impultienda (ruleta/upsells) recien cuando se lance el modo 2 en una oferta, no antes: si Impultienda se optimiza a que vendan los upsells, se queda; si limita, app propia (medir costo en tokens y general). Quedan: confirmar "1 video clasico por tanda", umbral de ganancia del candado y presupuesto de las pruebas.

Relacionadas: [[regla-renovacion-creativos-ofertas-escaladas]], [[vision-franco-maquina-10-de-10-2026-12-10]]

## App: que deja Impultienda y que no (doc oficial Impultienda, consultada 2026-12-11)
- SI: login por email sin contrasena; muestra lo comprado; app instalable; colores, letra, icono, banners, bienvenida; modulos con goteo; videos protegidos; comunidad; avisos a miembros; ofertas en "Mas para vos" solo a quien no las tiene; precio por pais; HTML propio en la landing del area.
- 1 CLIC CON TARJETA GUARDADA: si en el post-compra (Stripe e Impul Pay, si pago con tarjeta o billetera guardable). Con Pix, BLIK, iDEAL y otros locales: mismo metodo, con nueva aprobacion.
- NO: compra en 1 clic DENTRO de la app (va a la pagina de pago con el email cargado); scripts, formularios o juegos en las paginas de producto de la app; post-compra despues de una compra hecha en la app; suscripciones con Impul Pay.
