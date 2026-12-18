---
type: captura
created: 2026-10-22
tags: [meta-ads, aprendizaje, cerebro-ia]
source: "https://claude.ai/artifact/Lyoy1n4P3LoWj1MFA5zpFs (manual operativo de terceros 'Surfeo por horario pico', sin autor; mediciones de octubre 2026). Metodo ajeno, NO criterio del dueno; cifras autorreportadas"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Surfeo por horario pico", "Surfear la ola", "Robots de escala por pico"]
---

# Surfeo por horario pico (manual operativo de terceros)

## Punto clave
Cada pais compra mas barato en una ventana de 4 h (casi siempre la manana local, 7-12 h). Cinco
robots que corren cada 30 min abren tope de costo y presupuesto juntos antes de esa ventana,
los cierran cuando las ventas salen caras y no suben nada de noche. Todo en unidades relativas
al ticket (T) y al presupuesto de arranque (P).

## Detalle
- Unidades: T = ticket promedio cobrado con upsells; P = presupuesto diario de arranque normal de
  una escala; ROAS = cobrado / gastado (meta 2, equilibrio con comisiones ~1,1); CPA 0,5 T = ROAS
  2. Se decide con lo COBRADO por UTM, no con el pixel (el pixel conto 21 % mas compras).
- Estructura, maximo 3 campanas por idioma: (1) Testeo ABO, conjuntos nuevos todos los dias a
  ~1/6 T; se apaga con 1/2 T gastado sin ventas o CPA historico > 0,8 T; la campana nunca se
  apaga. (2) Escala CBO con tope: ganador = 5 ventas cobradas con CPA < 1/2 T; con 2 ganadores
  nace la escala; se nutre como mucho cada 2 dias; ahi se surfea. Se saca un anuncio con 1,3 T
  gastados en 5 dias y CPA > 1,1 T. (3) Tercer lugar solo si ya probo. Paises nuevos entran
  como conjuntos del testeo.
- Dos canillas: el TOPE de costo decide cuanto gasta (presupuestos enormes con topes cerrados
  gastaron ~5 %); el PRESUPUESTO es techo pero debe estar abierto en el pico junto con el tope.
  El tope se cierra primero si las ventas salen caras.
- Pico: un robot nocturno toma 14 dias de ventas cobradas por tienda y busca la ventana corrida
  de 4 h con mas ventas. Programar en hora LOCAL de cada mercado. ROAS por franja (hora central
  europea): 01-05 0,95 / 05-09 1,72 / 09-13 2,28 / 13-17 2,64 / 17-21 2,25 / 21-01 1,38.
- Tabla de olas (foto de octubre, estaba en el JS de la pagina; pico = 4 h desde la hora local
  de inicio; preparacion = 2 h antes; "tarde, no se sube" = 21-00 local):

  | Mercado | Pais | Pico local | Offset UTC | Pico en UTC |
  |---|---|---|---|---|
  | Rumano | Rumania | 07-11 | +3 | 04-08 |
  | Arabe | Golfo | 08-12 | +4 | 04-08 |
  | Griego | Grecia | 08-12 | +3 | 05-09 |
  | Turco | Turquia | 08-12 | +3 | 05-09 |
  | Polaco | Polonia | 07-11 | +2 | 05-09 |
  | Checo | Chequia | 07-11 | +2 | 05-09 |
  | Hungaro | Hungria | 07-11 | +2 | 05-09 |
  | Croata | Croacia | 07-11 | +2 | 05-09 |
  | Italiano | Italia | 07-11 | +2 | 05-09 |
  | Frances | Francia y vecinos | 09-13 | +2 | 07-11 |
  | Hispano | Latam (Colombia, Peru) | 07-11 | -5 | 12-16 |
  | Ingles | India | 07:30-11:30 | +5,5 | 02-06 |

  Los offsets son los de la pagina (horario de verano europeo); el medidor nocturno los
  recalcula cada noche, la tabla es solo punto de partida.
