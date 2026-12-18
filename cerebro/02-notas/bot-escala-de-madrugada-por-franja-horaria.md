---
type: captura
created: 2026-10-14
tags: [meta-ads, aprendizaje]
source: "https://claude.ai/artifact/ULKkuRkJkV9dK8DyzhFhWt (pagina de terceros 'Escala de madrugada', sin autor ni fecha). Metodo ajeno, NO criterio del dueno; cifras autorreportadas de una noche y 7 dias de un solo mercado"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Bot de escala de madrugada", "Escala de madrugada"]
---

# Bot de escala de madrugada por franja horaria (metodo de terceros)

## Punto clave
Las ventas no caen parejas en el dia: un bot sube presupuesto ANTES de la franja fuerte
de cada mercado, confirma con las ventas cobradas del dia y vuelve al presupuesto de
arranque una hora antes de que la franja se enfrie. Reportan ROAS 00-09 h de 1,61 a 2,50
con +50 % de inversion en esa franja, pero es UNA noche de datos.

## Detalle
- Patron de un mercado (7 dias; cada mercado tiene el suyo, se analiza por mercado):

  | Bloque | % ventas | ROAS |
  |---|---|---|
  | 00-03 | 4,5 | 1,41 |
  | 03-06 | 16,2 | 2,08 |
  | 06-09 | 14,5 | 1,86 |
  | 09-12 | 17,5 | 1,97 |
  | 12-15 | 22,1 | 2,09 |
  | 15-18 | 19,3 | 1,72 |
  | 18-24 | 5,8 | 1,29 |

- Tiempos: una suba se nota en la misma hora y llega a pleno en 1-2 h; un recorte frena
  igual de rapido. El gasto no crece proporcional al presupuesto (Meta reparte el aumento
  entre las horas que quedan), asi que conviene subir temprano y de una vez.
- Seis pasos: (1) no tocar nada 00-02 h; (2) subir "a ciegas" antes de la franja buena
  segun el historial del dia anterior; (3) si las ventas del dia responden, otro escalon;
  (4) si no responden, frenar o retroceder; (5) volver al presupuesto de arranque 1 h
  antes de que la franja se enfrie; (6) informe en cada vuelta.
- Minimos de ventas crecientes a lo largo del dia; campanas chicas piden menos (3 ventas)
  porque con pocas ventas el ROAS es ruido.
- Niveles conservador / equilibrado / agresivo, todo relativo al presupuesto de arranque
  (el de medianoche); los valores concretos no se pudieron extraer de la pagina.
- Por estructura:
  - CBO: mueve el presupuesto de la campana; una campana por mercado; ROAS sobre ventas
    cobradas.
  - ABO: reglas por conjunto, mide con pixel o UTM y pide mas ventas para subir; puede
    apagar conjuntos de prueba sin compras a los 3 dias.
  - Cost Cap / Bid Cap ("escalera de puja"): 00 h restaura pujas; 01 h arranca ~25 % del
    ticket; cada 30 min sube ~7 % si gasta poco; rango 18-70 % del ticket; no sube pujas
    desde las 17 h; recorta presupuesto 30 % o 50 % segun ROAS del dia. Sale de un solo
    dia de prueba de un tercero.
- Protecciones que declaran obligatorias: releer despues de cada cambio y reactivar si
  quedo en pausa; medir con ventas cobradas, no con pixel; techo por campana y por dia;
  limite diario de cuenta; no reintentar errores de permiso; token de usuario del sistema
  guardado seguro; lista fija de campanas; un solo bot por campana.
- Revision matinal: que acerto, que dejo plata en la mesa, que quemo. Error repetido dos
  noches = cambiar la regla.
- La pagina trae tres prompts para Claude Code (analisis de franjas de 7 dias solo
  lectura; bot de surfeo CBO/ABO con simulacro; bot de escalera de puja). Todos piden
  simulacro y aprobacion humana antes de tocar Meta. No se ejecutaron.

## Aplicacion
Variante mas detallada del bot nocturno de
[[metodo-relanzar-idioma-y-escala-automatica]] (aquel duplica cada 2 h por ROAS; este se
guia por la franja horaria de cada mercado). Paso 1 sin riesgo: el analisis de franjas de
solo lectura por mercado de cada oferta. Cualquier bot que mueva presupuesto o pujas choca
con la regla 14: se prepara en simulacro y Lautaro da la orden, con topes.

Actualizada 2026-10-21 (cerebro de Lautaro):
- Lautaro decidio escalar por DIA, no por franja (2026-10-15), hasta tener 7+ dias y 30+
  ventas por mercado medidas con la hora de los pedidos de la tienda: Meta no da compras por
  hora. [[protocolo-testeo-meta-ads]], [[protocolo-aprendizaje-meta-ads]].
- Cada vuelta del bot lee TODAS las campanas activas de cada cuenta, no solo las de su lista:
  [[2026-10-21-bot-escala-lee-todas-las-campanas-activas]].
- Los testeos no se bajan: los cortes del bot son solo para CBO de volumen
  ([[reglas-operacion-de-lautaro]]).
