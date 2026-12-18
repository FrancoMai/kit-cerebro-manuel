---
type: nota
created: 2026-11-24
tags: [productos-digitales, meta-ads]
status: activa
moc: moc-productos-digitales
source: "Claude, sesion 2026-11-24 (clon S/O Filipinas)"
---
# Ingenieria inversa: clon Sabiduria Oculta Filipinas (2026-11-23/24)

## Punto clave
El clon se lanzo bien (activo, 2 auditores APROBAR), pero gaste ~2 chats y 25+ turnos de /goal en verificar cosas sueltas y en preguntarle a Franco lo que era mio (precio). Lo que faltaba se resolvia con 3 lecturas conocidas. Proximo clon: checklist de cierre de una pasada, decidir precios solo, chat nuevo.

## Me fui por las ramas
- El objetivo era: clon lanzado + 6 pruebas. En vez de juntar las 6 pruebas en una pasada al final, fui cerrando de a una cada vez que el hook las pedia (8 vueltas extra).
- Le pregunte a Franco "1 o 2" sobre el precio de la landing: los precios los fija Claude (Vigentes). Eso freno el cierre y el goal.
- Deje "portadas sin comparar" y "PHP sin verificar" como pendientes en vez de buscar la via (estaba en el panel: Personalizacion > Diseno de ebooks).

## Errores medidos
1. Precio fijo escrito en el HTML de la landing ($5.99 / $23.96) heredado de India: nadie lo vio en 3 clones. Precio SIEMPRE con {{price}} / {{original_price}}.
2. Promesa con white-space:nowrap + <br>: rota en celular. Regla 74.
3. duplicar_tienda NO copia los tests A/B: hubo que recrearlos y quedaron 4 B viejas sueltas. Crear los tests una sola vez, despues de duplicar.
4. chequeo-lanzamiento sin linea META-VERIF: 1 vuelta extra. Sellar meta antes de correrlo.
5. firecrawl location PH sale por Nueva York: el precio en PHP no se puede ver como visitante. No gastar intentos: se confirma con la primera venta.
6. leer_html_postcompra con `desde` alto devuelve html vacio: leer desde 0 (son 2,5k).
7. Chat a 240k: un clon = un chat; compactar antes de /goal.

## Checklist de cierre de UNA pasada (pegar en el /goal)
1. clon-auditor + meta-auditor en paralelo, prompt con los ids.
2. listar_tests_ab (B nuevas) + leer_html_postcompra desde 0 de cada B.
3. ver_recursos de las 2 tiendas + md5 en un loop; portadas de producto desde el panel /personalizacion/ebooks (1 agente, navegador de turnos).
4. grep "\$[0-9]" en el HTML de la landing = 0 (precio con tokens) y captura mobile.
5. estado_pasarela + ver_markets + ads_get_ad_entities con daily_budget.
Todo en un solo turno; recien ahi "listo".

## Ahorro de tokens
- Los relays de agentes y los HTML largos llenaron el chat; pedir salidas <=12 lineas (funciono).
- No leer HTML de landing entero para cambiar un precio: buscar el string con reemplazos directos.