- Dia de una escala: 00:00 reinicio al presupuesto de arranque segun como le fue; pico-2 h sube
  al piso de pico y abre tope; en el pico revision cada 30 min (tope +1 paso si entran ventas
  baratas, presupuesto x1 por hora como mucho, no baja del arranque); despues del pico se
  mantiene; desde ~21 h local no se sube y el tope vuelve al de arranque.
- Robot topes (cada 30 min): arranque max ~0,52 T; busca la canilla subiendo ~0,06 T si casi no
  gasto; canilla = ~3 T por media hora repartidos; fija un paso arriba y guarda para manana;
  ajuste fino ~0,03 T; sube mas alto solo con 2+ ventas y ROAS del dia >= 1,8; techo ~0,65 T
  (0,52 T con creativos gastados); piso ~0,25 T; "caro" = ROAS < 1,5 con 1,3 T gastados -> baja
  un paso.
- Robot presupuesto: arranque segun ultimos 3 dias o ayer (ROAS >= 2 estrella ~6,5 P; >= 2 y 6+
  ventas ~3,3 P; >= 1,5 ~1,7 P; >= 1 = 1 P; peor 0,5 P). Sube con ROAS del dia >= 2: x4 hasta
  ~3,3 P, x2 arriba, una subida por hora. En pico sube con 3 ventas. Mitad gastada con ROAS >=
  1,5 duplica. Techo 20 P (33 P con mitad gastada, ROAS >= 2 y 5 ventas). Baja -30 % (-50 % si
  ROAS < 1) con muestra minima (mayor entre 6,5 T y 25 % del arranque). Corte duro: ROAS < 1,3
  con ~4 T gastados -> piso 0,7 P (8 T si los 3 dias previos dieron ROAS >= 1,6). Manana
  protegida: antes de las 12 locales no baja si ROAS 3 dias >= 1,6. CPA < 0,65 T con 3 ventas no
  se recorta.
- Freno: toda subida de tope sobre campana que ya vende queda "a prueba"; con ~1,6 T gastados
  desde la subida, si el CPA cobrado supera la linea (menor entre ~0,58 T y 1,25 x tope) o no
  hay ventas, vuelve al ultimo tope probado y se bloquea 3 h; con 2 ventas bajo la linea se
  confirma. Si el cobro no responde, el freno no actua ("no pude medir" no es "vendio cero").
- Modo ofensivo (volumen: arranque ~0,6 T, freno ~0,7 T, sube con ROAS 1,5): una noche,
  ROAS del dia 1,07 -> 1,41; pero en los 2 mercados grandes con creativos viejos mando casi la
  mitad del gasto a ROAS ~1, asi que ahi siempre modo normal.
- Aprendido: abrir presupuesto a la tarde bajo un dia de ROAS 1,9 a ~1,26; una manana mala se
  recupera sola (CPA tarde -41 %; con manana buena la tarde salio +74 % mas cara); Meta
  concentra 48-91 % del gasto en un anuncio por conjunto (prueban un ganador por conjunto); un
  robot murio 12 h por un candado tomado; una regla se vuelve fija con 3 dias que la confirmen;
  no editar paises de un conjunto vivo (vuelve a aprendizaje).
- Cinco piezas: medidor de picos (1 vez/noche), escalera de presupuesto (:00 y :30), escalera
  de topes (:05 y :35), poda del testeo (2 veces/dia), guardia (cada 15 min de noche: destraba
  candados, relanza robots, alerta si una escala esta en pico bajo su piso o una cuenta tiene
  pago pendiente). Config unica en unidades relativas; la vuelta de 30 min falla cerrado si
  los datos estan incompletos.
- Antes de prenderlo: UTM con id de anuncio en todos; reintentos ante el freno de la API de Meta;
  analisis pesados por otro acceso que los robots; cada mercado nuevo entra a config y medidor
  el mismo dia; un registro por vuelta (que vio, que decidio, por que).

## Config y logica de la vuelta (transcripcion fiel de la pagina, para automatizar)
Vocabulario: surfear = subir el gasto en la hora barata y bajarlo cuando deja de comprar, dentro
del dia; canilla = punto de tope donde la campana empieza a gastar en serio; techo = maximo que
no se pasa sin decision humana; piso = minimo bajo el cual el robot no recorta; freno = deshace
una subida si las ventas que trajo salieron caras; lo cobrado = ventas aprobadas en la
plataforma de cobro atribuidas por UTM.

