---
type: nota
created: 2026-11-07
tags:
  - cerebro-ia
status: archivado
moc: moc-cerebro-ia
---

# Anexo archivado de CLAUDE.md (reglas NO APLICAR)

Movido desde CLAUDE.md el 2026-11-07, sin cambios de texto. Vigente: ver CLAUDE.md, seccion Vigentes.

## Anexo: reglas archivadas (NO APLICAR)
Reemplazadas por las reglas 29, 42/45 y 44 (o por la seccion Vigentes). Se conservan solo como trazabilidad.

> Regla 18 (reemplazada por 44). Texto original:
18. NINGUNA CAMPANA SE ENTREGA SIN INSTAGRAM (dueno, 2026-10-14). Todo anuncio sale en
   Instagram: con la cuenta de IG de la oferta, o con "Usar pagina de Facebook". Se
   verifica por artefacto despues de publicar: ads_get_creatives de CADA anuncio debe
   traer effective_instagram_media_id. Si a uno le falta, la campana no se da por
   entregada: se avisa con la lista y el paso exacto (edicion multiple -> Identidad ->
   Instagram -> Usar pagina de Facebook) y se vuelve a verificar.
   ACTUALIZACION (Franco, 2026-10-24): la identidad es SIEMPRE la pagina de Facebook, no la cuenta de
   Instagram. Se crea el anuncio con creative INLINE {"object_story_id":"<pagina>_<post>","url_tags":
   "<cadena UTM>"} y SIN instagram_user_id; no se reusa creative_id si trae instagram_user_id. Un anuncio
   con cuenta de IG se rehace asi y se pausa el viejo. effective_instagram_media_id puede venir vacio:
   es lo esperado con identidad de pagina.
   [[reglas-armado-campanas-meta]]

> Regla 24 (reemplazada por 25 el 2026-10-22). Texto original:
24. PRECIOS: SIEMPRE AVISAR Y ESPERAR OK DEL DUENO (criterio de Lautaro, 2026-10-20). Cualquier precio de
   producto (principal, upsell, bump, precio por mercado o tachado): se muestra el precio
   actual y el propuesto, y se aplica recien con su OK. Vale aunque el pedido sea "aplica
   el caso X" o una fuente recomiende otro precio.
   [Reemplazada por la regla 25 desde el 2026-10-22: el dueno delego los precios en Claude.]

> Regla 25 a/b/c (reemplazadas por 29, 42 y 45). Texto original:
   a) TOPE DIARIO: 30 USD/dia de gasto total en anuncios. Solo se estira cuando hay ventas con
      ROAS positivo y la cuenta esta en profit: ahi Claude puede subir presupuestos de a poco.
   b) CORTE DE PERDIDA: una campana puede gastar lo minimo para vender (hasta break even) SOLO
      si tiene buenos numeros (2-3 carritos baratos o mas y metricas sanas: CTR, costo por
      carrito/checkout, frecuencia). Si no, se apaga antes. Prioridad: profit y ROAS.
   c) Prender, pausar y mover presupuesto dentro de (a) y (b) no necesita OK. Nada de
      navegador logueado para operar anuncios (solo para crear pagina o pixel).

> Regla 30 (reemplazada por 44 y Vigentes). Texto original:
30. UN PIXEL POR TIENDA, UNA ATRIBUCION, Y LA VERDAD ES SHOPIFY (Franco, 2026-10-23). Una misma
   venta se contaba 3 veces en Meta (3 campanas, 2 pixeles, 3 ventanas de atribucion): 5 ventas
   en Meta vs 4 en Shopify. Desde hoy: (a) toda campana de una tienda usa SU pixel (SO FRANCE para
   la tienda francesa, SO NUEVO ESP para Emprende Global); jamas Pixel Franco (mezcla ambas
   tiendas); (b) toda campana nueva sale con atribucion 7d_click; (c) cada campana nueva con
   anuncios reutilizados se crea con creative_id para conservar enlace, Instagram y UTM; (d) cada
   dia se concilia: pedidos de Shopify con utm_source=facebook (por utm_campaign/utm_id) contra
   compras de Meta; si difieren, manda Shopify y se anota la causa; (e) los conjuntos viejos con
   otro pixel se REEMPLAZAN por un clon en el pixel correcto antes de dejarlos correr.