```json
{
 "picos": { "dias_historial": 14, "ventana_h": 4, "preparacion_h": 2,
            "fuente": "ventas_cobradas", "huso": "local_del_mercado" },
 "topes": { "arranque_max_T": 0.52, "techo_T": 0.65, "techo_gastado_T": 0.52,
            "piso_T": 0.25, "paso_busqueda_T": 0.06, "paso_imprime_T": 0.03,
            "canilla_gasto_media_hora_T": 3, "canilla_extra_pasos": 1,
            "buscar_arriba_si": { "ventas_dia": 2, "roas_dia": 1.8 },
            "caro": { "roas": 1.5, "gasto_T": 1.3 } },
 "freno": { "linea_T": 0.58, "linea_x_tope": 1.25, "muestra_T": 1.6,
            "confirma_ventas": 2, "bloqueo_h": 3 },
 "presupuesto": {
   "escalones_P": [[2, "estrella", 6.5], [2, 6, 3.3], [1.5, 0, 1.7], [1, 0, 1], [0, 0, 0.5]],
   "piso_P": 0.7, "piso_pico_P": "3 a 13 segun mercado",
   "multiplica": { "hasta_P": 3.3, "x_chico": 4, "x_grande": 2, "max_por_hora": 1 },
   "roas_sube": 2, "mitad_gastada": { "roas": 1.5, "accion": "x2" },
   "techo_P": 20, "techo_extendido_P": 33,
   "baja": { "roas": 2, "pct": -30, "pct_si_roas_menor_1": -50,
             "muestra_T": 6.5, "muestra_pct_arranque": 25 },
   "corte_duro": { "roas": 1.3, "gasto_T": 4, "gasto_T_si_3d_buenos": 8 },
   "manana_protegida": { "hasta": "12:00 local", "roas_3d": 1.6 } },
 "tarde": { "desde": "21:00 local", "no_sube": true, "tope_vuelve_a": "arranque" }
}
```

```text
para cada escala (cada 30 min):
  datos = gasto (Meta) + ventas cobradas por UTM desde la medianoche de la cuenta
  si datos incompletos: no tocar nada, anotar el motivo, seguir        # fallar cerrado
  fase = preparacion | pico | despues | tarde                          # segun archivo de picos
  # presupuesto
  si fase en (preparacion, pico) y presupuesto < piso_pico: subir a piso_pico
  si mitad_gastada y roas_dia >= 1.5: duplicar (hasta el techo)
  si roas_dia >= 2 y paso 1 h desde la ultima subida: x4 o x2
  si roas_dia < 1.3 y gasto >= 4T y no manana_protegida: ir al piso
  si roas_dia < 2 y hay muestra y fase != pico: -30 %
  # topes, por conjunto
  si fase == tarde: tope = arranque; no subir
  si subida a prueba y gasto_desde_subida >= 1.6T:
     si cpa_cobrado > linea o 0 ventas: volver al ultimo tope probado; bloquear 3 h
     si 2 ventas bajo la linea: confirmar
  si gasto_campana_media_hora < 3T: tope += paso_busqueda              # buscando la canilla
  sino: guardar canilla = tope; tope = canilla + paso
  si roas < 1.5 con 1.3T gastados: tope -= paso
  limitar tope entre piso y techo
  ante freno de la API de Meta: esperar y reintentar, nunca abandonar la vuelta
```

Las unidades son relativas (T = ticket cobrado, P = presupuesto de arranque), no plata. Esto es
la config del tercero, no una recomendacion: el dueno decide umbrales.

## Aplicacion
Complementa [[bot-escala-de-madrugada-por-franja-horaria]] (misma idea, menos detalle) y
[[vender-en-turquia-manual-de-terceros]] (caso real del mercado turco con estas reglas).
Los umbrales son del tercero, afinados a SU negocio: el dueno decide cuales adopta. Nada de esto
mueve presupuestos por si solo; /escala-madrugada exige orden explicita (regla 14 de CLAUDE.md).