> Regla 38 (reemplazada por 45). Texto original:
38. ESCALADOS NUEVOS: CORTE CONSERVADOR DE LAUTI (Franco, 2026-10-24). Todo anuncio que se
   sube en una escala/lanzamiento y NO vendio: si el dia que arranco ya gasto ~8-10 USD sin una
   venta, se APAGA directo. Vale para todos los escalados que Claude lance. Los que YA vendieron
   siguen el manual de los chicos de la Biblia (ventanas 3/7 dias, puja como canilla, un cambio
   por conjunto cada 72 h). Presupuesto de arranque chico, de a poco. Rentabilidad: ROAS objetivo
   2, minimo 1,5 en ventana. [[2026-10-24-meta-costcap-la-canilla-es-la-puja-y-se-juzga-en-ventanas]]

> Regla 39 (reemplazada por 42, 45; "nada duplicado" en Vigentes). Texto original:
39. TOPE DIARIO 20 USD Y NADA DUPLICADO (Franco, 2026-10-24). [El tope diario lo reemplazo la regla 42 el 2026-10-26; "nada duplicado" sigue.] Reemplaza el tope de 30 de la regla 25a:
   gasto TOTAL de anuncios <= 20 USD/dia, literal; prioridad VENECIA FR (12 USD). El mismo anuncio (misma
   publicacion) NO va dos veces en las escalas, salvo estrategia declarada (ej. cost cap con aprendizaje).
   Campanas nuevas se lanzan/programan en los horarios de mas ventas:
   [[mejores-horarios-de-venta-francia-y-global]].

> Regla 40 (vigente solo para landings ya activas; ver Vigentes). Texto original:
40. LAS LANDINGS CLONADAS SE COPIAN LITERAL, CON EL CONTADOR DE 9 MINUTOS (Franco, 2026-10-24). El
   contador de 9 minutos de la landing de Emprende | Argentina es REAL: se mantiene tal cual (9:00 que
   cuenta hacia atras, texto, colores, "quedan solo 2", "personas viendo" y todo lo demas del original).
   Toda landing que se mude o clone se copia EXACTA: mismo codigo, mismos colores (botones verde
   #40C350 = rgb(64,195,80)), mismos textos, nada "mejorado" ni "adaptado" por criterio de Claude. Esto
   reemplaza lo anterior de [[landings-contadores-y-urgencia-regla-de-franco]] para este caso. Franco
   pidio no preguntar como ni por que: se hace y listo. El checkout de Impultienda pide SOLO email,
   nombre y apellido (sin telefono).

> Regla 42 (reemplazada por 45). Texto original:
42. SIN TOPE DIARIO DE CUENTA; MANDA LA REGLA POR ANUNCIO (Franco, 2026-10-26). Reemplaza el tope de 20 USD/dia
   de la regla 39 (y el 30 de la 25a). Hay ganancia y ventas: todos los bots de ads (escala_madrugada.py,
   guardia_anuncios.py, tarea Windows Cerebro-Escala-Presupuesto cada 20 min) trabajan para los 100k/mes de
   profit, priorizando profit sobre volumen: "prefiero invertir poco y ganar mucho". Reglas por ANUNCIO, con
   el gasto ACUMULADO desde que se lanzo: sin venta a 10 USD y metricas no buenas -> se apaga; si son buenas
   (carrito <= 3 USD con 2+ carritos y CPC al enlace <= 0,70) se estira hasta 15 USD maximo; a 15 sin venta ->
   se apaga. Lo que vende con ROAS >= 2 se exprime paso a paso (+25% de presupuesto con venta nueva, +1 paso de
   puja; baja -20% con ROAS < 1,80 sin venta nueva); el presupuesto no se sube el 1er dia de una campana;
   los testeos no se bajan; el bot nunca prende nada. Cambio a mano de algo que maneja el bot:
   `escala_madrugada.py anotar`. Los anuncios nuevos de Franco entran solos al bot (cuentas_vigiladas).
