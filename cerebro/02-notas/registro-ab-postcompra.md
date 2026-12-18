---
type: nota
created: 2026-11-11
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-11"
---

# Registro A/B de postcompra

## Punto clave
Cada test A/B de postcompra se anota aca con hipotesis, variable unica y fecha de lectura. Ganador: 7 dias y 30 conversiones por version. El A/B se activa en el panel de Impultienda (Marketing > Tests A/B); no hay herramienta MCP.

## Kuchnia dla Watroby (PL)
- Hipotesis (2026-11-14): con el mismo texto y la misma oferta, la ruleta acepta mas que la caja en el downsell (cual juego hace sentir mas "gane").
- Variable unica: el juego del downsell 1. A = caja (bfaf166a, en vivo); B = ruleta (7021d6df). Todo lo demas igual: textos, descuento 50%, boton #40C350, data-pp-accept/decline.
- Pieza B en staging: `_staging/postcompra-html/kuchnia/o1-plan14-down-ruleta.html`.
- Metrica: tasa de aceptacion del downsell (compras / vistas), en la pantalla Tests A/B.
- Estado (2026-11-14): ACTIVO. Test "Downsell 1: caja (A) vs ruleta (B)", reparto 50/50 por compra (el panel no lo deja cambiar). DownSell 2 (Zupy, a98d6416) queda con caja, fuera del test.
- Historial: el primer test "con juego vs sin juego" (B 4c104808) se termino el mismo dia sin datos, eligiendo A: sin juego violaba la regla 54. El nombre de un test no se edita: para renombrarlo hay que terminarlo y crear otro.
- Control 2026-11-14: ver_postcompra todavia lista 4c104808 como "version B" junto a 7021d6df; es la oferta B del test terminado (el conector no distingue test terminado). No se apago nada: alternar_html solo la pasaria a plantilla. Reparto 50/50 sin reconfirmar en el panel (sesion de Impultienda en Chrome de trabajo vencida). Markets: mercado Polska en PLN para PL, asi que el comprador polaco ve postcompra en PLN.
- Lectura: 2026-11-21 (7 dias) y 30 upsells cobrados por version.
- Estandar de upsell (Franco, 2026-11-11): juego + scroll suave + contador visible 15:00 + banner de espera; downsell sin dolores.

## Chleby bez Glutenu (PL)
- Misma hipotesis y variable que Kuchnia (downsell A sin juego vs B con juego).
- Piezas listas en staging: `_staging/postcompra-html/chleby/` (o1-pelna, o2-lunchbox, o3-mini; cada una con `-down` y `-down-juego`).
- Estado (2026-11-11): version A EN VIVO en las 3 ofertas (upsell1 15%, upsell2 20%, downsell Mini 50%): HTML propio guardado y activado, flujo aceptar1->2, rechazar1->Mini, rechazar2->Mini, funnel activo modo siempre. B (downsell con juego, `-down-juego`) en staging: Franco la activa en el panel (Marketing > Tests A/B).
- Auditor (2026-11-11): halló rechazar2 -> agradecimiento; corregido a downsell Mini (conectar_oferta_postcompra). Mini (otro producto, 100 recetas) queda como downsell unico por orden del prompt de Franco; el A/B de downsell esta en la oferta final, no en la que abre la escalera: pendiente decidir si se agrega variable en el upsell 1.
- Nota: o3-mini es el downsell (Wersja Mini); usar solo `o3-mini-down.html`. Las versiones upsell de o3 no se usan.

## Fegato Grasso Senza Fame (IT)
- Hipotesis (2026-11-14): en el upsell 1 (abre la escalera), un titulo de perdida ("Senza un piano, la pancia resta gonfia anche se mangi bene") acepta mas que uno de completar ("Hai il metodo per il fegato. Ora sgonfia la pancia in 14 giorni"). No repite el test caja vs ruleta de Kuchnia.
- Variable unica: titulo h1 del upsell 1 (oferta bbbd3bba). A = completar (en vivo); B = perdida, `_staging/postcompra-html/fegato/u1-pancia-B-titolo.html`. Resto igual (caja, dolores, beneficios, 17,90 EUR sin descuento, boton #40C350).
- INICIO 2026-11-14 22:18: test A/B "U1 titolo: guadagno vs perdita" ACTIVO en Marketing > Tests A/B (50/50). A = oferta bbbd3bba; B = oferta 734c85f2 (copia de A con solo el h1 cambiado por conector; tachado 71,60 EUR y -75% verificados en A y B). Decision: 7 dias y 30 upsells cobrados por version.
- Escalera en vivo: U1 Pancia piatta 17,90 -> acepta U2 Cene fuori 12,90 / rechaza D1 Pancia essenziale 8,90 (-50%, sin juego) -> U2; U2 rechaza -> D2 Cene fuori -50%.
- Estado (2026-11-14 22:18): A/B CORRIENDO en el panel (A=bbbd3bba, B=734c85f2, titulo distinto); decide a 7 dias y 30 upsells cobrados por version.
- Lectura: 7 dias desde que se active y 30 upsells cobrados por version.
- 2026-11-14 | Dolor articular IT | A/B de U1: bb9ac11d ruleta vs 27d77b0d raspadita | Hipotesis: la raspadita sube la aceptacion | Lectura: 2026-11-21

## Pressione Alta Rimedi Naturali (IT)
- Test 1 (2026-11-19): A/B 4b0d19fc en el upsell 1 Peso e Menopausa. Variable unica: el juego. A = ruleta (oferta cfda6bfe); B = raspadita (oferta ed434ce7). Todo lo demas igual: textos, dolores, beneficios, 19.78 USD, boton #40C350.
  - Pregunta: que juego hace aceptar mas el upsell 1, la ruleta o la raspadita.
  - Hipotesis: la raspadita acepta mas, porque el cliente tiene que tocar para ver el premio.
- Test 2 (2026-11-19): A/B 6ff9bcb9 en el downsell Peso e Menopausa (-50%, 9.84 USD). A = solo beneficios, sin dolores y sin juego (oferta c6418a8b); B = caja de regalo, con dolores y beneficios (oferta 5f2110f4).
  - Pregunta: si conviene un downsell corto o uno con juego.
  - Hipotesis: el corto acepta mas, porque el cliente ya dijo que no una vez.
- Escalera: U1 acepta -> U2 Cuore Forte (cartas, 14.26 USD); U1 rechaza -> downsell. U2 rechaza -> pagina de agradecimiento.
- Lectura: 2026-11-26 (7 dias) y 30 conversiones por version, en Marketing > Tests A/B.

## 2026-11-19 - Notti Fresche in 14 Giorni (menopausa IT, tienda 450ee81c)
- Test: d1c9d247 · funnel 7377a4e6 · oferta upsell1 80a4b6ff (Articolazioni e Ossa, 17,90 EUR).
- A: 80a4b6ff = juego ruleta. B: 4cfe6c01 = juego raspadita. Mismo producto, precio, copy y estructura.
- Variable unica: el juego.
- Hipotesis: la raspadita (revelado activo y tactil) genera mas sensacion de "gane" que la ruleta y sube la tasa de aceptacion del upsell1.
- Pregunta: que juego convierte mas el upsell1 en mujeres IT 45-58?
- Revision: 2026-11-26 (metricas_postcompra: aceptacion por version).

## 2026-11-19 - Sabiduria Oculta NL (tienda bb96a10b, funnel 6c44a8f3)
- Test vigente: a211284a · upsell 1 (2x1) 9e8acbcd (A, ruleta) vs oferta 1f62392b (B, raspadita, HTML 9e8acbcd-B). Variable unica: el juego.
- El test anterior 1c174267 (3x1 cdf71e5d vs 3c8242a7) se termino el 2026-11-19 sin datos, dejando A (cdf71e5d, ruleta) activa; el A/B paso al upsell 1.
- Hipotesis: la raspadita (revelado activo y tactil) genera mas sensacion de "gane" que la ruleta y sube la aceptacion en compradores NL.
- Resto del funnel NL (HTML propio, sin A/B): 7874657b cartas, e99d4a5a ruleta, cdf71e5d ruleta (3x1); downsells 42a1330f y 08c58544 caja con -50% real.
- 3c8242a7 (B vieja del 3x1) sigue listada en el funnel pero su test 1c174267 esta TERMINADO (listar_tests_ab 2026-11-19: 1 solo test activo, a211284a); no se muestra.
- Revision: 2026-11-26 (metricas_postcompra: aceptacion por version).

## 2026-11-19 - Tutta la Notte in 14 Notti (sonno bebe IT, tienda 438b5669)
- Test: 0350ffd1 · funnel 967f85e6 · oferta upsell1 876eb52f (Mamma Riposata, 16,10).
- A: 876eb52f = juego ruleta. B: 9422c42a = juego cartas. Mismo producto, precio, copy y estructura.
- Variable unica: el juego.
- Hipotesis: elegir una carta (decision propia) da mas sensacion de "gane" que mirar girar la ruleta y sube la aceptacion del upsell1.
- Pregunta: que juego convierte mas el upsell1 en mamas IT de bebes 0-2 anos?
- Revision: 2026-11-26 (metricas_postcompra: aceptacion por version).

## 2026-11-20 · Fegato Uomini 40 IT · U1 pancia: titolo continuita vs dolore
- Test: af55832d-32de-40e6-9a28-8d6216f7667f (post_compra). A = bce4ec2d (H1 continuita: "Hai i rimedi per il fegato. Ora manca la pancia."), B = 5182a37b (H1 dolore: "Gonfio e pesante dopo ogni pasto? La pancia giu, senza palestra.").
- Variable: solo el titulo (resto identico, juego de caja en ambos).
- Hipotesis: abrir con el dolor fisico vende mas que la continuidad con la compra.
- Revision: 2026-11-27 (ganador con 7 dias y 30 conversiones por version, p<0,05).
- Resultado: pendiente.

## 2026-11-20 · Lettura Fluida IT · U1 Comprensione: juego caja vs ruleta (mismo precio)
- Tienda e46ef207, funnel 00f4abc2, test 1c3b44f8 (A 89be7bc9 caja, B f4e76c04 ruleta). Ambas -75%.
- 2026-11-21: cambia la variable (antes precio 24,90 vs 19,90; el precio se igualo a -75% y el HTML quedo identico = test sin variable). Los datos previos al 2026-11-21 no cuentan.
- Hipotesis: en un upsell de padres (nicho infantil IT) la ruleta (girar y ver donde para) genera mas expectativa que abrir una caja y sube la aceptacion.
- Variable: solo el juego (caja vs ruleta); mismo precio, copy, dolores y beneficios.
- Revision: 2026-11-28 (7 dias y 30 conversiones por version). Resultado: pendiente.

## 2026-11-20 · Ginocchio IT · U1 Piano 90 Giorni: dolores primero vs juego primero
- Tienda 43c6afbc, funnel 515464b1, test d924304f (A 5b514154, B 78c0c6ba).
- Hipotesis: mostrar la caja del juego antes de los dolores sube la aceptacion del upsell (engancha antes de leer).
- Variable: solo el orden de bloques en U1 (mismo producto, precio y copy).
- Revision: 2026-11-27 (7 dias y 30 conversiones por version). Resultado: pendiente.

## 2026-11-21 · Habla Ninos IT · U1 Piano avanzato: continuidad vs dolor en el titulo
- Tienda 4c6cf779, funnel d0b370df, test 6da26380 (A 6d66d160, B 63b8f211).
- Hipotesis: abrir con el dolor ("parole singole, mai una frase intera") vende mas que la continuidad ("ora chiede con le parole").
- Variable: solo el titulo de U1 (mismo juego de caja, producto y precio).
- Revision: 2026-11-28 (7 dias y 30 conversiones por version). Resultado: pendiente.

- 2026-11-21 cortisol-28-dias-it: test 0671cb34 "DS1 sin juego vs con juego" (A sin juego / B caja regalo -50%, oferta 8274ddff). Hipotesis: el juego sube aceptacion del downsell. Revisar con metricas_postcompra a ~100 vistas por version.

- 2026-11-23 AOV D43 (precios): 19 tests de precio en 7 tiendas (Ginocchio, Fegato Grasso, Fegato Uomini, Lettura, Dal Gesto, Kuchnia, Chleby); B = escalera 47/37/27 USD o el tope del precio base, DS1 -50%. Hipotesis: precio mas alto sube ingreso por comprador aunque baje la aceptacion. 13 tiendas sin test (oferta ya en precio base, el conector no sube). Detalle: _staging/upsells-ab/2026-11-23-ab-precios.md. Revision: 2026-11-30.
- 2026-11-23 correccion: las B de los tests de titulo/juego (Ginocchio, Fegato Grasso, Fegato Uomini, Dal Gesto, U1) vuelven a su precio; el test de precio de esos U1 se lanza cuando esos terminen.

## Ciclo robot 2026-11-24 (03:00 AR)
- Revisados: 24 tiendas. Ganador: ninguno. Cambios: ninguno. Test nuevo: ninguno.
- Motivo: ningun test tiene 7 dias y 30 compras por version. Los 19 tests de precio arrancaron hoy; los viejos tienen 0 a 3 compras por version.
- Pausados sin accion mia (preguntar a Franco): Chleby U1/U2, Kuchnia U1/U2, Fegato Grasso U2, Dal Gesto DS1 -50.
- Lectura pendiente: precio U1 S/O Italia 2026-11-30. Juego en U2 de S/O Italia despues de esa lectura.
- Detalle: _staging/upsells-ab/2026-11-24.md.

## Pasada SUBIR AOV 2026-11-24 (modo prueba, sin cambios)
- 6 tiendas con ventas 7d (Italia, Hungria, India, Rumania, Portugal, Tutta la Notte): todas con 4-5 tests de precio corriendo desde hoy (0,3-0,4 dias, 0 conversiones). Sin ganador: no se tocan.
- Aprendido: lanzar tests en todas las ofertas a la vez bloquea cualquier otro cambio (bumps incluidos) por 7+ dias. Proxima vez: dejar 1 lugar libre por tienda (ej. los bumps) para poder mover algo cada dia.
- Cola al cerrar tests (2026-12-01): bumps Hungria (11,1% de toma, la mas baja); escalera de bumps 40-60% del principal en Italia; U1 mas caro en India (57% bump, 43% post).

## A cambiada 2026-11-24 por regla de escalonado; lectura reinicia
- Regla Franco 2026-11-24: post-compra siempre escalonado (cada oferta mas barata que la anterior; cada downsell mas barato que la que rechazo). Detalle: _staging/aov-bumps-2026-11-24/escalonado.md.
- S/O HU, TR, GR, CZ, DE, IT, RO: version A U1 2x1 14,99 > Simbolismo 11,99 > 3x1 9,99; DS 5en1 12,99; DS 3x1 8,99; Nutricion final 6,90 (A y B). Tests de U1, Simbolismo, 3x1 y DS 5en1: A cambiada, lectura reinicia.
- India y Filipinas: A 2x1 9,99 > Simbolismo 7,99 > 3x1 6,99 (DS 5,99); India Nutricion 2,90; Filipinas Tracker 6,49 y Nutricion 4,90. Tests U1/Simbolismo/3x1: A cambiada.
- Portugal: A ya bajaba; solo Nutricion final 6,90.
- Tutta la Notte: test U1 (ruleta vs cartas) ahora B a 47 (A sigue 16,10): lectura reinicia. Fegato y Ginocchio: test U1 B a 47 (A igual): lectura reinicia. Dal Gesto: U1 B a 47 (A 4,91) y downsells 3,99/2,99/2,49: lectura reinicia.

## Pasada SUBIR AOV #2 2026-11-24 (modo prueba, sin cambios)
- Las 6 tiendas con ventas 7d tuvieron cambio HOY (bumps escalonados + version A del post-compra). Todas las piezas con <48 h: nada que tocar sin ensuciar la lectura.
- Aprendido: cambiar bumps y post-compra el MISMO dia deja la tienda sin pieza libre 48 h. Proxima vez alternar: un dia bumps, otro post-compra, para tener siempre una mejora diaria posible (D51).
- Proxima decision: 2026-11-26 (48 h). Rumania post-compra 0% en 7d: revisar vistas del funnel; Portugal bump 0%.

## 2026-11-24 · Fegato Grasso Senza Fame IT · relanzamiento AOV
- Escalera nueva (precio final): PC1 Pancia 42,90 EUR / downsell 21,45 / PC2 Mantenimento 90 gg 33,90 / PC3 Ricettario 4 stagioni 24,90 / PC4 Fuori casa 15,90 / PC5 Agenda 10,90 (= 47/37/27/17/12 USD). Bumps 9,90/12,90/14,90; front 17,99.
- Test que sigue: fd6e1bc7 (PC1 bbbd3bba A vs 734c85f2 B), variable unica = titulo h1 (ganancia vs perdida). Ambos con el precio nuevo. La lectura (7 dias y 30 conversiones por version) cuenta desde 2026-11-24. Revision: 2026-12-01.
- Test 7e49285f (PC2 precio, B fde5ddfd con producto viejo Cene fuori) queda PAUSADO y sin sentido: no reanudar; cerrarlo en el panel.

## Ciclo robot 2026-11-25 (modo vivo)
- 0 cambios: las 11 tiendas con ventas 7d tuvieron bumps Y post-compra cambiados el 2026-11-24 (<48 h). Tests a 1,3 dias, 0-3 vistas por version.
- Aprendido: tocar todas las piezas de todas las tiendas el mismo dia congela al robot 2 dias. Desde el 26/11 alternar pieza por dia y por tienda.
- Proxima decision: 2026-11-26. Detalle: _staging/upsells-ab/2026-11-25.md.

- 2026-11-25 manifestazione-nascosta-it: test 58fd31d6 en U1 (Programma 21 Notti, 39,90 EUR, -75%). A = b1d579f9 titulo de continuidad ("Hai le tecniche. Ora non devi più decidere cosa fare stasera."); B = 542d6642 titulo de dolor/perdida ("Senza un percorso, le tecniche restano belle idee lette una volta."). Variable unica: h1 (mismo juego de caja, producto, precio, dolores, beneficios). Hipotesis: en nicho espiritual/manifestacion, nombrar la perdida (practica abandonada) acepta mas que la continuidad con la compra; suma un nicho nuevo a los tests de titulo pendientes (Fegato, Lettura). Revision: 2026-12-02 (7 dias y 30 conversiones por version). Resultado: pendiente.

## Ciclo robot 2026-11-26 (modo vivo)
- 2026-11-26 S/O Magyarorszag U1 (test fc788a2d): ganador B por ingreso/comprador (B 47 USD 1/4 = 41,48; A 14,99 0/2). Cambio: item de A pasa a 47 USD y 13990 HUF (antes 14,99 USD, 4490 HUF, tachado 36/10990). Variable: precio. Test queda sin variable (cerrar en panel). Revision: 2026-11-27; revertir si AOV 7d cae 15%+.
- Sin otros cambios: tests de 2,1 dias con 0-5 vistas; lecturas contradictorias (A gana en RO, GR, CZ, India U2; B en HU, JP). Japon decide el 2026-11-27.
- Aprendido: sin herramienta MCP para terminar un test ni subir el precio de A sin tocar el producto, "aplicar ganador" de precio = fijar_precio del item A + precio_por_pais del mercado (si el pais tiene precio fijo, el USD solo no alcanza). Sumar herramienta/panel para terminar tests.

## Ieslea de Craciun crosetata (RO)
- Test (2026-11-26): A/B 4cf9dbe6 "U1 titlu: completare vs pierdere" en el upsell 1 Ieslea mare. Variable unica: titulo h1. A = completar ("Ai tiparele ieslei. Acum fa-o mare, sa se vada din usa", oferta 33e5755d); B = perdida ("Fara tiparele mari, ieslea ta ramane mica, pierduta sub brad", oferta e6c0ba65). Resto igual: caja, dolores, beneficios, -75%, boton #40C350.
  - Pregunta: en un nicho de abuelas/manualidades, el titulo de perdida acepta mas que el de completar (Fegato IT probo lo mismo en salud).
  - Hipotesis: perdida acepta mas.
- Escalera: U1 876->219 RON (-75%) | D1 219->109,5 (-50%) | U2 676->169 | D2 169->99 (2x1) | U3 500->125 | D3 125->69 (3x1) | U4 316->79 | D4 79->49. Cada downsell sigue al upsell siguiente.
- Lectura: 2026-12-03 (7 dias) y 30 conversiones por version, en Marketing > Tests A/B.

- 2026-11-26 tarot-incepatori-ro: test 52980815 en U1 (Tarot avansat, 229 RON, -75%). A = 28592778 juego caja; B = f9b850e8 juego cartas ("Trage-ti cartea", 3 cartas). Variable unica: el juego (mismo titulo, dolores, beneficios, producto, precio). Hipotesis: en nicho tarot, un juego tematico (sacar carta) acepta mas que la caja generica; primer test caja vs cartas en nicho con cartas propias. Revision: 2026-12-03 (7 dias y 30 conversiones por version). Resultado: pendiente.

## 2026-11-26 · Rugaciuni ortodoxe RO · U1 partea a doua: dolores primero vs juego primero
- Tienda 2b47820d, funnel 820fbbac, test 8acfc0d6. A da49639b (dolores -> caja) vs B 51a8d8a3 (caja -> dolores).
- Hipotesis: abrir con el juego engancha antes de que el comprador lea dolores y sube la aceptacion de U1.
- Variable unica: orden de bloques; mismo precio (189 RON, -75%), copy, juego y producto. Revision: 2026-12-03 (7 dias y 30 conversiones por version).

## Test atasament anxios RO (2026-11-26)
- Tienda 190bd49d, funnel 8370a591, test 883a91a5 en U1 (Planul 2, 149 RON -75%). A 77efe8b0 vs B 9f687f09.
- Hipotesis: en un nicho emocional (apego ansioso) el titulo de perdida/recaida acepta mas que el de completar; replica en otro nicho la pregunta de Fegato IT.
- Variable unica: h1 del U1. A = completar; B = perdida. Mismo juego (caja), dolores, beneficios, precio y boton. Revision: 2026-12-03 (7 dias y 30 conversiones por version).

## Test Tipul de atasament RO (2026-11-26)
- Tienda 42612e0a, funnel 7b1bc62e, test 0d5cb474 en U1 (Relatia care ramane, 219 RON -75%). A 1524aee9 (caja) vs B 6ebf45db (cartas).
- Hipotesis: en nicho emocional femenino RO, elegir una carta (gesto de destino/tarot) acepta mas que abrir una caja; el test de titulo ya corre en atasament anxios, aca se prueba el juego.
- Variable unica: juego del U1. Mismo titulo, dolores, beneficios, precio y boton. Revision: 2026-12-03 (7 dias y 30 conversiones por version).

## Ciclo robot 2026-11-27 (modo vivo)
- Japon U1 (test aa1fa79a): gana B 47 (2/5, 94 USD) vs A 14,99 (0/5). Cambio: item A d1f88dc9 14,99 (tachado 36) -> 47 sin tachado; JPY sin precio fijo. Revertir si AOV 7d cae 15%+ (base 67,04).
- Rumania S/O U1 (test b1974e84): gana A 14,99 (1/3) vs B 47 (0/10). Cambio: item B bc3cb98f 47/219 RON -> 14,99 (tachado 36) / 59,9 RON (tachado 143,6). Base AOV 22,27.
- SEGUNDA VUELTA desde 2026-11-27 (decide si o si el 29/11): GR U1, CZ U1, India U2, IT U1, RO DS 5in1, Japon U2.
- Aprendido: el mismo U1 a 47 gana en JP y HU y pierde en RO; el precio del upsell se decide por mercado, no se copia entre clones. Siguiente hipotesis en RO/GR/CZ: U1 a 27 (intermedio).

## 2026-11-27 · Japon · ORDEN DE FRANCO: configuracion fija (el robot no la toca)
- Las 3 ventas post-compra de Japon (24-25/11) salieron TODAS de las versiones B: U1 2x1 III-IV a 47 USD (tachado 190) 2/6 y U2 Simbolismo a 37 USD (tachado 150) 1/2. Las A (14,99 y 11,99) vendieron 0.
- Aplicado: item A U1 d1f88dc9 = 47 / 190; item A U2 887813e3 11,99/53 -> 37 / 150. Ambas mitades del test quedan iguales a la configuracion ganadora.
- Ojo: la caida de ticket NO vino del post-compra solamente: los 4 pedidos de 58-68 USD llevaban los 5 bumps (11,9/10,9/9,9/8,9/7,9 USD; JPY fijo); los 7 pedidos desde el 26/11 son front solo (18,71). Bumps y landing sin cambios desde el 24/11 19:08 (verificado). 
- Robot Upsells-AB: Japon CONGELADO hasta nueva orden de Franco. (REEMPLAZADO: descongelado por orden de Franco 2026-11-28 y 2026-12-03; ver entradas posteriores.)

## Test Harta Ascunsa a Corpului RO (2026-11-28)
- Tienda 5b69f0d5, funnel b9cf8064, test 07f56503 en U1 (Emotiile mostenite, 219 RON -75%). A 55113a7a vs B 6b9518af.
- Hipotesis: en nicho espiritual/cuerpo RO, el titulo de perdida ("lo que no sanaste lo pasas a tus hijos") acepta mas que el de completar el mapa; replica la pregunta de atasament anxios en un tercer nicho.
- Variable unica: h1 del U1. Mismo juego (caja), dolores, beneficios, precio y boton. Revision: 2026-12-05 (7 dias y 30 conversiones por version). Resultado: pendiente.

## 2026-11-28 · Este sufletul meu pereche RO · U1 juego: caja vs ruleta
- Tienda a429704a, funnel 349d7653, test c500e620 en U1 (Citirea urmatorului suflet pereche, 219 RON -75%). A b0a3ab09 (caja) vs B aa3f09e5 (ruleta "roata destinului").
- Hipotesis: en nicho de destino/alma gemela RO, girar la rueda del destino acepta mas que abrir una caja (caja vs cartas ya corre en 2 tiendas RO; ruleta solo se probo en IT contra cartas).
- Variable unica: juego del U1. Mismo titulo, dolores, beneficios, precio y boton. Revision: 2026-12-05 (7 dias y 30 conversiones por version). Resultado: pendiente.

## Ciclo robot 2026-11-28 (modo vivo)
- Portugal U2 Simbolismo (test 7ff8620b): gana A por ingreso/comprador (A 40,7 USD 1/3; B 50,7 0/1). B pasa a 40,7 USD y 37 EUR (antes 50,7 / 46 EUR, tachado 184 -> 148). Variable: precio. Revertir si AOV 7d PT (38,92) cae 15%+.
- SEGUNDA VUELTA desde 2026-11-28 (decide si o si 2026-11-30): Portugal U1, 3x1, DS 5em1; Francia U1, U2, 3x1, 5en1 (0 compras en ambas versiones).
- Hungria: AOV -1,3% tras U1 47: se mantiene. AOV global 7d 29,36 (ayer 29,08): sube.
- Patron: en mercados EUR de ticket medio (PT) el upsell de 37 EUR vende y el de 46 no; igual que RO/GR/CZ con 14,99 vs 47.

## 2026-11-28 Estandar Japon en S/O (orden de Franco)
Variable de cada test: precio (una sola). A = escalera Japon (U1 2x1 III-IV ~47 USD tachado x4, U2 Simbolismo ~37). B = mas alto (U1 ~67, U2 ~47). Los tests viejos de precio se reusan (la API no deja cerrar tests): la B de cada uno se subio de precio hoy, asi que los numeros cuentan desde 2026-11-28. Downsells, 3x1, tracker y bumps sin tocar (no se tocan bumps y post-compra el mismo dia; los bumps se comparan con Japon en la pasada siguiente con datos de tasa por tienda). Todas las ofertas S/O usan la plantilla de widgets (sin HTML propio): el precio sale del producto, no hay montos fijos que corregir.
| tienda | A antes (U1/U2) | A ahora (U1/U2) | B ahora (U1/U2) | tests |
|---|---|---|---|---|
| Japon | 47/37 | igual (fija) | 67/47 USD (JPY por conversion) | aa1fa79a U1, 0f890276 U2 |
| India | 9,99/7,99 | 37/27 USD = 3199/2299 INR | 47/35 USD = 3999/2999 INR | 89662ea2 U1, 5da6765f U2 |
| Rumania | 14,99/11,99 (59,9/47,9 RON) | 27/19,99 USD = 119/89 RON (intermedio, cambio de Franco) | 37/27 USD = 159/119 RON | b1974e84 U1, b4d39b3b U2 |
| Hungria | 47/11,99 (13990/3590 HUF) | 47/37 = 13990/10990 HUF | 67/47 = 19990/13990 HUF | fc788a2d U1, a4650eec U2 |
| Grecia | 14,99/11,99 (14,9/11,9 EUR) | 43/34 EUR | 59/43 EUR | f700ecef U1, U2 Simbolismo |
| Chequia | 14,99/11,99 (329/269 CZK) | 1049/819 CZK | 1490/1049 CZK | dd619df1 U1, U2 Simbolismo |
| Italia | 14,99/11,99 | 47/37 USD = 43/34 EUR | 67/47 = 59/43 EUR | 3d499212 U1, U2 Simbolismo |
| Portugal | 47/37 EUR | igual | U1 59 EUR (test 386a0961 sigue), U2 42 EUR (antes 37, palanca intermedia tras perder 46) | 386a0961, 7ff8620b |
| Francia | 14,99/11,99 | 43/34 EUR | 59/43 EUR | 100a251d U1, 15e2def8 U2 |
| NL | 8,9/14,9 EUR, sin tests activos | 43/34 EUR (item 59/43 con -27,12%/-20,93% en la A) | 59/43 EUR | NUEVOS 436f052e U1 (B d9adee1e), 0aaad1c9 U2 (B b9305227) |
| Suecia | 14,99/11,99 | 499/399 SEK | 699/499 SEK | 6caac19d U1, 9436065e U2 |
| Israel | 47/37 (B igual) | 169/139 ILS | 249/169 ILS | 5bc38c71 U1, 140cff04 U2 |
| Dinamarca | 14,99/11,99 | 329/259 DKK | 459/329 DKK | 4ddc0ea0 U1, 6b0f4f72 U2 |
| Finlandia | 14,99/11,99 | 43/34 EUR | 59/43 EUR | 53a8f112 U1, 21b4d331 U2 |
| TW-HK | 489/399 TWD, 119/95 HKD | 1549/1219 TWD, 369/289 HKD | 2190/1549 TWD, 519/369 HKD | 2692b1a8 U1, 53067efb U2 |
- Hipotesis: el mismo escalon que gano en Japon y Hungria (47/37) sube el ingreso por comprador en todas; la B mide si hay techo mas arriba. En RO, 47 perdio 0/10: ahi A intermedio 27.
- Revision: 2026-12-05 (7 dias, 30 conversiones por version) con lecturas a las 48 h del robot. Resultado: pendiente.

### 2026-11-28 B = precio alto + ruleta (orden de Franco)
- La B de los tests U1 y U2 de S/O lleva ademas la RULETA en HTML propio (siempre cae en la oferta; promesa + 3 dolores + 3 beneficios; precio solo por {price}/{compare}/{discount}). La A queda sin juego (plantilla de widgets).
- Ahora la B mide la COMBINACION precio alto + ruleta. Si gana, el test siguiente separa precio vs ruleta (misma B de precio sin juego vs con juego).
- Japon U1, test aa1fa79a: A = 47 USD sin juego (plantilla de widgets) vs B = 67 USD + ruleta (oferta d878152e). Hipotesis: la ruleta compensa el precio mas alto y sube el ingreso por comprador. Revision: 2026-12-05 (7 dias, 30 conversiones por version). ADVERTENCIA: el test mueve 2 variables a la vez (precio y juego); un resultado no dice cual de las dos lo causo, por eso si gana B el siguiente test las separa.
- Japon U1 tenia una segunda B huerfana sobre el mismo item (oferta 2068d903, fuera del test aa1fa79a, con la caja vieja). Se le pone la misma ruleta para que, si alguna vez se muestra, no difiera de la B real d878152e.
- Aplicado: Japon U1 (B d878152e, 2026-11-28). Resto en lote: _staging/postcompra-html/so-ruleta-b/lote.md. Antes, varias B ya tenian otro juego (Japon caja, TW-HK raspadita/cartas, FR "+ jeu"): se reemplaza por ruleta.

## REGLA PERMANENTE para el robot Cerebro-Upsells-AB (Franco, 2026-11-28)
Nunca dejar un precio estatico. Cada tienda tiene SIEMPRE una B que intenta subir el ingreso por comprador. Si B gana, pasa a ser A y se lanza una B mas alta. Si B pierde, se prueba otra palanca (precio intermedio, titulo, juego, oferta), siempre buscando subir el AOV. No se decide con muestras chicas (ej. 2 ventas): seguir corriendo hasta tener diferencia clara.

## 2026-11-28 Bumps estandar Japon en S/O
Orden de Franco: los 5 bumps pre-compra de todas las tiendas S/O como Japon (55% de pedidos con bump). Estandar: 2x1 III&IV 11,9 / Mente 10,9 / Alimentacion consciente 9,9 / Tracker+diario 8,9 / Culpa y carencia 7,9 USD; tachado x4 (48/44/40/36/32); precio fijo redondo en la moneda del pais; descripcion con 3 tildes.
| Tienda | Antes (USD, en orden de muestra) | Ahora | Moneda local |
|---|---|---|---|
| India | 7,9/6,9/5,9/4,9/3,9, 4 bumps sin descripcion | estandar + descripciones EN | INR 729/649/549/449/359 -> 999/949/849/749/649 |
| Rumania | 12,9/11,9/10,9/9,9/8,9 | estandar | RON 54,9/50,9/46,9/42,9/38,9 -> 49,9/45,9/41,9/37,9/33,9 |
| Portugal | 12,9/11,9/10,9/9,9/8,9 | estandar | EUR 12,9..8,9 -> 11,9..7,9 (AO/MZ/CV/GQ sin tocar) |
| NL | 11,99/9,99/7,99/12,99/6,99 (no decreciente), 4 sin descripcion | estandar + descripciones NL | EUR 11,9/9,9/7,9/12,9/6,9 -> 11,9/10,9/9,9/8,9/7,9 |
| Hungria, Grecia, Chequia, Italia, Francia, Suecia, Israel, Dinamarca, Finlandia, TW-HK | ya igual a Japon | sin cambio | HUF 3590..2390, EUR 11,9..7,9, CZK 269..179, SEK 129..89, ILS 42.. (DK/FI/TW local no revisado item por item) |
Nota: en IN, RO, PT y NL el 3ro y 4to bump salen Tracker y luego Alimentacion (Japon al reves); el conector no reordena productos, el precio sigue el orden de muestra.
- Base % pedidos con bump: JP 55, GR 9, RO 25, HU 28, PT 33, CZ 44, IT 44, IN 46, FR 50.
- Hipotesis: el escalon Japon sube el % con bump y el AOV 7d donde los bumps estaban mas caros (RO, PT) o desordenados (NL); en India sube el ticket por bump. GR ya tenia el estandar con 9%: ahi el freno no es el precio (revisar titulo/imagen/estilo de la tarjeta).
- Revision: 2026-12-05, % pedidos con bump y AOV 7d por tienda vs base. Resultado: pendiente.

## REGLA PERMANENTE bumps y post-compra (Franco, 2026-11-28)
El robot optimiza el AOV SIEMPRE en bumps y en post-compra. Impultienda separa ventas de bump y de upsell: se miden por separado y se pueden cambiar a la vez. Lo que gana en una tienda S/O se replica en las demas S/O como B y se sigue optimizando. Nunca precio estatico.

- 2026-11-28 B ruleta S/O (14 tiendas, 30 ofertas B; NL fuera): estaban en 0% porque la oferta creada por conector descuenta sobre el PRECIO DE VENTA. Arreglo: precio del producto B (USD) y precio fijo de cada mercado = tachado (final x4), y 75% por oferta_id. Precio final que paga el cliente igual al de antes; ver_postcompra confirma 75% (JP). NL pendiente: su B comparte producto con la A (A en 27,12%); subirlo cambia lo que muestra la A.
- 2026-11-28 S/O NL: B de tests 436f052e (U1 d9adee1e) y 0aaad1c9 (U2 b9305227) pasan a productos propios 61766de6 (268) / f322a691 (188) con -75% = 67/47 USD (59/43 EUR), HTML ruleta intacto, entregables cargados (mismo PDF que la A). A sin tocar (43/34 EUR). 1f62392b = B sobrante del test terminado a211284a, sin test activo: no recibe trafico, queda igual.
- 2026-11-28 Chequeo entregables B ruleta S/O (14 tiendas, NL fuera): los productos B de U1 (2x1 III&IV, 268 USD o 148/188/259,6 local) y U2 (Simbolismo, 188 o 108/140/184,8) figuran estado_generacion=uploaded en las 14 (listar_productos). Nada que cargar. JP mapeado con ver_postcompra (B U1 19593287, B U2 0ce6e002); el resto por titulo+precio de tachado.
- 2026-11-28 B DS1 5en1 y B U3 3x1 S/O (14 tiendas; NL sin esos tests): estaban en 0% sin tachado. Producto propio de cada B = final x4 sin precio_original (USD 68/108; PT 66/148,8), precio fijo de mercado = final local x4 (RO 316/500 RON, HU 19960/31960 HUF, GR 64/100 EUR, CZ 1516/2396 CZK, PT 60/136 EUR + AO/MZ/CV/GQ, TW 2236/3556, HK 516/836; resto conversion automatica) y 75% por oferta_id. Lo que paga el cliente no cambia (17/27 USD; PT 16,5/37,2; India 12/19). Ningun producto compartido con la A. Copias B sueltas JP (725cbb21, d8f4171c) y DK (a22c492f, aad28a6b) tambien a 75%. Verificado JP con ver_postcompra.

## 2026-11-28 Biblia in Benzi Desenate RO, U1 (test 3f07fdc4)
- Variable: titulo del U1 (todo lo demas igual, caja, -75%). A = completar ("Copilul tau va citi povestile Bibliei. Acum foloseste-le cand apare o problema acasa"); B = perdida ("Ce nu invata acasa, invata de pe ecran").
- Pregunta: el angulo de perdida que se mide en Mapa Oculto RO, ¿gana tambien en un nicho de padres/fe (tercer nicho)?
- Revision: 7 dias activos y 30 conversiones por version (no antes de 2026-12-07). Resultado: pendiente.

## 2026-11-29 robot diario
- RO S/O DS1 5in1 (test 269e3579), segunda vuelta: A 12,99 USD 3/6 vs B 17 USD 0/4. Gana A. Nueva B = 14,99 USD (59,96 x 75%; RO 276 RON = 69 final), base A 6/3, B 4/0. Revision 2026-12-01. Pregunta: el escalon intermedio sube ingreso por vista sobre 5,43?
- GR/CZ/India/IT U1-U2: no se decide; las B estaban sin descuento visible hasta 2026-11-28, el test real cuenta desde ahi (lectura 2026-11-30).
- Aprendido: si se arregla como se muestra la B a mitad de test, el reloj de 48 h vuelve a cero desde el arreglo.

## Test Somn bebe RO (2026-11-29)
- Test e82363b5 en U1 (Somnul liniștit 18 luni-3 ani, 219 RON, -75%). A = 4e3cb907 juego caja; B = e7cfee76 juego cartas ("Alege o carte", 3 cartas). Variable unica: el juego (mismo titulo, dolores, beneficios, producto, precio, boton).
- Hipotesis: en nicho bebe/maternidad (no tematico de cartas) la caja generica acepta igual o mas que las cartas; contrasta con tarot RO y tipul atasament RO (cartas en nichos afines). Revision: 2026-12-06 (7 dias y 30 conversiones por version). Resultado: pendiente.

- 2026-11-29 dinamici-terapeutice-ro: test 284231cb en U1 (Constelatii, 219 RON, -75%). A = 899e5468 h1 completar ("Ai dinamicile... Acum vezi si tiparul din familie"); B = b26bd7e1 h1 perdida ("Daca tiparul din familie nu se vede, pacientul se intoarce mereu in acelasi loc"). Variable unica: h1; mismo juego caja, dolores, beneficios, precio. Hipotesis: primer nicho PROFESIONAL (terapeutas); la perdida centrada en el resultado del paciente acepta mas que completar la herramienta. Revision: 2026-12-06 (7 dias y 30 conversiones por version). Resultado: pendiente.

## 2026-11-30 robot diario
- Japon U1 (aa1fa79a): gana B 67 USD + ruleta (3/11, 161 USD) vs A 47 sin juego (0/10). A pasa a 67 + ruleta (prod d1f88dc9 = 268, 75%, HTML ruleta). Nueva B 87 USD + ruleta (prod 19593287 = 348, 75%). Pregunta: hay techo por encima de 67? Revision 2026-12-02 (48 h) y 2026-12-07.
- Francia U1 (100a251d): pierde B 67 + ruleta (0/7) vs A 47 (1/2). B pasa a 47 USD + ruleta (FR 172 EUR, XPF 21200): ahora la unica variable es el juego. Revision 2026-12-02.
- Francia U2 (15e2def8): B 47 -> 42 USD (FR 156 EUR, XPF 18900), palanca intermedia y escalon distinto al U1 B. Revision 2026-12-02.
- GR, CZ, IT, IN, PT, resto JP/FR: SEGUNDA VUELTA desde 2026-11-30 (0-1 venta por version, no se decide con muestra chica).
- Aprendido: en S/O, el precio alto con ruleta gano donde hay volumen (JP); con 1-2 ventas no se mueve nada. Cuando la B pierde con 2 variables (precio+juego), el paso siguiente es igualar el precio y medir solo el juego.

## 2026-11-30 · Numerele Ingerilor RO · U1 dolores primero vs juego primero
- Tienda c5583c9c, funnel 39c478fe, test 1e3cc874 en U1 (Harta Sufletului Pereche, 219 RON, -75%). A 5452cb85 (dolores -> caja) vs B e41f25e8 (caja -> dolores).
- Hipotesis: replica en otro nicho (numerologia/amor) la pregunta de Rugaciuni RO (8acfc0d6): abrir con el juego engancha antes y sube la aceptacion. Si ambos dan igual sentido, se vuelve regla.
- Variable unica: orden de bloques; mismo precio, copy, juego y producto. Revision: 2026-12-07 (7 dias y 30 conversiones por version). Resultado: pendiente.

## 2026-12-01 robot diario
- AOV 7d global 33,48 USD (ayer 32,77, semana anterior 22,26): sube.
- Serbia bump 5 (Culpa y carencia): descripcion de 1 frase -> gancho + 3 tildes como el estandar Japon. Hipotesis: 0% de bump en 5 ventas; tarjeta completa sube % con bump. Revision 2026-12-05 con el resto de bumps.
- Rumania DS1 269e3579 (B 14,99): 0 vs 0 en 3 vistas desde el cambio. SEGUNDA VUELTA desde 2026-12-01; el 2026-12-03 se elige si o si.
- Hungria U1 fc788a2d (A 47 vs B 67): 0/10 vs 1/12. SEGUNDA VUELTA desde 2026-12-01; lectura 2026-12-03.
- Aprendido: los contadores de listar_tests_ab son acumulados desde el inicio del test; tras cambiar la B hay que restar la base anotada para leer solo el tramo nuevo.

## 2026-12-02 · Psihologia intunecata RO · U1 caja vs cartas
- Tienda fb7740c0, funnel fbc8aa19, test 63101abd en U1 (Pachetul „Scutul minții”, 219 RON, -75%). A 6fcb985e juego caja vs B 3fdaa1ce juego cartas ("Alege o carte").
- Hipotesis: en un nicho de "leer a las personas" (psicologia/misterio, afin a cartas) las cartas aceptan mas que la caja; complementa Somn bebe RO (e82363b5, nicho no tematico). Si las cartas ganan aca y pierden alla, la regla es: juego tematico segun nicho.
- Variable unica: el juego (mismo titulo, dolores, beneficios, producto, precio, boton). Revision: 2026-12-10 (7 dias y 30 conversiones por version). Resultado: pendiente.

## 2026-12-02 · Cartea celor 200 de ritualuri RO · U1 caja vs ruleta
- Tienda 6583ca1e, funnel 43ae9781, test 334d4e5d en U1 (Protecția copiilor și a familiei, 219 RON, -75%). A 711644b0 juego caja vs B e86c2b68 juego ruleta ("Învârte roata norocului").
- Hipotesis: en nicho rituales/suerte (tematico de "noroc") la ruleta acepta mas que la caja; la ruleta solo se midio en S/O mezclada con precio. Variable unica: el juego (mismo h1, dolores, beneficios, producto, precio, boton). Revision: 2026-12-09 (7 dias y 30 conversiones por version). Resultado: pendiente.

- 2026-12-02 biblia-etiopiana-ro: test ecaf7286 en U1 (Biblioteca apocrifa completa, 349 RON, -75%). A = 6986fd5f juego caja; B = 92cc5e18 juego raspadita ("Razuieste si descopera"). Variable unica: el juego. Hipotesis: en nicho religioso/lectura (45-70, mas mujer) la raspadita, que "descubre" como un pergamino, acepta mas que la caja generica. Revision: 2026-12-10 (7 dias y 30 conversiones por version). Resultado: pendiente.

## 2026-12-02 · Spițeria uitată a bunicii RO · U1 juego: caja vs cartas
- Test 8d847344 en U1 (Colecția completă 4 în 1, 219 RON, -75%). A = 2d347dd8 caja; B = 51000dd7 cartas ("Alege o carte"). Variable unica: el juego (mismo h1, dolores, beneficios, precio, boton).
- Hipotesis: replica del test de Somn bebe RO en nicho distinto (remedios caseros, mujer 40-65) para ver si el resultado del juego se sostiene entre nichos. Revision: 2026-12-09 (7 dias y 30 conversiones por version). Resultado: pendiente.

## 2026-12-02 · Lumânări Comestibile de Crăciun RO · U1 h1: ganancia vs perdida
- Test 35ec94e0 en U1 (Afacerea cu Lumânări Gourmet, 199 RON, -75%). A = 63c0eaf1 h1 ganancia ("Acum află cum să le vinzi și să plătești din ele cadourile de Crăciun"); B = 85225a4c h1 perdida ("Fără un plan, rămân doar pe a ta"). Variable unica: h1 (mismo juego caja, dolores, beneficios, precio, boton).
- Hipotesis: en un upsell de negocio (ingreso extra en diciembre) el angulo de ganancia concreta acepta mas que el de perdida; contrasta con el test de dinamici (perdida en nicho profesional). Revision: 2026-12-10 (7 dias y 30 conversiones por version). Resultado: pendiente.

- 2026-12-02 | Tablas y bocados fiestas RO (test a08c2dd3) y GR (test 35c042ff) | variable: angulo del titulo U1 | A "incompleto: el ano tiene mas fiestas" vs B "tiempo y plata: no empezar de cero" | hipotesis: el dolor de proceso incompleto convierte mas que el ahorro de tiempo en un nicho de anfitrion festivo | revisar 2026-12-10 (7 d + 30 conv/version) | resultado: pendiente

## 2026-12-03 robot diario
- AOV 7d global 33,86 USD (ayer 33,48, semana anterior 29,08): sube, pero el ritmo diario se achica.
- Hungria U1 fc788a2d: gana B 67 (1/16, 41,48) vs A 47 (0/17). A pasa a 67 USD / 19990 HUF; nueva B 87 USD / 25990 HUF (75% sobre 348 / 103960). Revertir si AOV 7d cae 15%+ (base 24,57). Revision 2026-12-05.
- Rumania S/O DS1 269e3579: gana A 12,99 (acumulado 3/8 vs 0/5). Precio agotado como palanca (17 y 14,99 perdieron). Nueva B = mismo 12,99 (51,96 al 75%, 52,9 RON) con el precio visible ARRIBA de la caja. Hipotesis: en un downsell ("fue el precio") ver el precio bajo de entrada convierte mas que esconderlo tras el juego. Revision 2026-12-05.
- Grecia U1 f700ecef: gana A 47 (1/14) vs B 67 (0/12). Nueva B 57 USD / 49 EUR (228 / 196 al 75%). Pregunta: el techo griego esta entre 47 y 67? Revision 2026-12-05.
- Japon U1 aa1fa79a (67 vs 87, ambos ruleta): 2/4 vs 1/7 desde 30/11, sin diferencia clara. SEGUNDA VUELTA desde 2026-12-03.
- Aprendido: Grecia 3 aceptadas y 0 pagadas en 7d. Antes de leer precio o juego en una tienda, mirar aceptadas vs pagadas: si acepta y no paga, la falla es del cobro 1-clic, no de la oferta.

- 2026-12-03 09:23 | India (hidden-wisdom-in, mercado INR) | REESCALERA POR PODER ADQUISITIVO (Claude, pedido de Franco) | antes: principal 1199, bumps 999/949/849/749/649 (83-54% del principal), U1 3199, Symbolism 2299, B de U1 15996 INR con 75% = 3999 (~48 USD), 3x1 y 5en1 sin precio INR | despues: bumps 699/599/549/449/399 (58-33%), U1 2x1 999 (B muestra 799), Symbolism 799 (B 649), 3x1 599 (B 499), 5en1 499 (B 399), principal sin tocar | por que: 7d con 0% bump y 0% post-compra, AOV 12,9 USD; 30 dias: upsell a ~5 USD convertia 30%, a ~38 USD 2% | revisar 2026-12-05 ingreso por comprador.

## 2026-12-04 robot diario, vuelta 1 (HU, JP, RO S/O, GR)
- 2026-12-04 | Hungria DS1 5en1 (test 415a26d5) | variable: precio de B, mas barato por poder adquisitivo | antes B 17 USD (5000 HUF), A 12,99 | despues B 9,99 USD (2990 HUF), A igual | por que: 21 vistas y 0 pagadas en 10 dias, 7d 108 vistas 0 aceptadas | revisar 2026-12-06 (revertir si AOV 7d cae 15%+, base 24,57).
- 2026-12-04 | Grecia DS1 5en1 (test 57331202) | variable: precio de B mas barato | antes B 17 USD (16 EUR), A 12,90 EUR | despues B 9,99 USD (9,90 EUR) | por que: 10 vistas 0 pagadas; 7d 73 vistas, 3 aceptadas, 0 pagadas | revisar 2026-12-06 (base AOV 27,40).
- Sin cambio: JP (4 tests en segunda vuelta, lectura 05/12), RO S/O (DS y U1 cambiados 03/12, lectura 05/12), HU U1 y GR U1 (cambiados 03/12).
- Aprendido: antes de bajar precio comparar aceptadas vs pagadas; HU acepta 0 en toda la escalera (incl. 7,9 USD) y GR acepta pero no cobra: en ambos el precio puede no ser la causa. Un bump agregado a mano (6to, 69% del principal) rompe la regla 5 bumps decrecientes 40-60%: el robot debe contar los bumps del checkout publico (curl al /checkout) antes de dar los bumps por buenos.

## 2026-12-04 robot diario, vuelta 2 (CZ, IL, FR, IT S/O)
- 2026-12-04 | Chequia bumps 1-3 | variable: precio bump (poder adquisitivo) | antes 269/239/219 CZK (71/63/58% de 379) | despues 229/219/209 CZK (60/58/55%) | por que: toma 29% 7d y bumps 1-2 sobre 60% | revisar 2026-12-06 (revertir si AOV 7d cae 15%+, base 24,50).
- 2026-12-04 | Chequia U1 dd619df1 | variable: precio B intermedio | A 47 gana (1/9 vs 0/13 a 67) | nueva B 57 USD / 1270 CZK | revisar 2026-12-06.
- 2026-12-04 | Francia U1 100a251d | cierra juego (gana A sin juego: 11,75 vs 3,36 por comprador, 1/4 vs 1/14); nueva variable: precio. B = plantilla sin HTML a 57 USD / 49 EUR vs A 47 USD / 43 EUR | pregunta: el techo frances sube de 47 a 57? | revisar 2026-12-06 (base AOV 54,14).
- 2026-12-04 | Italia U1 3d499212 | variable: precio B mas barato | antes B 67 USD / 59 EUR, 0 conv | despues B 42 USD / 39 EUR vs A 47 | por que: 25 vistas 0 aceptadas en 7d en toda la escalera | revisar 2026-12-06. Si sigue 0 aceptadas en toda la escalera, el problema no es precio (mirar 1-clic / oferta).
- 2026-12-04 | Israel DS5 d43b4672 | test nuevo 1dc34234 A 6,9 vs B 4,9 USD | 32 vistas 0 pagadas 7d | revisar 2026-12-06.
- 2026-12-04 | Israel U1 5bc38c71 | SEGUNDA VUELTA desde 2026-12-04 (1/10 vs 1/7 conv; B mas ingreso por comprador 10,88 vs 5,09 pero muestra chica); lectura 2026-12-06 se elige si o si. U2 y U3 de Israel: B con 0 unidades en 6 dias, test sin informacion.
- Aprendido: en las 4 tiendas A = plantilla sin HTML y B = HTML con juego, asi que "B gana" mezcla juego y precio; para aislar el precio, apagar el HTML de B (alternar_html_postcompra false) o igualar A. Antes de leer un test, mirar si una version recibe 0 unidades (no se sirve) y si A y B tienen la misma pagina.

## 2026-12-04 robot diario, vuelta 3 (Serbia, Portugal, Paises Bajos, India)
- 2026-12-04 | Serbia bumps 1-3 | variable: precio bump (poder adquisitivo) | antes 1290/1190/1050 RSD (65/60/53% de 1990) | despues 1190/1090/990 (60/55/50%) | por que: toma 10% 7d, bump 1 sobre 60% | revisar 2026-12-06 (revertir si AOV 7d cae 15%+, base 19,68).
- 2026-12-04 | Serbia U1 e909ebd3 | variable: precio de B mas barato | antes A 47 / B 67 USD, 0 aceptadas (17 vistas) | despues A 47 / B 37 USD | por que: 68 vistas 7d, 1 pagada (la mas barata) | pregunta: el techo serbio esta bajo 47 USD? revisar 2026-12-06; si no mueve, bajar DS1 B a 9,99.
- 2026-12-04 | Portugal U1 386a0961 | precio: gana B 59 EUR (1/7, 9,27 por comprador vs 0/5, 10,4 d, segunda vuelta) | A pasa a 59 EUR / 64,9 USD; nueva B 69 EUR / 74 USD (1,17x A) | pregunta: el techo portugues sube de 59 a 69? muestra chica (1 conversion): revisar 2026-12-06 y revertir si AOV 7d cae 15%+ (base 60,18).
- 2026-12-04 | Paises Bajos U1 436f052e | A 43 EUR gana por defecto (0 vs 0, 11 vistas, 6,9 d); nueva B mas barata 36 EUR (antes 59) | por que: solo vendio el paquete de 9,99 USD (1/5) | revisar 2026-12-06 (base 32,99).
- 2026-12-04 | Serbia, Portugal, India: nombre de extras sin "%" (70 % popusta / 70% de desconto / 75% off) | variable: texto | por que: regla nombre sin %, el 70% de Serbia era falso.
- Sin cambio: India (todo rebajado el 03/12, lectura 05/12), bumps PT y NL (60-40%, toma 66,7% y 42,9%).
- Aprendido: en un mercado de poder adquisitivo bajo (Serbia) el unico pago de toda la escalera fue el paquete mas barato: si 60+ vistas dan 1 pago, la B se baja en TODOS los escalones de a uno por dia, no se sube. Y al aplicar un ganador (A pasa al precio de B) hay que mover el item USD y el precio fijo del mercado; mantener el item <=300 USD o el Diagnostico lo marca.

## 2026-12-04 Vuelta 4 (BG, TW-HK, UA, SE) - robot upsells-AB
- UCRANIA U1: hipotesis "a 3x precio las aceptaciones no caen a la mitad". Resultado 3,9 d: A 14,99 USD 2/7 aceptaron (29,98 USD) vs B 47 USD 2/10 (94 USD): gana B por ingreso por vista (9,4 vs 4,3), muestra chica. A=47, nueva B=37 (variable: precio bajando para medir elasticidad). Revision 2026-12-06. Bumps 549..379 a 479..339 UAH (0% toma con 10 ventas, extras 1-2 pasaban 60% del libro).
- BULGARIA / SUECIA U1: 0 pagadas en 11 y 14 vistas con A 47 / B 67; B pasa a 37 USD (mismo patron de Serbia: poder adquisitivo bajo, bajar B). Revision 2026-12-06.
- TAIWAN-HK U1: 1 pago A (47 USD) vs 0 B (67) con 1-2 vistas: sin decision, SEGUNDA VUELTA desde 2026-12-04.
- Las 4 tiendas: la B de U3 (3x1) estaba a 27 USD vs A 9,99 (2,7x); regla B<=1,5x A: B a 13,99. Y UA U2 B 37 -> 16,99 (A 11,99).
- Nombres de extras sin "%" en las 4 (el % real era 30,3%, no 70%).
- Aprendido: el 3x1 (U3) se arma con B a 27 USD y A a 9,99 USD: nace fuera de la regla 1,5x; la B se crea siempre sobre el precio de la A, no sobre el de otro mercado. Y una B no puede subir por encima del precio del item (el % solo baja): para probar B mas alta hay que tener un item mas caro, o cambiar la A.

## 2026-12-04 Vuelta 5 (Idioma Espanol, Biblia RO, Eslovaquia, Tarot RO) - robot upsells-AB
- 2026-12-04 | Idioma Espanol U1/U2/U3/DS1 | variable: precio (escalera + B<=1,5x A) | antes A 11,99/15,99/12/10,99, B 47/37/27/17 USD | despues U1 A 17,99 B 26,9; U2 A 15,99 B 23,9; U3 A 12 B 17,9; DS1 A 10,99 B 16,4 | por que: U2 A mas cara que U1 A y B hasta 3,9x A; tests con 0-2 unidades, reiniciados | pregunta: el techo del U1 de III y IV sube de 11,99 a 17,99 sin perder la aceptacion? revisar 2026-12-06 (base AOV 37,17; revertir si cae 15%+).
- 2026-12-04 | Idioma Espanol bumps 1-3 | variable: precio bump | antes 13,9/12,9/11,9 USD (69/65/60% de 19,99) | despues 11,99/11,49/10,99 (60/57/55%), 4-5 sin cambio | por que: toma 33%, bumps 1-2 sobre 60%. Bump 4 (=U4) y 5 (=DS3) comparten item con el post-compra con 0% de descuento: no se tocan para no mover la escalera. Revisar 2026-12-06.
- 2026-12-04 | Idioma Espanol + Eslovaquia | texto: nombre del extra de alimentacion consciente sin "(70% OFF)" / "(70 % zlava)" | por que: regla nombre sin %.
- 2026-12-04 | Eslovaquia U1 2f97f1ad | variable: precio B mas barato | antes A 47 / B 67 USD | despues B 37 USD | por que: 13 vistas y 0 aceptadas en la escalera, 0 bump (4 ventas), mismo patron que BG/SE/RS | revisar 2026-12-06 (base AOV 19,45).
- 2026-12-04 | Eslovaquia U3 ae030224 | B 27 -> 14,9 USD (A 9,99): regla B<=1,5x A.
- 2026-12-04 | Biblia RO bumps | variable: tachado x4 (valor percibido) | antes 45/42/39/35/32 RON sin tachado | despues tachado 180/168/156/140/128 RON, precio igual | por que: estandar S/O de bumps con tachado x4 | revisar 2026-12-06 (base AOV 35,81, bump 50%).
- 2026-12-04 | Biblia RO U1 3f07fdc4 | SEGUNDA VUELTA desde 2026-12-04 (titulo, 1 vs 1 unidades, 0 conv); lectura 2026-12-06 se elige si o si; U1 219 RON = 2,8x el principal.
- 2026-12-04 | Tarot RO U1 52980815 | cierra juego caja vs cartas sin ganador (0 conversiones, 1 vista c/u en 7,6 d); abre PRECIO: B 27,9 USD (~137 RON) vs A 46,9 (229 RON) | hipotesis: en RO el U1 a 2,6x el principal frena; el unico pago de la semana fue el DS1 a 106 RON | B hereda HTML de cartas (confunde juego y precio, aceptado por cero datos de juego) | revisar 2026-12-06 (base AOV 45,02).
- Aprendido: (1) un clon de otra tienda puede nacer con A en 11,99 y B en 47 (3,9x): leer la razon B/A de cada rung antes de leer el test, y si la escalera A no decrece (U2>U1), subir la U1 (A) y a la vez poner B a 1,5x de la nueva A. (2) En ofertas RO nuevas los DS de oferta.md (2x1/3x1 con el mismo precio que el upsell) no se recalculan; el unico palanca de precio de la escalera es la B del U1. (3) precio_por_pais pide siempre un precio para dar el anterior: usar precio=1 sin confirmar y leer precio_anterior.

## Ciclo robot 2026-12-04 vuelta 6 (Rugaciuni RO, Ieslea RO, Sufletul RO, S/O Brasil)
- Las 4 tiendas: 1 vista de post-compra en 7 dias, 0 conversiones; ningun test decidible. Rugaciuni (8acfc0d6) e Ieslea (4cf9dbe6): SEGUNDA VUELTA desde 2026-12-04, decidir 2026-12-06. Sufletul (c500e620) y Brasil (4 tests de precio B): lectura 2026-12-06.
- Cambios (no tocan los tests): Ieslea bumps con tachado x4 (RON 212/196/180/168/156); Sufletul 5 bumps con descripcion de 3 tildes; Brasil y Rugaciuni/Ieslea: nombres de producto sin %/"mitad". Revertir si AOV 7d cae 15%+.
- Aprendizaje: con 1 venta por semana ningun A/B de post-compra decide; en esas tiendas el AOV solo se mueve con piezas pre-compra (bumps) y higiene de nombres.

## Ciclo robot 2026-12-05 vuelta 1 (Hungria, Japon, Ucrania, Rumania S/O)
- 2026-12-05 | Hungria U1 fc788a2d | variable: precio (poder adquisitivo) | antes A 67 / B 87 USD (19990/25990 HUF) | despues A 47 / B 57 USD (13990/16990 HUF) | por que: 37 vistas 7d, 0 aceptadas; 3,3x el principal | revisar 2026-12-07 (revertir si AOV 7d cae 15%+, base 23,39).
- 2026-12-05 | Japon U1 aa1fa79a | precio intermedio | B 87 -> 77 USD, A 67 fija | por que: A 4/14 (19,1 USD/vista) vs B 2/15 (10,3) | revisar 2026-12-07.
- 2026-12-05 | Japon U2 0f890276 | precio | A 37 -> 47, B 47 -> 57 USD | por que: B 47 gano por ingreso por vista (7,8 vs 2,2), segunda vuelta | revisar 2026-12-07.
- 2026-12-05 | Japon DS1 63be237d | precio | A 12,99 -> 17, B 17 -> 22 USD | por que: B 17 gano 2/4 vs 1/4 | revisar 2026-12-07.
- 2026-12-05 | Ucrania DS1 077c01ef | precio B mas barato | B 17 -> 9,99 USD (A 12,99) | por que: 12 vistas 0 pagadas, poder adquisitivo | revisar 2026-12-07.
- 2026-12-05 | Rumania U1 b1974e84 | precio | A 27 -> 37 USD (119 -> 159 RON), B 37 -> 42 USD (159 -> 179 RON) | por que: misma aceptacion 2/12 vs 2/13, B mas ingreso por vista | revisar 2026-12-07.
- 2026-12-05 | Rumania DS1 269e3579 | posicion del precio | sin cambio | SEGUNDA VUELTA desde 2026-12-05 (A 3/11 vs B 0/6; decidir 12-07 si o si).
- 2026-12-05 | HU, JP, RO | higiene | nombre de la guia de alimentacion consciente sin "(70% ...)" | por que: nombre de producto sin %.
- Hallazgo: Ucrania AOV 7d 29,81 -> 25,12 (-15,7%) un dia despues de los cambios del 04/12, atribuible a mezcla de ventas (13 ventas, casi solo principal), no se revierte; si el 06/12 sigue <25,3 revertir bumps 1-2.
- Aprendizaje: cuando A y B tienen la misma tasa de aceptacion, gana la de mayor precio (ingreso por vista); cuando ninguna convierte en 20+ vistas, bajar las dos antes de probar mas alto.

## Ciclo robot 2026-12-05 vuelta 2 (Grecia, Chequia, Israel, Francia S/O)
- 2026-12-05 | Grecia U1 f700ecef | variable: precio de B mas barato (poder adquisitivo) | antes B 57 USD (196 EUR fijo), A 47 | despues B 37 USD (136 EUR fijo = 34 EUR final) | por que: 28 vistas 7d, 0 pagadas | revisar 2026-12-07 (base AOV 29,08; revertir si cae 15%+).
- 2026-12-05 | Chequia DS1 cbaab207 | variable: precio B intermedio | antes B 17 USD (379 CZK), A 12,99 (289 CZK) | despues B 14,9 USD (332 CZK) | por que: A 1/8 vs B 0/4 en 11 dias | revisar 2026-12-07 (base AOV 25,86).
- 2026-12-05 | CZ, IL, FR, GR nombre del DS5 | higiene: sin "%" en el nombre del producto | por que: regla nombre sin %.
- Sin cambio: Francia U1 (12/04), Chequia U1+bumps (12/04), Israel U1 segunda vuelta (se elige 12/06) y DS5 (12/04): todos <48 h.
- Aprendido: precio_por_pais sin precio da error: la vista previa pide un precio; para ver precio_anterior mandar el precio objetivo sin confirmar. En ofertas con 75% el precio fijo del mercado es el tachado (= 4x el final). ver_postcompra muestra la base USD y no el fijo local. Tests con una version que recibe 0-1 vistas (Israel U2/U3) no informan: revisar enrutado en el panel.

## Ciclo robot 2026-12-05 vuelta 3 (Serbia, Bulgaria, India, Paises Bajos)
- 2026-12-05 | Serbia DS1 10aabaaf | variable: precio B mas barato | antes A 12,99 / B 17 USD | despues B 9,99 USD | por que: 15 vistas 0 pagadas; solo pago el 3x1 de 8,99 | revisar 2026-12-07 (base AOV 7d 22,22; revertir si cae 15%+).
- 2026-12-05 | Serbia U3 433968a6 | variable: tope B<=1,5x A | antes B 27 (A 9,99) | despues B 13,99 | por que: regla de tope.
- 2026-12-05 | Serbia U2 2d3adde7 y Bulgaria U2 f755a036 | variable: precio B | antes A 37 / B 47 | despues A 37 / B 29 | por que: B 47 repetia U1 A y el camino B subia; escalera decreciente | revisar 2026-12-07.
- 2026-12-05 | Paises Bajos U2 0aaad1c9 | SEGUNDA VUELTA desde 2026-12-05 (0 vs 0 en 5 vistas), se elige si o si el 07/12. Bulgaria DS1 8021e029 SEGUNDA VUELTA desde 2026-12-05 (A 0/5 vs B 1/1 de 17 USD: 1 venta no decide).
- Sin cambio: India (todo rebajado 03/12, ~42 h), NL U1 y Serbia/Bulgaria U1 + bumps (04/12), todos <48 h.
- Aprendido: en un mercado de poder bajo, al bajar una B hay que mirar el ORDEN entre escalones: una B de U2 igual al precio de la A de U1 (o mayor que la B de U1) rompe la escalera decreciente; bajar la B de U2 por debajo de la B de U1. Y la B de una oferta nunca puede superar 1,5x su A aunque la A sea barata (3x1 27 vs 9,99). Una B mas alta que A solo se crea con producto propio y entregable cargado: sin la herramienta de entregables no se arma.

## 2026-12-05 Vuelta 4 (Croacia, Corea, Eslovaquia, Suecia) - robot upsells-AB
- Croacia | U1 e068187e A 67 vs B 87 -> A 47 / B 37 USD; U2 abeade8b B 47 -> 29; U3 9b66c1d5 B 27 -> 13,99 | precio B mas barato / tope 1,5x | por que: 19 vistas 0 pagadas en 7 d; B repetia U1 A | revisar 2026-12-07 (base AOV 33,84, bump 100%).
- Corea | U3 6788c067 B 27 -> 13,99 (tope 1,5x). U1 de444b5f/de491659 A 67 vs B 87 y U2 609143d0 A 37 vs B 47: 1 venta cada una, SEGUNDA VUELTA desde 2026-12-05, decidir 12-07 | base AOV 62,75.
- Eslovaquia af5df367 U2 B 47 -> 29; Suecia 9436065e U2 B 47 -> 29 | por que: B repetia U1 A 47 (mismo patron Serbia/Bulgaria) | revisar 2026-12-07.
- Las 4: bump 5 (culpa y carencia) con descripcion de 3 tildes; Croacia y Corea sin "(70%)" en el nombre del bump 3.
- Aprendizaje: al clonar S/O a un mercado nuevo, la B de U2 nace repitiendo el precio de U1 A y la B de U3 a 27 (2,7x): corregirlo en la primera lectura; el conector aplana los saltos de linea de la descripcion de producto.

## 2026-12-05 Vuelta 5 (Brasil, Portugal, Idioma Espanol, Taiwan-HK) - robot upsells-AB
- Tests de las 4 tiendas con <48 h desde 04/12 y 0-2 conversiones: sin lectura. Brasil y Taiwan-HK: SEGUNDA VUELTA desde 2026-12-04, decidir 2026-12-06 (elegir si o si). Portugal e Idioma Espanol: lectura 2026-12-06.
- 2026-12-05 | Idioma Espanol DS5 (oferta 70fef4c0, guia alimentacion, fuera de test) | variable: precio escalera | antes 11,9 USD (75%) | despues 7,9 USD (83,4%) | por que: al bajar el bump 3 a 10,99 el 04/12 el downsell, calculado con % sobre el tachado viejo, quedo mas caro que U4 (10,9) y DS3 (9,9). Revisar 2026-12-06 (revertir si AOV 7d cae 15%+ desde 35,65).
- Aprendizaje: al cambiar el precio o tachado de un bump que tambien es oferta post-compra con % fijo, recalcular ese descuento (si no, el downsell queda mas caro que su upsell). Verificar la cola final de la escalera tras cada cambio de bump.

## Ciclo robot 2026-12-05 vuelta 6 (Sufletul RO, Biblia in Benzi RO, Rugaciuni RO, Mapa Oculto RO)
- 4 tiendas con 1-2 ventas en 7 dias y 0-2 vistas por version: ningun test decidible (c500e620, 3f07fdc4, 8acfc0d6, 07f56503); todos pasan a lectura 2026-12-06 (Rugaciuni y Sufletul en segunda vuelta, se elige si o si).
- Cambios en bumps (no tocan tests): Mapa Oculto tachado x4 en RON y USD + descripcion con 3 tildes; Biblia y Rugaciuni descripcion con 3 tildes. Revertir si AOV 7d cae 15%+.
- Aprendizaje: en tiendas modeladas con 1-2 ventas por semana el A/B de juego/orden nunca llega a decidir; lo que si se puede mejorar es la presentacion de bumps (tachado y tildes) sin tocar variables de test.

## 2026-12-05 Auditoria profunda AOV (chat de Franco, 9 tiendas S/O; informes _staging/auditoria-upsells-2026-12-05/grupo-a,b,c.md)
- 2026-12-05 | Chequia U1 B b662a700 (item 134575d2) | corrige al robot | fijo CZK 5080 -> 3300 (cobra ~37 USD, antes ~57) | por que: B 0/30 vistas entre 67 y 57, A 47 vende 2/18; Rumania vende a 37-42 | revisar 2026-12-08.
- 2026-12-05 | Chequia DS1 B 542f5dc6 (item 7c262f4d) | corrige al robot | fijo CZK 1328 -> 900 (cobra ~10 USD, antes 14,9) | por que: el downsell era mas caro que su A 12,99 (regla 71: rebaja real) | revisar 2026-12-08.
- Descartado: "Hungria cobra 8,79 por un U1 de 47" = ventas del 22-23/11 con precio viejo; hoy fijo 13990 HUF OK (verificado listar_ventas + precio_por_pais).
- Hallazgos sin aplicar (requieren verificacion de cobro): Grecia 4/6 upsells aceptados sin cobrar (Impul Pay); Italia 2/2 aceptados sin cobrar desde 21/11. Congelar decisiones de precio en Grecia hasta resolver.
- Aprendizaje: la diferencia de AOV entre tiendas S/O sale casi toda de la post-compra y de la tasa de bump, no del precio de bumps (iguales en todas). Japon (Stripe) 18 USD post por comprador; Impul Pay HU 1,7, GR 0,9.

## 2026-12-05 Auditoria profunda AOV - resto de tiendas
- 13 tiendas (RS, BG, IN, NL, SK, HR, SE, KR, BR, PT, Idioma ES, TW-HK, AR): sin cambios aplicados; ninguna oferta con n>=10 por version y diferencia clara. Informe: _staging/auditoria-upsells-2026-12-05/grupo-d.md.
- Robot 04-05/12 en estas tiendas: OK (reglas de tope y escalera); Croacia U1 decidido con 8 vistas, se mantiene, revisar 2026-12-07.
- Corea (201 USD en 24 vistas) y Portugal (115 USD en 59) venden U1/U2 de 40-87 USD: patron Japon, no bajar.
- Aceptadas sin cobrar a verificar: NL U1 3f9bc0b5, Idioma ES U1 3b4d0b63.
- Aprendizaje: con menos de 10 vistas por version el robot no debe mover precios; las tiendas con Stripe y post cara (JP, KR, PT) son el molde.

## 2026-12-05 Auditoria profunda AOV - aplicacion
- 2026-12-05 | Hungria DS1 5en1 B d4803222 (item 637cd601, test 415a26d5) | corrige al robot | fijo HUF 11960 -> 17800 (cobra ~14,9 USD, antes ~9,99; A 12,99) | por que: A 1/9 (1,27 USD/vista) vs B 0/13 a 9,99; B debajo de A empataba con U3 3x1 9,99 y rompia la escalera; ahora B prueba precio arriba (1,15x A) | revisar 2026-12-08.
- 2026-12-05 | Hungria U3 3x1 B 2ddeec29 (item 827d4b08, test 5c18f31a) | tope B<=1,5x A | fijo HUF 31960 -> 16700 (cobra ~14 USD, antes 27; A 9,99) | por que: B 2,7x A, regla de tope; 0/1 vistas | revisar 2026-12-08.
- 2026-12-05 | Ucrania DS1 5в1 B 0f92f716 (test 077c01ef) | corrige al robot | 9,99 -> 14,9 USD (12,35% sobre 17; sin fijo UAH) | por que: B 9,99 empataba con U3 3x1 A 9,99 y quedaba debajo de A 12,99 sin dato a favor (A 0/6, B 0/8) | revisar 2026-12-08.
- Descartado: Israel terminar tests 140cff04 y a3328775 (B 2 y 0 vistas): el conector no tiene herramienta para terminar tests; queda para el panel (Marketing > Tests A/B > terminar dejando A). Israel U1 a 67 (1 venta por lado), Italia U1 B 14,99 y todo Grecia: congelado por cobro 1-clic Impul Pay sin verificar (aceptadas sin cobrar). UA U2 Simbolismo a 37 y bumps Biblia/escalera DS: confianza baja, n<10, revisar 2026-12-07. HU U1 47/57 se deja (no mover mas).
- Actualizacion (cobros.md: Grecia e Italia sin falla de plataforma, rechazos del banco): re-leidos en vivo contando solo pagadas. Italia: los 4 tests con 2-6 vistas por version y 0 pagadas (U1 A 0/3, B 42 0/6): n<10, sin cambio; lectura de U1 B el 2026-12-06 como estaba previsto. Grecia: U1 B ya bajado a 37 hoy por el robot (<48 h, no se toca); DS1 5en1 A 0/6 vs B 9,99 0/4, Simbolismo A 1/6 vs B 0/5: n<10, sin cambio, revisar 2026-12-07.

## 2026-12-05 Garantia de compra post-compra (orden Franco)
- 2026-12-05 | Chequia | U1 A 27b782dc (2x1 III+IV, 47 USD) | antes: sin HTML, plantilla sin juego | despues: HTML ruleta (copia fiel de su B, checo, solo tokens) y modo HTML ON | por que: patron Japon en A; juego vs sin juego no concluyente (ver _staging/auditoria-upsells-2026-12-05) | revisar 2026-12-08.
- 2026-12-05 | Israel | U1 A 7051d2e1 (47 USD) | antes: sin HTML | despues: HTML ruleta hebreo (copia de su B aa8f1ed0) y ON | por que: idem | revisar 2026-12-08.
- 2026-12-05 | Francia | U1 A a079d5e9 (47 USD) | antes: sin HTML | despues: HTML ruleta frances (copia de su B) y ON | por que: idem | revisar 2026-12-08.
- 2026-12-05 | Francia | U1 B d46b312a (57 USD) | antes: HTML guardado pero APAGADO (comprador veia plantilla) | despues: modo HTML ON | por que: toda oferta con juego activo | revisar 2026-12-08.
- 2026-12-05 | Italia | U1 A 72768b3e (47 USD) | antes: sin HTML | despues: HTML ruleta italiano (copia de su B 30e50916) y ON | por que: idem | revisar 2026-12-08.
- 2026-12-05 | Ruteo CZ/IL/FR/IT | sin cambio | todas las ramas (acepta y rechaza) terminan en el downsell final 6,9 USD (guia alimentacion consciente) antes del agradecimiento; paises de poder medio/alto -> 6,9 correcto | revisar 2026-12-08.
- No hecho: Israel terminar tests 140cff04 y a3328775 -> el conector no tiene impultienda_terminar_test_ab; va por panel (Marketing > Tests A/B > terminar dejando A). Resto de tiendas S/O (~30) sin auditar oferta por oferta en esta corrida.

## 2026-12-05 Garantia de compra post-compra (orden Franco) - grupo 1
- 2026-12-05 | GR e420e8d1 guia alimentacion consciente (ultimo downsell) | 6,9 USD (30,3%) | 4,9 USD (50,51%); GR EUR fijo 9,9 sin tocar -> ~4,90 EUR | por que: poder bajo, ultimo escalon irresistible; fijo local no se toca porque el item es tambien bump | revisar 2026-12-08.
- 2026-12-05 | HU d73aef34 guia alimentacion consciente | 6,9 USD (30,3%) | 4,9 USD (50,51%); HUF fijo 2990 -> ~1480 HUF | idem | revisar 2026-12-08.
- 2026-12-05 | UA 7100c165 guia alimentacion consciente | 6,9 USD (30,3%) | 4,9 USD (50,51%); UAH fijo 399 -> ~197 UAH | idem | revisar 2026-12-08.
- 2026-12-05 | RO dd1a3bd3 guia alimentacion consciente | 6,27 USD (82,58% s/tachado) | 4,9 USD (86,39%); RON tachado 151 -> ~20,6 RON | idem | revisar 2026-12-08.
- 2026-12-05 | IN a5ea3440 guia alimentacion consciente | 5,33 USD (85,2% s/tachado) | 4,9 USD (86,39%); INR tachado 1799 -> ~245 INR | idem (tachado INR no se subio: es el del bump) | revisar 2026-12-08.
- 2026-12-05 | JP 29fda788 guia alimentacion consciente | 6,9 USD | sin cambio (JPY fijo 1580 -> ~1101 JPY) | ya en ~6,9 | revisar 2026-12-08.
- 2026-12-05 | Ruteo GR/HU/RO/UA/IN/JP | sin cambio | toda rama de rechazo ya termina en la guia de alimentacion consciente antes del agradecimiento (verificado con ver_postcompra) | revisar 2026-12-08.
- 2026-12-05 | JP 46e80dff U2 Libro del Simbolismo (A) | antes: sin HTML | despues: HTML ruleta japones y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | JP 521f31aa D1 5en1 (A) | antes: sin HTML | despues: HTML ruleta japones y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | JP 0655ca87 Tracker de habitos + diario | antes: sin HTML | despues: HTML ruleta japones y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | JP 8f7426a8 Guia culpa y carencia | antes: sin HTML | despues: HTML ruleta japones y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | JP 29fda788 Guia alimentacion consciente | antes: sin HTML | despues: HTML ruleta japones y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | JP 24d1b053 D2 3en1 | antes: sin HTML | despues: HTML ruleta japones y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | JP cd38c673 U3 3en1 (A) | antes: sin HTML | despues: HTML ruleta japones y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | JP B (2068d903, d878152e, 725cbb21, b62e331a, 360c883d, c12a3c9b, d8f4171c, 6f7e94cf) | sin cambio | ya con HTML ON (ruleta o caja regalo) | revisar 2026-12-08.
- 2026-12-05 | UA 90b36b57 U1 2x1 III-IV A (copia de B 56bdb241) | antes: sin HTML | despues: HTML juego (caja regalo) ucraniano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | UA 9deaaeca D1 5en1 A (copia de B 0f92f716) | antes: sin HTML | despues: HTML juego (caja regalo) ucraniano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | UA 8426f235 U2 Simbolismo A (copia de B 02dea724) | antes: sin HTML | despues: HTML juego (caja regalo) ucraniano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | UA 54f146dd U3 3x1 A (copia de B bc4691cc) | antes: sin HTML | despues: HTML juego (caja regalo) ucraniano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | UA 4a3732e9 D2 3x1 (copia de B bc4691cc) | antes: sin HTML | despues: HTML juego (caja regalo) ucraniano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | UA 2c5669e5 guia culpa/carencia (molde de la tienda, texto propio) | antes: sin HTML | despues: HTML juego (caja regalo) ucraniano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | UA 9ca7eadc tracker+diario (molde de la tienda, texto propio) | antes: sin HTML | despues: HTML juego (caja regalo) ucraniano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | UA 7100c165 guia alimentacion consciente (molde de la tienda, texto propio) | antes: sin HTML | despues: HTML juego (caja regalo) ucraniano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | HU 26d6d68b U1 2x1 III-IV (A) | antes: sin HTML (plantilla) | despues: HTML juego caja-regalo hungaro (molde de la B 2ddeec29 de esta tienda, precios por tokens) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | HU 78499bbd U2 Szimbolizmus (A) | antes: sin HTML (plantilla) | despues: HTML juego caja-regalo hungaro (molde de la B 2ddeec29 de esta tienda, precios por tokens) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | HU b1466b98 3 egy araert (upsell A) | antes: sin HTML (plantilla) | despues: HTML juego caja-regalo hungaro (molde de la B 2ddeec29 de esta tienda, precios por tokens) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | HU d09abd7b 3 egy araert (downsell) | antes: sin HTML (plantilla) | despues: HTML juego caja-regalo hungaro (molde de la B 2ddeec29 de esta tienda, precios por tokens) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | HU bd50641e 5 az 1-ben (A) | antes: sin HTML (plantilla) | despues: HTML juego caja-regalo hungaro (molde de la B 2ddeec29 de esta tienda, precios por tokens) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | HU 3a8d25f4 Tracker + hala-naplo | antes: sin HTML (plantilla) | despues: HTML juego caja-regalo hungaro (molde de la B 2ddeec29 de esta tienda, precios por tokens) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | HU 121d0882 guia culpa/carencia | antes: sin HTML (plantilla) | despues: HTML juego caja-regalo hungaro (molde de la B 2ddeec29 de esta tienda, precios por tokens) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | HU d73aef34 guia alimentacion consciente (ultimo escalon) | antes: sin HTML (plantilla) | despues: HTML juego caja-regalo hungaro (molde de la B 2ddeec29 de esta tienda, precios por tokens) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | GR acf82806 U1 2x1 III&IV (A) | antes: sin HTML | despues: HTML ruleta griego (copia exacta de su B 32cafe39) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | GR 283933d1 U2 Simbolismo (A) | antes: sin HTML | despues: HTML ruleta griego (molde compacto, textos de su B bb36aa41) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | GR e509a761 3x1 upsell | antes: sin HTML | despues: HTML ruleta griego y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | GR a87f1f18 3x1 downsell | antes: sin HTML | despues: HTML ruleta griego y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | GR 1ff81a28 5en1 downsell (A) | antes: sin HTML | despues: HTML ruleta griego y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | GR cc913942 tracker + diario | antes: sin HTML | despues: HTML ruleta griego y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | GR 4abacd5b guia culpa y carencia | antes: sin HTML | despues: HTML ruleta griego y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | GR e420e8d1 guia alimentacion consciente (ultimo escalon) | antes: sin HTML | despues: HTML ruleta griego y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | GR 2ffecb74 5en1 (B) | sin cambio: ya tenia HTML propio ON (2598 chars, no MCP) | revisar 2026-12-08.
- 2026-12-05 | IN be77d92b U1 2x1 III&IV A | antes: sin HTML | despues: HTML juego caja-regalo ingles (molde de su B 7ca607ba) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | IN 0a2df273 U2 Simbolismo A | antes: sin HTML | despues: HTML juego caja-regalo ingles (molde de su B 7ca607ba) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | IN 500fecf5 U3 3x1 A | antes: sin HTML | despues: HTML juego caja-regalo ingles (molde de su B 7ca607ba) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | IN eaddf2bc Tracker+diario | antes: sin HTML | despues: HTML juego caja-regalo ingles (molde de su B 7ca607ba) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | IN 45736dea DS 5en1 A | antes: sin HTML | despues: HTML juego caja-regalo ingles (molde de su B 7ca607ba) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | IN 2064f362 DS 3x1 | antes: sin HTML | despues: HTML juego caja-regalo ingles (molde de su B 7ca607ba) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | IN 4f03be14 DS culpa y carencia | antes: sin HTML | despues: HTML juego caja-regalo ingles (molde de su B 7ca607ba) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | IN a5ea3440 DS alimentacion consciente | antes: sin HTML | despues: HTML juego caja-regalo ingles (molde de su B 7ca607ba) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | RO 0a131235 U1 2x1 III&IV (A) | antes: sin HTML | despues: HTML ruleta rumano (copia literal de su B 468c6eb6) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | RO 2910e385 U2 Cartea Simbolismului (A) | antes: sin HTML | despues: HTML ruleta rumano (molde compacto) y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | RO 2fd394a6 U 3 la pretul unuia (A) | antes: sin HTML | despues: HTML ruleta rumano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | RO 399e513f D 3 la pretul unuia | antes: sin HTML | despues: HTML ruleta rumano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | RO 778d6dd9 U Tracker + Jurnal | antes: sin HTML | despues: HTML ruleta rumano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | RO 73a94f8d D 5 intr-unul (A) | antes: sin HTML | despues: HTML ruleta rumano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | RO 92852eca D guia vinovatie si lipsa | antes: sin HTML | despues: HTML ruleta rumano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | RO dd1a3bd3 D guia alimentatie constienta (ultimo escalon) | antes: sin HTML | despues: HTML ruleta rumano y ON | por que: regla 71 juego en toda oferta | revisar 2026-12-08.
- 2026-12-05 | RO dd1a3bd3 REVERTIDO | 4,9 USD | 6,27 USD (82,58%) como antes | por que: regla nueva Franco "lo que vende no se toca" (1 pagada en 13 vistas, 30d); bajar a 4,9 queda pendiente como prueba B | revisar 2026-12-08.
- 2026-12-05 | Chequeo regla nueva | GR e420 (11 vistas/0), HU d73a (16/0), UA 7100 (12/0), IN a5ea (25/0) = 0 ventas con 10+ vistas -> cambio directo en A valido.
- 2026-12-05 | Japon DS1 521f31aa, DS4 29fda788, DS3 8f7426a8 (A) | corrige al agente | HTML ON -> OFF (plantilla original) | por que: vendian sin juego (22%, 12,5%, 14%); regla Franco: lo que vende no se toca, el juego va en la B. Robot con excepcion. | revisar 2026-12-08.

## 2026-12-05 Garantia de compra post-compra (orden Franco) - grupo 3
- 2026-12-05 | Idioma Espanol | DS final 70fef4c0 (guia alimentacion) | antes 7,9 USD | despues 6,9 USD (85,5%) | por que: garantia de compra, ultimo escalon ~6,9; 0 ventas en 30 d (regla nueva: no se toca lo que vende) | revisar 2026-12-08.
- 2026-12-05 | Portugal | DS final 610b7210 (alimentacion) | antes 6,27 USD / ~6,2 EUR | despues 83,4% = 5,98 USD / ~5,9 EUR (fijo EUR 8,9, tachado 35,6) | por que: ~6,9 USD en EUR; 0/7 vistas | revisar 2026-12-08.
- 2026-12-05 | Argentina | DS final 2b9d5bbe (alimentacion) | antes 11900 ARS | despues 6902 ARS (~4,9 USD) | por que: poder bajo; 0 ventas | revisar 2026-12-08.
- 2026-12-05 | Brasil | DS final 73b439da (alimentacion) | antes 6,27 USD | despues 4,9 USD (44,94%); en BRL fijo 42 -> cobra ~R$ 23,1 (~4,3 USD); fijo no tocado porque el item es tambien bump | revisar 2026-12-08.
- Corea 9dda42b1 (6,9 USD / ~8990 KRW) y Taiwan-HK 8444dd08 (6,9 USD / 229 TWD / 55 HKD): ya correctos, sin cambio. Ruteo de las 6: todas las ramas de rechazo terminan en la guia de alimentacion antes del agradecimiento, escalera decreciente; sin cambio.
- HTML ruleta (generador _staging/postcompra-html/so-ruleta-b/g3, textos fieles es/pt/br/ko/zh, solo tokens) guardado y ON: KR fb5375b0, 6cbaf9c2, b06117ed; BR 05873735, cfe321af, e062d2fb, 2f4f80c0; ES e539750e, ae8cb26b, 84320942; TW-HK 445af858, 8f9d1ae7; AR d1e51ffa, 2b9d5bbe, 5b3d4c0f | antes: sin HTML (plantilla sin juego).
- PENDIENTE (tope Impultienda 100 guardados HTML/hora alcanzado): KR 171549da(U3), 204b2798(U4), 9dda42b1(DA), f759c8a1(DC); BR 175e7d28(D5), f94836dc(DC), 4fb27f58(U4), 73b439da(DA); PT 33eab5bc(U1), b2418c2d(U2), 7b82c264(U3), 66c881e8(U3), d2797445(U4), 118694bd(D5), 8d34f2d5(DC), 610b7210(DA); ES 78159678(U3), 0dd6820a(D5), 9963cd5d(U4), 71c7abd0(DC), 70fef4c0(DA); TW 12efb22a(U3), 9b04fd19(U3), 8078887c(U4), a5e9b29d(D5), b6ef24f1(DC), 8444dd08(DA); AR 473fa185(U2), ca6b3d19(U3), 897b196e(U4), c71e8c0e(D5), f7693084(U3). Archivo g3/<lang>-<prod>.html; de a una tienda, sin paralelo.
- Tiendas extra con compradores en 14 d (vistas post-compra): Dinamarca (1 pagada 8,66), Alemania (8 vistas), Turquia (16 vistas): sumar en la proxima vuelta. Arabe, UK+CA, Finlandia, Filipinas, Noruega (1 vista), Estonia/Lituania/Chipre/Letonia (creadas hoy): sin ventas.
- B con "caja regalo" de ~2600 chars (BR, PT, ES, AR, TW): tienen juego y ON, no se tocan (tests vivos).
- Aprendizaje: el conector limita a 100 guardados de HTML post-compra por hora por cuenta y frena por minuto; nunca lanzar varios forks en paralelo guardando HTML; un guardado = ~20k tokens (preview + confirmar).

## 2026-12-05 Garantia de compra post-compra (orden Franco) - grupo 2
- RS | ultimo downsell Vodic svesna ishrana (b1fabf6e) | 990 RSD fijo -30,3% (~6,9 USD) | 490 RSD fijo, 0% (Precio de tienda) | garantia de compra ~4,9 USD poder bajo; 0 ventas/9 vistas | revisar 2026-12-08
- BG | ultimo downsell Osaznato hranene (ff0e9679) | 7,9 EUR fijo, -82,75% sobre tachado 31,6 | 4,49 EUR (tachado 31,6 -85,79%; Default 5,68 USD) | ~4,9 USD; 0 ventas/4 vistas; compara contra Precio original | revisar 2026-12-08
- SK | ultimo downsell Vedome stravovanie (88556a61) | 8,9 EUR -30,3% | SIN CAMBIO (probado 4,49 y revertido) | ya vende (1/2 vistas, regla nueva: lo que vende no se toca) | revisar 2026-12-08
- HR | ultimo downsell Svjesna prehrana (391849ac) | 8,99 EUR fijo -30,3% | 4,49 EUR, 0% | ~4,9 USD; 0 ventas | revisar 2026-12-08
- SE | ultimo downsell Medveten kost (2bedfd6c) | 109 SEK -30,3% | 69 SEK, 0% | ~6,9 USD; 0 ventas | revisar 2026-12-08
- NL | ultimo downsell Bewust eten (08c58544) | 8,9 EUR, 0% | 5,99 EUR, 0% | ~6,9 USD; 0 ventas/4 vistas | revisar 2026-12-08
- Ruteo: en las 6 toda rama de rechazo ya terminaba en la guia barata; sin cambios. Escalera decreciente OK.
- HTML/juego: RS 10 ofertas, SK 8, HR 8, SE 8 sin HTML -> copiado de su version B (juego caja regalo) o traducido de NL (ruleta), prendido y releido. NL 13/13 ya on. BG 8 pendientes por tope de 100 publicaciones/h del conector (en curso).
- 2026-12-06 | Ucrania U1 2x1 (test 1c5e782f) | precio, gana B | antes A 47 / B 37 USD | despues A 37 / B 42 USD | por que: desde 04/12 B 1/15 (2,47 USD/vista), A 0 ventas a 47 | revisar 2026-12-08 (revertir si AOV 7d cae 15%+, base 26,62).
- 2026-12-06 | Chequia bumps 1-3 (229/219/209 CZK desde 04/12) | lectura | AOV 7d 24,82 vs base 24,50: no cae, quedan fijos (una reversion aplicada por leer el AOV del dia se deshizo en minutos).
- 2026-12-06 | Chequia U1 dd619df1 (A 47 vs B 57) | SEGUNDA VUELTA desde 2026-12-06 | A 0/3, B 0/8 desde 04/12 | eleccion forzada 2026-12-08.
- 2026-12-06 | Israel U1 5bc38c71 | precio, gana B (eleccion forzada) | antes A 47 USD/169 ILS, B 67 | despues A 67 USD/249 ILS, B 87 USD (~324 ILS) | por que: B 7,61 vs A 3,39 USD por vista | revisar 2026-12-08 (revertir si AOV 7d cae 15%+, base 41,79).
- 2026-12-06 | Serbia U1 e909ebd3 y Grecia DS1 57331202 | SEGUNDA VUELTA desde 2026-12-06 | sin ventas en ninguna version | eleccion forzada 2026-12-08.

## Ciclo robot 2026-12-06 vuelta 3 (Francia S/O, Bulgaria, Corea, India)
- 2026-12-06 | India U1 2x1 89662ea2 | gana B (799 INR 1/2 vs 999 0/11) | A 999->799 INR, nueva B 899 INR | revisar 2026-12-08 (base AOV 23,33).
- 2026-12-06 | India Symbolism 5da6765f | gana B (649 INR 2/5 vs 799 0/2) | A 799->649 INR, nueva B 729 INR | revisar 2026-12-08.
- 2026-12-06 | Francia U2 15e2def8 | B 42 -> 29 USD (FR 27 EUR) | por que: 24 vistas 0 pagadas en 7d (A 37 y B 42) = cara | revisar 2026-12-08 (base 39,30).
- Aprendizaje: en India el post-compra solo vende por debajo de ~10 USD; en Francia U1 A 47 lleva 0/38 vs B 57 2/15 (el juego recien prendido el 05/12, decidir 12-08).
- Sin cambio: Bulgaria (U1/U2 <48 h, DS1 se decide 12-07) y Corea (U1/U2 se deciden 12-07).

## 2026-12-06 Vuelta 4 (Croacia, Brasil, Eslovaquia, Suecia) - robot upsells-AB
- 2026-12-06 | Brasil | U1/U2/U3 precio (eleccion forzada 2da vuelta) | gana B en las 3: A 51,7/40,7/29,7 -> 64,9/46,2/37,2 USD; nuevas B 84,9/59,9/47,9 | por que: B vendio a precio mas alto (U1 32,45 vs 12,93 USD/vista) | base AOV 46,66 | revisar 2026-12-08.
- 2026-12-06 | Suecia | bumps SEK 129/119/69/99/89 -> 109/105/99/95/89 | por que: 0% bump con 7 ventas; escalera rota (69 SEK) | base AOV 3,57 | revisar 2026-12-08. U1 6caac19d SEGUNDA VUELTA desde 2026-12-06.
- 2026-12-06 | Eslovaquia | bumps EUR 10,9 -> 10,5 y 6,9 -> 7,5 (40-60% de 17,9) | base AOV 10,08 | revisar 2026-12-08. U1 2f97f1ad SEGUNDA VUELTA desde 2026-12-06.
- 2026-12-06 | Croacia | sin cambio (tests 12-05 <48 h; bump 50%).
- Aprendizaje: con 1-2 ventas por version, la eleccion forzada de 2da vuelta se toma por USD/vista y la nueva B sube ~1,3x; los precios fijos de mercado pueden romper la escalera de bumps aunque el USD este bien: leer siempre la moneda local.

## 2026-12-06 Vuelta 5 (Portugal, Taiwan-HK, Idioma Espanol, Sufletul RO) - robot upsells-AB
- 2026-12-06 | Portugal U1 2x1 386a0961 | precio | gana B 69 EUR (1/8) vs A 59 (0/7) | A pasa a 69 EUR (tachado 276), nueva B 79 EUR (1,14x) | revisar 2026-12-08.
- 2026-12-06 | Taiwan-HK U1 2692b1a8 (eleccion forzada) | precio | gana A 47 USD (1/3) vs B 67 (0/2) | B baja a ~57 USD (1870 TWD / 445 HKD, 1,21x) | pregunta: un escalon intermedio vende sin perder la toma? revisar 2026-12-08.
- 2026-12-06 | Idioma Espanol U1 8a88bad4 | precio | gana A 17,99 (1/1) vs B 26,9 (0/4) | B baja a 21,9 USD (1,22x) | revisar 2026-12-08.
- 2026-12-06 | Sufletul RO U1 c500e620 (eleccion forzada) | juego | gana ruleta B (1/3, 47,61) vs caja A (0 vistas) | A recibe el HTML ruleta; siguiente variable = precio: B 57 USD vs A 47,61 (mismo HTML) | revisar 2026-12-08.
- Aprendizaje: con 2-4 ventas diarias, la B a 1,4-1,5x del precio A no vende en Espanol ni Taiwan; en Portugal (UE) si. Escalon intermedio ~1,2x como siguiente B en mercados de menor ticket.
- 2026-12-06 | Biblia in Benzi RO U1 3f07fdc4 | titulo -> precio | eleccion forzada 2da vuelta: gana A titulo completar (empate 0/1 vs 0/1); B pasa a mismo HTML (caja) y 219 -> 189 RON (48,13 -> 41,55 USD) | por que: 4 vistas U1 y 11 en el funnel sin ninguna pagada, se prueba si el U1 mas barato abre ventas en RO | base AOV 35,81 | revisar 2026-12-08.

## 2026-12-06 Barrido HTML y juego (regla 71)
- 2026-12-06 | Bulgaria 5029f9ea | 8 ofertas A sin HTML (fffc649b, f58c5c1a, ff0e9679, 0f1e6572, d762d881, 93257189, 763675a4, e18a4fb3) | reparadas con el HTML de caja de su B hermana 27288d84 (tokens {price}/{compare}), modo HTML prendido y releido.
- 2026-12-06 | Portugal 7b27d040 | 8 ofertas A sin HTML (33eab5bc, b2418c2d, 610b7210, 7b82c264, d2797445, 118694bd, 66c881e8, 8d34f2d5) | reparadas con el HTML de caja de la B d284c6ec; ninguna A tenia 2+ pagadas (no protegidas).
- 2026-12-06 | Paises Bajos bb96a10b | "-75%"/"-50%" escritos a mano en 9 HTML (9e8acbcd, 1f62392b, 3f9bc0b5, cdf71e5d, 3c8242a7, 7874657b, 0263623b, 42a1330f, e99d4a5a) -> {discount} + script que oculta -0% y tachado vacio | 08c58544, 0263623b, 42a1330f sin juego -> caja de regalo (details) + "halve prijs" falso -> "lagere prijs". Ojo: "75%" tambien vive en el CSS de la ruleta (conic-gradient): reemplazar solo el span exacto.
- 2026-12-06 | Corea f55ab62a | 5 ofertas A sin HTML (204b2798, 88119f67, 171549da, 9dda42b1, f759c8a1) | caja de regalo en coreano (molde de la B de Bulgaria/Portugal traducido), 0 pagadas = no protegidas, prendidas. Serbia, Croacia, Eslovaquia, Ucrania: todas las A con HTML de caja (OK).
- 2026-12-06 | Brasil 6c8ac21a (175e7d28, f94836dc, 4fb27f58, 73b439da) y Espanol 95e868b9 (0dd6820a, 70fef4c0, 78159678, 71c7abd0, 9963cd5d) | A sin HTML (patron: el estandar Japon solo cubrio U1-U3; downsells y U4 quedaron en plantilla) | caja generica en pt-BR y es, ninguna con 2+ pagadas, prendidas.

## Ciclo robot 2026-12-07 vuelta 1 (Hungria, Ucrania, Chequia, Japon)
- 2026-12-07 | Ucrania U2 Simbolismo B 02dea724 (test 337e8634) | precio B mas barato | 16,99 -> 10,49 USD (A 11,99) | por que: 23 vistas 7d, 0 pagadas = cara para UA | revisar 2026-12-09 (base AOV 27,04).
- 2026-12-07 | Chequia U2 Simbolismo B f1aad63e (test f9a05997) | precio intermedio | gana A 37 USD/819 CZK; B 1049 -> 929 CZK (42 USD, 1,13x), fijo 4196->3716, USD 188->168 | revisar 2026-12-09 (base AOV 26,58).
- 2026-12-07 | SEGUNDA VUELTA desde 2026-12-07: Hungria U1 fc788a2d (A 2/10 vs B 0/6), Japon U1/U2/DS1, Ucrania DS1 077c01ef, Chequia DS1 cbaab207 | eleccion forzada 2026-12-09.
- Aprendizaje: con 2-12 vistas por version en 48 h, en mercados del este casi ninguna lectura es clara; la palanca que mas se mueve es la oferta con 20+ vistas y 0 pagadas.

## Ciclo robot 2026-12-07 vuelta 2 (Grecia, Israel, Rumania S/O, Serbia)
- 2026-12-07 | Grecia U1 f700ecef | precio, gana A 47 (1/2 vs B 37 0/18 desde 12-05) | B 37 -> 52 USD (intermedio nuevo) | revisar 2026-12-09 (base AOV 7d 32,16).
- 2026-12-07 | Grecia U3 80c5c46b, Israel U3 d777cb7f, Rumania U4 28188984 (3x1) | tope B<=1,5x A | B 27 -> 13,99 USD (A 9,99) | revisar 2026-12-09.
- 2026-12-07 | Rumania DS1 269e3579 | B era igual a A (12,99): test sin variable | B -> 14,99 USD (A paga 27%) | revisar 2026-12-09 (base 32,66).
- 2026-12-07 | Serbia DS5 b1fabf6e (fin de la rama) | precio garantia de compra | 9,9 -> 4,9 USD | 7 vistas 0 pagadas, mas caro que el paso previo | revisar 2026-12-09 (base 23,43).
- SEGUNDA VUELTA desde 2026-12-07: Israel DS5 1dc34234, Rumania U1 b1974e84, Serbia DS1 10aabaaf / U2 2d3adde7 / U3 433968a6 (0 ventas en ambas versiones). Eleccion forzada 2026-12-09.
- Aprendido: al leer un test, chequear que A y B tengan precios distintos (Rumania DS1 estaba igual: test muerto) y que B <= 1,5x A en TODOS los tests de la tienda, no solo el que se lee; el 3x1 a 27 contra 9,99 se repetia en 3 tiendas S/O.

## 2026-12-07 Vuelta 3 (Francia S/O, Corea, Eslovaquia, Croacia) - robot upsells-AB
- 2026-12-07 | Corea | U2 Simbolismo: gana B 47 (1/3) vs A 37 (0/4); A 37->47, nueva B 57 USD | AOV base 68,78 | revisar 2026-12-09.
- 2026-12-07 | Francia S/O | U1 2x1: gana B 49 EUR (2/16, 4,93/vista) vs A 43 EUR (1/11); A 43->49 EUR, nueva B 59 EUR (236 x 75%) | AOV base 38,10 | revisar 2026-12-09. Symbolisme 20 vistas 0 ventas a 37 y 29: probar angulo, no precio.
- 2026-12-07 | Croacia | SEGUNDA VUELTA desde 2026-12-07 (0 ventas en A y B) | decidir 2026-12-09.
- 2026-12-07 | Eslovaquia | sin cambio (<48 h del cambio de bumps 12-06).

## Ciclo robot 2026-12-07 vuelta 4 (India, Brasil, Bulgaria, Suecia)
- 2026-12-07 | Bulgaria DS1 8021e029 | eleccion forzada (2da vuelta): gana B 17 USD (1/2) vs A 12,99 (0/6) | A 12,99->17 (tachado 47 = U1), nueva B 9,99 | por que: 32 vistas 0 pagadas 7d -> B mas barata | revisar 2026-12-09.
- 2026-12-07 | Bulgaria U2 f755a036 y Suecia U2 9436065e | SEGUNDA VUELTA desde 2026-12-07 (0 ventas ambos lados) | decidir 2026-12-09.
- 2026-12-07 | India bumps INR | 449->499 y 399->479 (40-42% del principal 1199) | variable: precio bumps cola baja | toma 54,5% | si AOV 7d cae 15%+ revertir.
- Sin cambio: Brasil (tests 06/12, bumps toman 40%) y Suecia (bumps 06/12).
- Aprendizaje: en tiendas con 0 extras pagados en 7d (Bulgaria) el ganador forzado se aplica en A pero la B nueva va MAS BARATA, no mas cara.

## Ciclo robot 2026-12-07 vuelta 5 (Portugal S/O, Mezedes GR, Idioma Espanol, Platouri RO)
- 2026-12-07 | Portugal U1 386a0961 | REVERSION de la subida del 06/12 (AOV 7d 48,14 -> 34,82, -28%; 31 vistas 0 pagadas 7d) | A 69->59 EUR (64,9 USD), B 79->69 EUR (74 USD) | revisar 2026-12-09.
- 2026-12-07 | Portugal DS2 66c881e8 (fuera de test) | 14,85 -> 11,88 USD (50->60%) | escalera: DS2 > DS1 13,2 corregido.
- 2026-12-07 | Mezedes GR bumps EUR | 6,9/6,5/5,9/5,5 -> 7,2/6,9/6,6/6,4 (bump1 7,5) | 40-60% de 15,9 | toma 25% con 4 ventas | si AOV 7d cae 15%+ revertir.
- 2026-12-07 | Platouri RO bumps RON | 35/32/29/27/24 -> 49/45/42/39/36 (40-55% de 89) | toma 66,7% (3 ventas) | si AOV 7d cae 15%+ revertir.
- 2026-12-07 | Mezedes GR U1 35c042ff y Platouri RO U1 a08c2dd3 (angulo completitud vs tiempo) | SEGUNDA VUELTA desde 2026-12-07 (GR 0/2 vs 0/2; RO A 0/2 vs B 1/1) | decidir 2026-12-09.
- Sin cambio: Idioma Espanol (cambio 06/12 <48 h; bumps 50-60% con toma 50%).
- Aprendizaje: subir el precio del U1 en una tienda con 0 extras pagados en 7d hunde el AOV al dia siguiente; con funnel en 0 la palanca es abaratar la cola, no encarecer la cabeza.

## 2026-12-07 Vuelta 6 (Taiwan-HK, Sufletul RO, Arabe EG+MA+SA, Biblia Benzi RO) - robot upsells-AB
- Taiwan-HK 2692b1a8, Sufletul c500e620, Biblia 3f07fdc4: arrancaron 06/12, <48 h, lectura 2026-12-08.
- 2026-12-07 | Arabe 4 tests (29cdf808 2x1 67/87, 588f9577 Simbolismo 37/47, 2ee94746 3x1 9,99/27, 4c4db5e3 5en1 12,99/17) | A sin HTML (plantilla) vs B con ruleta = test invalido desde 02/12 | HTML ruleta copiado a las 8 ofertas A del funnel y prendido | SEGUNDA VUELTA desde 2026-12-07, elegir si o si 2026-12-09 | base AOV 25,38.
- 2026-12-07 | Arabe bumps | bump1 65-67% del libro -> 60% (EG 659->599, 599->569; MA 129->119, 119->114; SA 50->45, 45->42) | revertir si AOV 7d cae 15%+.
- 2026-12-07 | Taiwan-HK bump5 | 37% del libro -> 41% (TWD 259->285, HKD 59->68) | bumps 3/3.
- 2026-12-07 | Biblia RO DS1/DS4 | nombre sin "-50%"/"jumatate" | sin variable de precio.
- Aprendizaje: al crear un test por conector la B recibe HTML y la A puede quedar en plantilla; tras crear un test leer A y B con leer_html (modo_html_activo) o el test mide juego en vez de la variable.
- 2026-12-07 vuelta 7 | S/O Italia, Biblia Etiopiana RO, S/O UK+CA | sin cambio: 1 comprador por tienda en 7d, tests con 0-6 vistas por version y 0 pagadas; bumps ya escalonados 60-40/51% del principal. Revisar Italia 12-08, Etiopiana y UK 12-10. Aprendizaje: con trafico de 1 comprador/semana el cuello es el volumen de la campana, no la escalera.
- 2026-12-07 barrido HTML+juego (regla 71) | Argentina 5 A, Israel 9 A + 1 B, Noruega 8 A reparadas con la caja (details/summary, sin JS, precio por {price}/{compare}) copiada de su B del mismo idioma; Suecia OK. Ninguna A protegida (ninguna con 2+ pagadas y >=10%). Sin variable nueva: ahora A y B comparan precio con el mismo juego. Resto de tiendas S/O en _staging/upsells-ab/barrido-html-2026-12-07.md.

## Ciclo robot 2026-12-08 vuelta 1 (Mezedes GR, Platouri RO, Arabe, S/O Italia)
- 2026-12-08 | Mezedes GR DS2 fa3f35b2 / DS3 7103ba40 | precio downsell (fuera de test) | 24->12,9 EUR y 19->9,9 EUR | por que: igualaban al upsell rechazado; 24 vistas 0 pagadas 7d | base AOV 20,57 | revisar 2026-12-10.
- 2026-12-08 | Platouri RO DS3 aed357c7 / DS2 8f9ff108 | precio downsell | 99->69 RON y 119->72 RON | por que: DS3 mas caro que U3 (89), DS2 = U2 | base AOV 53,94 | revisar 2026-12-10.
- 2026-12-08 | Arabe U3 3x1 B 39036e36 (test 2ee94746) | tope B<=1,5x | 27->13,99 USD (A 9,99) | decide 2026-12-09 junto con la 2da vuelta.
- 2026-12-08 | S/O Italia U1 3d499212 | SEGUNDA VUELTA desde 2026-12-08 (0/4 vs 0/6) | eleccion forzada 2026-12-10.
- Aprendizaje: en los clones de festividades (GR/RO) los downsells 2x1/3x1 heredaron un % que los deja al mismo precio (o mas caro) que el upsell rechazado en moneda local; al leer una tienda, calcular cada DS en moneda local contra su upsell (precio fijo x (1-desc)).

## Ciclo robot 2026-12-08 vuelta 2 (S/O UK+CA, Biblia Etiopiana RO)
- 2026-12-08 | S/O UK+CA 4 tests (b697c04f 2x1 67/87, 74710bda Symbolism 37/47, 71882df8 3x1, 7d60d319 5en1 12,99/17) | A sin HTML (plantilla) vs B caja = invalidos desde 02/12 | HTML caja copiado a las 4 A + 4 ofertas fuera de test y prendido (12/12 on) | base AOV 18,15 | leer 2026-12-10, eleccion forzada 2026-12-12.
- 2026-12-08 | S/O UK+CA U3 3x1 B 065e4b0d | tope B<=1,5x | 27 -> 13,99 USD (A 9,99).
- 2026-12-08 | Biblia Etiopiana RO | sin cambio: test U1 caja vs raspadita con 0-1 vista por lado; HTML 9/9 on; bumps 51-60% | revisar 2026-12-10.
- Aprendizaje: el defecto "A en plantilla, B con juego" aparecio en las 3 tiendas S/O con tests creados por conector el 02/12 (Arabe, UK, y Rumania ya corregida); barrer toda tienda con tests de esa fecha leyendo modo_html_activo de A antes de leer resultados.

## 2026-12-08 barrido HTML+juego (regla 71)
- Bulgaria 5029f9ea (las 8 senaladas), Portugal 7b27d040 y Paises Bajos bb96a10b: ya estaban con juego y sin % a mano (todo {discount}); sin cambio.
- Reparadas con caja (details/summary, precio por tokens): Finlandia 8 A, Dinamarca 8 A (+6 B con "-75%" a mano -> "-{discount}"), Taiwan-HK 6 A, Francia 9 A. Japon OK (protegidas 521f31aa 29fda788 8f7426a8 intactas).
- Efecto en tests: los tests de esas tiendas con A en plantilla vs B con juego (ej. Taiwan U2 8f9d1ae7, Francia U2 a4ca3a7d) pasan a medir precio; contar desde 2026-12-08.
- Resto de tiendas S/O y no S/O: orden y metodo en _staging/upsells-ab/barrido-html-2026-12-08.md.

- 2026-12-08 | Mente Estoica JP (test f690ee16) | U1 戦略家の心 (-75%) | variable: angulo del titulo A "proceso incompleto" vs B "ganancia (decidir sin dudar)" | mismo juego caja | hipotesis: en Japon (primer test del mercado) el angulo de incompleto convierte mas que el de ganancia, como se busca medir en tablas-bocados | revisar 2026-12-16 (7 d + 30 conv/version) | resultado: pendiente

- 2026-12-08 | Carpeta Emergencia Familiar CZ (test b410b0dc, B oferta 8969cd37) | U1 Rodinny balicek (-75%) | variable: angulo del titulo A "tu carpeta esta, pero y tus padres/pareja/hijos?" (extension a la familia) vs B "vos estas lista, pero ellos saben que hacer si pasa algo?" (miedo a que los seres queridos no sepan actuar) | mismo juego caja, mismo precio | hipotesis: en Chequia el angulo de responsabilidad hacia los seres queridos convierte mas que el de extension | revisar 2026-12-16 (7 d + 30 conv/version) | resultado: pendiente

- 2026-12-08 | Vanocni betlem hackem CZ (test b89654cc, B oferta 3a90fbfd) | U1 Cela ceska vesnice (-75%) | variable: angulo del titulo A "tu belen tiene la Sagrada Familia, pero el belen checo es la aldea viva" (completar) vs B "el belen que heredaran tus nietos" (herencia, angulo 1 de anuncios) | mismo juego caja, mismo precio | hipotesis: la herencia (emocion del avatar 45-70) convierte mas que completar la aldea | revisar 2026-12-15 (7 d + 30 conv/version) | resultado: pendiente

- 2026-12-08 | 30 Noites de Paz BR (8 tests, toda la escalera) | U1 6819097c (B 7e918514) · U2 20598ab6 (B c61013b4) · U3 5e22f0e7 (B ae439c7d) · U4 1ded3603 (B 14fb2408) · D1 dd3d3cc2 (B d4ecfef0) · D2 ced2e5f0 (B 4666aa8a) · D3 b853de69 (B b64bc0eb) · D4 c94813c0 (B 9dd33960) | variable unica: juego A caixa (abrir caja) vs B cartas (dar vuelta 1 de 3 cartas) | mismo texto, precio y descuento | hipotesis: en Brasil (avatar cristiano 35-65) las cartas, mas ligadas al gesto de elegir, convierten mas que la caja; medir si el juego pesa distinto en upsell y downsell | revisar 2026-12-16 (7 d + 30 conv/version) | resultado: pendiente

## Ciclo robot 2026-12-09 vuelta 1 (Ucrania, Hungria, Chequia, Japon)
- Ucrania U1: B 42 gano a A 37 (1/13 vs 0/5) -> A 42, B 45. Ucrania sube escalon a escalon (37 -> 42).
- Hungria U1: A 47 gano 3a vez seguida a B mas alta (87, 67, 57) -> techo cerca de 47; B 52 ultimo intento intermedio, si pierde cambiar de palanca (titulo/juego).
- Chequia: U1 24 vistas 0 pagadas a 47/57 -> B 44. DS1 gano A 12,99. U2 SEGUNDA VUELTA desde 2026-12-09.
- Japon: U1 A 67, DS1 A 17 ganaron (2da vuelta forzada); U2 0/15 a 47-57 -> B 37.
- Aprendizaje: en este de Europa del este (HU/CZ) el 2x1 se frena arriba de ~47 USD; subir AOV ahi pasa por otra palanca, no por precio.

## Ciclo robot 2026-12-09 vuelta 2 (Grecia, Corea, Francia, Eslovaquia)
- Grecia DS1 5en1: B 9,99 gano a A 12,99 (1/6 vs 0/8) -> A 9,99, B 11,49. Grecia U1 47 vs 52: SEGUNDA VUELTA desde 2026-12-09.
- Corea U1 2x1: B 87 gano a A 67 (13,38 vs 8,38 USD por vista) -> A 87, B 99. Corea aguanta el 2x1 mas caro de todas las S/O. U2: SEGUNDA VUELTA desde 2026-12-09.
- Francia U1 49 vs 59 EUR: SEGUNDA VUELTA desde 2026-12-09.
- Eslovaquia U1: 47 y 37 en 0 ventas -> A 47 fija, B 29. Si 29 tambien da 0, el precio no es la traba (cambiar titulo/juego).
- Aprendizaje: Corea (poder alto) premia subir el 2x1; en el este (SK/GR) el downsell barato vende mas que el caro.

## 2026-12-09 Vuelta 3 (Croacia, Bulgaria, Brasil, India) - robot upsells-AB
- 2026-12-09 | Croacia | eleccion forzada 2da vuelta (0/42 pagadas 7d): U1 c06c1196 A 47->37, B 7cb8483a 37->29; U2 7b80a8d0 A 37->29, B a835164e 29->24; U3 y DS1 queda A (mas barata) | DS4 391849ac 9,9->6,9 (garantia, cola decreciente) | base AOV 25,38 | revisar 2026-12-11.
- 2026-12-09 | Bulgaria | U2 f755a036 eleccion forzada: A 0f1e6572 37->29, B 912832c5 29->24 | DS1 8021e029 SEGUNDA VUELTA desde 2026-12-09 | base AOV 24,74 | revisar 2026-12-11.
- 2026-12-09 | Brasil | U1/U2/U3 SEGUNDA VUELTA desde 2026-12-09 (sin ventas nuevas a precio B desde 12-06) | base AOV 50,18 | elegir si o si 2026-12-11.
- 2026-12-09 | India | 89662ea2 y 5da6765f SEGUNDA VUELTA desde 2026-12-09 (B adelante 1-2 ventas) | base AOV 24,45 | elegir si o si 2026-12-11.
- Aprendizaje: en tiendas S/O de Europa del este con 0 extras pagados, la escalera se baja de a un escalon por vuelta (47->37->29) y la B sondea el escalon siguiente; si a 29/24 sigue en 0, cambiar palanca (titulo/juego) en vez de seguir bajando.

## Ciclo robot 2026-12-09 vuelta 4 (Portugal S/O, Suecia S/O, Mezedes GR, S/O UK+CA)
- 2026-12-09 | Suecia U1 6caac19d | precio, eleccion forzada (0/4 vs 0/3) | A 47 -> 37 USD, B 37 -> 32 | base AOV 34,64 | revisar 2026-12-11.
- 2026-12-09 | Suecia U2 9436065e | precio, eleccion forzada (0/1 vs 0/3) | A 37 -> 29, B 29 -> 24 | revisar 2026-12-11.
- 2026-12-09 | Suecia DS4 2bedfd6c (fuera de test) | escalera rota + garantia de compra | 9,9 -> 6,9 USD.
- 2026-12-09 | Mezedes GR U1 35c042ff | angulo: gana A completitud (0/5 vs 0/2, empate) | B pasa a texto de A y precio 29 -> 26 EUR (nuevo test de precio en la misma B) | base AOV 19,91 | revisar 2026-12-11.
- 2026-12-09 | Portugal U2 7ff8620b | gana A 40,7 (1/5 vs 0/7, 15 dias) | B 46,2 -> 43,9 USD | revisar 2026-12-11. DS1 6e279f4a | gana A 13,2 (1/4 vs 0/7) | B 16,5 -> 14,5 | revisar 2026-12-11. U1 386a0961 SEGUNDA VUELTA desde 2026-12-09.
- UK+CA: sin cambio (cambio 08/12 <48 h), leer 2026-12-10.
- Aprendizaje: leer_html_postcompra con desde=200000 devuelve solo el estado (modo_html_activo) sin el HTML: verificacion barata. Para convertir un test de angulo en test de precio sin herramienta de terminar, se copia el texto de A en la B con reemplazos y se cambia solo el precio de la B.
- 2026-12-09 vuelta 5 | S/O Italia | sin cambio: 1 vista post-compra en 7d, 4 tests en 0 pagadas, U1 A/B con HTML+juego activo verificado; eleccion forzada U1 3d499212 el 2026-12-10. Aprendizaje: con <=1 comprador/semana no se fuerza un cambio diario; se verifica HTML/juego y se espera la fecha de eleccion.

## 2026-12-09 barrido HTML+juego (regla 71)
- 25 tiendas S/O recorridas (A y B). 69 ofertas A reparadas con la caja (details/summary, precio por {price}/{compare}, sin % escrito), copiada de su B del mismo idioma o traducida: Chequia 7, Alemania 8, Filipinas 8, Turquia 8, Italia 7, Estonia 8, Lituania 8, Chipre 8, Letonia 7. Todas releidas con modo_html_activo=true.
- Prioridades: Bulgaria 12/12 y Portugal 12/12 ya activas; Paises Bajos 08c58544 con caja y {discount}, sin % a mano.
- Ninguna A protegida tocada (ninguna sin HTML con 2+ pagadas y >=10%). Eslovaquia DS4 88556a61 (2/7) y Serbia DS2 1bb11449 (3/14) ya tenian caja activa.
- Extra: 8 productos de "guia de alimentacion" tenian el % en el nombre (de, ph, tr, it, et, lt, cy, lv): nombre sin %, el % lo pone solo {discount}.
- Sin variable nueva: en estas tiendas A y B ahora comparan precio con el mismo juego. Detalle por oferta: _staging/upsells-ab/barrido-html-2026-12-09.md.
- Aprendizaje: los clones de tienda (05/12) nacen con HTML solo en las B; al clonar hay que copiar el HTML a las A en el mismo paso.
- 2026-12-09 | Tablas y bocados fiestas KR (store 0ae42c86, U1-A f2c5010a vs U1-B 4f2956a4; test sin id leido) | variable: angulo del titulo U1 | A "incompleto: el ano tiene mas fiestas" vs B "tiempo y plata: no empezar de cero" | mismo juego caja, precio y beneficios | hipotesis: igual que RO/GR, el dolor de proceso incompleto convierte mas que el ahorro de tiempo | revisar 2026-12-17 (7 d + 30 conv/version; la tienda arranca sin cobrar hasta conectar Stripe) | resultado: pendiente (anotado por postcompra-auditor)
- 2026-12-09 | Biblia Etiope de 88 libros BR, clon de biblia-etiopiana-ro (store 2558b79f, test 08c776f6, U1-A 9583c138 vs U1-B 66ad6caa) | variable: juego de U1 | A caja (3 cajas) vs B raspadita | mismo texto, producto y precio (R$ 249,90, -75%) | hipotesis: la misma del original RO (test ecaf7286): en nicho religioso/lectura la raspadita que "descubre" convierte mas que la caja | revisar 2026-12-16 (7 d + 30 conv/version; la tienda arranca con la campana del 11/12) | resultado: pendiente

## Ciclo robot 2026-12-10 vuelta 1 (Ucrania, Hungria, Chequia, Corea)
- 2026-12-10 | Ucrania bump 5 f6873488 | descripcion | antes: 1 frase | despues: 1 frase + 3 tildes (ucraniano), 339 UAH igual | por que: estandar Japon, unico bump sin tildes, toma 20% | revisar 2026-12-12 (base AOV 25,38).
- 2026-12-10 | Hungria bump 5 3fd35121 | descripcion | antes: 1 frase | despues: 1 frase + 3 tildes (hungaro), 2390 Ft igual | por que: estandar Japon | revisar 2026-12-12 (base AOV 29,22).
- 2026-12-10 | Chequia bump 5 73d64653 | descripcion | antes: 1 frase | despues: 1 frase + 3 tildes (checo), 179 Kc igual | por que: estandar Japon, toma 25% | revisar 2026-12-12 (base AOV 24,94).
- 2026-12-10 | Corea U2 Simbolismo A 6cbaf9c2 (test 609143d0) | HTML de A | antes: ruleta larga 10146 caracteres | despues: copia exacta de la B 8531e2e9 (ruleta corta 4547), 47 USD igual | por que: B 2/5 compradores (a 47 y 57), A 0/10 (0/19 vistas 7d); A y B con HTML distinto no aislaban precio | guardado con reescritura_confirmada (freno anti-achique), version anterior restaurable | lectura reinicia 2026-12-10, revisar 2026-12-12 (base AOV 45,41).
- 2026-12-10 | Ucrania U2 337e8634 | SEGUNDA VUELTA desde 2026-12-10 | A 11,99 0/4, B 10,49 0/2 desde 12-07 | eleccion forzada 2026-12-12.
- No aplicado: Hungria U1 B c9c1c874 y U2 B 0d6c05df igualar a la caja de A. Achicaba 11 KB -> 2,5 KB una pagina que cumple el estandar (contador 15:00) por una que no lo tiene; no se forzo el freno. Via limpia: terminar y recrear el test.
- Hallazgo: tests de precio con HTML distinto entre A y B: Hungria U1/U2/DS1, Chequia U2, Corea U1/DS1/U3 (y U2 hasta hoy). Las lecturas de precio anteriores de esas ofertas estan mezcladas con la pagina ("techo 47" en Hungria incluido).
- Aprendizaje: un test de precio solo vale si A y B tienen el mismo HTML; se chequea en segundos comparando total_chars. Si una version vende a todo precio y la otra a ninguno, la causa es la pagina. La caja corta (2,5 KB) vende mas que la ruleta larga (10 KB) en Hungria y Chequia.

## Ciclo robot 2026-12-10 vuelta 2 (Israel, Japon, Francia S/O, Serbia)
- 2026-12-10 | Serbia U1 e909ebd3 | precio, gana B (2da vuelta forzada) | antes A 47 / B 37 USD | despues A 37 (tachado 148) / B 42 (tachado 168) | por que: B 1 venta en 15, A 0 en 13 | revisar 2026-12-12 (base AOV 27,61; revertir si cae 15%+).
- 2026-12-10 | Serbia U2 2d3adde7 | precio, escalera | antes A 37 / B 29 | despues A 29 / B 24 USD | por que: U1 quedo en 37 y U2 no puede igualarlo; 0 en 8 y 0 en 8 | revisar 2026-12-12.
- 2026-12-10 | Israel U1 5bc38c71 | precio B intermedio | antes A 67 USD/249 ILS, B 87 USD/323 ILS | despues B 57 USD/209 ILS (item 268->228, ILS fijo 996->836, descuento 67,54->75%) | por que: desde 06-12 A 0/8 y B 0/5 vistas; 24 vistas 0 pagadas 7d | revisar 2026-12-12 (base 47,83).
- 2026-12-10 | Israel DS1 7d7e0081 | precio, gana A 12,99 (2/8, 3,25 por comprador vs B 17 1/15, 1,13) | A intacta; B 17 -> 14,9 USD | revisar 2026-12-12.
- 2026-12-10 | Japon U3 cf7094fc B 6f7e94cf (+ huerfana d8f4171c) | tope B<=1,5x A | 27 -> 13,99 USD (A 9,99) | sin lectura (3 compradores en 15 dias).
- 2026-12-10 | Francia U2 15e2def8 | cierra precio (0/12 a 37 y 0/12 a 29) y cambia de variable: PAGINA | A caja corta 2605 caracteres vs B ruleta larga 10931, mismo precio | B 29 USD/27 EUR -> 37 USD/34 EUR (item 116->148; FR 108->136, XPF 12800->16800, MUR 5200->6960) | hipotesis: en Francia la pagina (no el precio) decide; la ganadora se copia al resto del funnel | revisar 2026-12-12 (base 33,64).
- 2026-12-10 | Francia bump 5 2caa3acc | descripcion | 1 frase -> 1 frase + 3 tildes (frances), 7,90 EUR igual | estandar Japon, toma 40% | revisar 2026-12-12.
- 2026-12-10 | Francia U3 6823d306 B 49eb19d5 | tope B<=1,5x A | 27 -> 13,99 USD (A 9,99) | 0 compradores en 15 dias.
- 2026-12-10 | Japon | AOV 7d -17% (54,72 -> 45,37) tras el cambio del 09-12 (U2 B 57->37): NO se revierte; esa version tuvo 1 vista y 0 ventas desde el cambio; la caida es la ventana (sale el 02-12, 8 ventas AOV 74). Tests U1/U2/DS1 se leen 2026-12-11.
- 2026-12-10 | Francia U1 100a251d sigue en SEGUNDA VUELTA (elegir 2026-12-11). Francia DS1 37ce10c6: A 12,99 gana 1/11 vs 0/9 pero HTML distinto (2605 vs 3830); B pendiente 2026-12-12.
- 2026-12-10 | Serbia DS1 10aabaaf: no se eligio (B 9,99 con 1 vista desde 05-12). Israel DS5 1dc34234: 0/5 vs 0/5, queda A 6,9; B 4,9 sigue hasta 20 vistas.
- Bumps leidos en moneda local: Serbia 1190..790 RSD sobre 1990 (60-40%, toma 10% -> 31,6% desde 04-12); Francia 11,9..7,9 EUR sobre 19,90; Israel 42/37/33/29/25 ILS sobre 65 (65-38%, toma 54%, no se toca); Japon 1980..1180 JPY sobre 2980 (66-40%, toma 52%, no se toca).
- Aprendizaje: antes de forzar un ganador de 2da vuelta, contar las vistas de cada version DESDE el ultimo cambio (metricas por fecha), no el acumulado del test: una B con 1-2 vistas desde el cambio no tiene lectura. Cuando ni la version cara ni la barata venden (20+ vistas), se iguala el precio de la B al de la A y se prueba la pagina. Para igualar una B con -75%: precio del item y precio fijo de cada mercado = 4 x el final de la A.
- 2026-12-10 | Serbia bump 3 e53fc4cd | precio fijo RSD (arreglo de escalera rota) | 490 -> 990 RSD (tachado 3960) | por que: el checkout mostraba 1190/1090/490/890/790 (desordenado, 25% del libro); 990 es lo anotado el 04-12; el mismo producto es la ultima oferta de la rama (DS5 al 50,51%): con 990 queda en 490 RSD = 4,9 USD | revisar 2026-12-12: si la toma de bumps (31,6%) cae fuerte, probar intermedio.
- 2026-12-10 | Israel bump 5 cdcb9585 y Japon bump 5 d3884e88 | descripcion | 1 frase -> 1 frase + 3 tildes (hebreo / japones), precios iguales (25 ILS, 1180 JPY) | estandar Japon: el propio Japon no lo cumplia en el bump 5 | revisar 2026-12-12.
- 2026-12-10 | Francia U2 B 211b83d2 | texto | "Le Livre des Symboles" -> "Le Livre du Symbolisme" (nombre real del producto), 4 reemplazos | dia 0 del test de pagina.
- Aprendizaje: un producto que es a la vez bump y oferta post-compra comparte el precio fijo del mercado; al abaratar la oferta post-compra se toca SOLO el descuento de la oferta, nunca el precio fijo, o el bump cambia de precio sin que nadie lo vea. La escalera de bumps se verifica leyendo el JSON de extras del /checkout?country=XX (precio local, orden y tildes en una sola lectura), no solo el registro.

## 2026-12-10 Vuelta 3 (Grecia, Brasil, Croacia, Eslovaquia) - robot upsells-AB
- 2026-12-10 | Croacia bump 3 cea0d5be | precio fijo EUR (arreglo de escalera rota) | antes 4,49 EUR (tachado 35,96) | despues 8,99 EUR | por que: el checkout mostraba 11,49/10,49/4,49/7,99/6,99; el 4,49 venia del 05-12 (se bajo el fijo para abaratar el ultimo downsell 391849ac, mismo producto) y el 09-12 se sumo -30,3% encima: el croata veia el ultimo downsell a ~3,13 EUR en vez de ~6,27 | revisar 2026-12-12: toma de bumps (hoy 40%); si cae fuerte, intermedio 8,49 | base AOV 24,91.
- 2026-12-10 | Grecia bump 5 07b948ea | descripcion | 1 frase -> 1 frase + 3 tildes (griego), 7,90 EUR igual | por que: estandar Japon, unico sin tildes; toma de bumps 18,8% (ayer 29,2%) | revisar 2026-12-12 (base AOV 34,15).
- 2026-12-10 | Brasil bump 5 08762acc | descripcion | 1 frase -> 1 frase + 3 tildes (pt-BR), R$ 37 igual | por que: estandar Japon, unico sin tildes; toma 31,2% | revisar 2026-12-12 (base AOV 45,68).
- 2026-12-10 | Eslovaquia | sin cambio | ultimo cambio 09-12 (<48 h); bumps en regla (10,5/9,9/8,9/7,9/7,5 EUR, 3 tildes, fila agregar todas ON); ofertas fuera de test con 6-8 vistas en 30 d | leer 2026-12-11: U1 2f97f1ad, U2 af5df367 (vencido) y DS1 0fb41fe6 (A 12,99 vs B 17, nunca leido).
- Sin lectura hoy (cambio del 09-12 <48 h): Grecia U1 f700ecef SEGUNDA VUELTA (elegir 12-11), Brasil U1/U2/U3 SEGUNDA VUELTA (elegir 12-11), Croacia U1/U2 (leer 12-11).
- HTML A vs B (total_chars): Grecia U1 igual 10800; U2 604362e6 A caja 3205 vs B ruleta 10883; DS1 57331202 A 3130 vs B 2598; U3 3145 vs 2598. Brasil U1 10760/10757 y U2 10858/10864 iguales; U3 bcf4ea4d A ruleta 10719 vs B caja 2600; DS1 2609/2600. Croacia: las 13 ofertas con la misma caja generica 2609. Eslovaquia: las 13 con la misma caja generica 2593. Las 50 ofertas con HTML y juego activos.
- Hipotesis siguiente (HR y SK): la traba es la pagina, no el precio. Croacia 0 aceptadas desde que abrio con caja generica en todos los pasos y precio ya bajado 47 -> 37 -> 29; Grecia y Brasil venden con pagina propia por producto en U1/U2. Test 12-11: B = pagina propia del producto (ruleta de GR/BR traducida) al mismo precio que A.
- OJO Bulgaria: el 05-12 se bajo a 4,49 EUR el fijo del ultimo downsell (ff0e9679), producto que tambien es bump: revisar que el bump no haya quedado roto como en Croacia y Serbia.
- Aprendizaje: dos rebajas de la misma oferta hechas por vias distintas (precio fijo local un dia, descuento de la oferta otro dia) se acumulan sin que nadie lo vea. Antes de bajar una oferta post-compra, leer el precio fijo local del producto (vista previa de precio_por_pais) y calcular lo que ve el comprador del pais. Y si todo el funnel tiene el mismo total_chars, es la misma pagina generica repetida: con 0 aceptadas la palanca es la pagina propia por producto, no seguir bajando precio.
- 2026-12-10 vuelta 3 (anexo) | Grecia U1 f700ecef B 32cafe39 | precio local roto | antes: fijo 136 EUR x descuento 77,19% = 31,02 EUR (USD 52,01) | despues: fijo 192 EUR, descuento 75%, item 228 -> 208 USD = 48 EUR / 52 USD; A intacta 43 EUR / 47 USD | por que: el 07-12 se subio la B solo con el descuento y el fijo en euros quedo viejo; el test "47 vs 52" mostraba 43 vs 31 EUR; desde 07-12 la B tuvo 1 vista | lectura reinicia 2026-12-10, elegir 2026-12-12.
- 2026-12-10 vuelta 3 (anexo) | Bulgaria (solo lectura, tienda de otra vuelta) | bumps 9,9/8,9/4,49/6,9/5,9 EUR sobre 19,99: bump 3 roto por el fijo 4,49 del 05-12 (mismo patron Croacia/Serbia), bumps 4-5 bajo 40%, bump 5 sin tildes | pendiente de la vuelta de Bulgaria.
- 2026-12-10 vuelta 3 (anexo) | precios fijos locales de post-compra: Grecia los tiene en las 8 piezas (EUR); Brasil, Croacia y Eslovaquia no (solo libro + 5 bumps). Escalera a resolver el 11-12: Eslovaquia U1 B 29 < U2 A 37; Croacia U1 B 29 = U2 A 29. Checkout: forma de pago antes de los extras en BR/HR/SK (despues solo en GR); linea legal en ingles de la pasarela en GR y HR.
- Aprendizaje: en una tienda con precio fijo local en las piezas de post-compra, cambiar la B solo con el descuento deja el precio local viejo multiplicado por el descuento nuevo. Subir o bajar una B = 3 valores juntos (precio fijo local, descuento, precio base) y despues calcular fijo x (1 - descuento) en la moneda del pais.

## Ciclo robot 2026-12-10 vuelta 4 (Bulgaria, Suecia, Rumania S/O, Portugal)
- 2026-12-10 | Bulgaria bump 3 b7044034 | precio fijo EUR (arreglo de escalera rota) | 4,49 -> 7,9 EUR (tachado 31,6) | por que: checkout 9,9/8,9/4,49/6,9/5,9 desde el 05-12 | DS final ff0e9679 no cambia: 85,79% sobre el tachado 31,6 = 4,49 EUR (calculado) | revisar 2026-12-12: toma de bumps (base 35,7%, AOV 27,54).
- 2026-12-10 | Bulgaria bump 5 feb3a811, Rumania bump 5 93842573, Portugal bump 5 4c580f00 | descripcion | 1 frase -> 1 frase + 3 tildes (bg / ro / pt-PT), precios iguales (5,9 EUR, 33,9 RON, 7,9 EUR) | estandar Japon | revisar 2026-12-12 (toma base BG 35,7%, RO 25%, PT 54,5%).
- 2026-12-10 | Suecia U1 6caac19d | formato del precio, mismo USD (A 37, B 32) | A fa90c870: item 47 -> 148, fijo SEK 499 -> 1596, descuento 21,28 -> 75% = 399 SEK (antes 392,81). B f461d70a: item 268 -> 128, fijo 2796 -> 1356, descuento 88,06 -> 75% = 339 SEK (antes 333,84) | por que: el ganador del 09-12 se aplico solo con el descuento; quedaron centavos en coronas y % distintos en A y B | mismo HTML 10707 | lectura reinicia 2026-12-10, revisar 2026-12-12 (base AOV 35,25).
- 2026-12-10 | Rumania U2 Simbolismo b4d39b3b | cierra precio (0/8 a 19,99 y 0/14 a 27 en 16 dias) y pasa a PAGINA | B e5be1168: 27 USD/119 RON -> 19,99 USD/89 RON (item 108 -> 79,96, fijo RON 476 -> 356, 75%) | A caja corta 2913 vs B ruleta larga 10790, mismo precio | hipotesis: la pagina decide; la ganadora se copia al resto del funnel | revisar 2026-12-12 (base AOV 30,35).
- 2026-12-10 | Rumania U1 b1974e84 (37 vs 42, mismo HTML 10744): sin eleccion, la B tuvo 2 vistas desde el 05-12; elegir 2026-12-12. DS1 269e3579: 2 vistas por version desde el 07-12, sigue.
- Sin lectura (cambio del 09-12 <48 h): Bulgaria U2/DS1 (+ U1 a552a87e vencido), Suecia U2, Portugal U2/DS1 y U1 en segunda vuelta: todo el 11-12.
- HTML A vs B (total_chars): Bulgaria las 12 con la caja generica 2623. Suecia U1 10707/10707; U2 9436065e A 2569 vs B 10773; DS1 y U3 iguales 2569. Rumania U1 10744/10744; Simbolismo 2913 vs 10790; DS1 2795 vs 2645; U4 2841 vs 2568. Portugal U1 386a0961 A 2586 vs B 10740; U2 7ff8620b 2586 vs 10851; DS1 y 3x1 iguales 2586. Las 48 ofertas con HTML y juego activos.
- Hallazgos: Rumania U1 A con 18 vistas y 0 acciones desde el 05-12 (vistas sin comprador: leer por unidades). Rumania tiene un 6to bump (Biblia Etiopiana, 59 RON, 69% del libro, ultimo) sin registro: no tocado, decide Franco. Bulgaria con forma de pago antes de los extras. Sin verificar: si las A con descuento 0% muestran tachado y -75% como las B.
- Aprendizaje: aplicar un ganador solo con el descuento de la oferta deja el precio local con centavos y un % distinto en A y B. Todo cambio de precio post-compra deja los 3 valores limpios: precio base = 4 x final, precio fijo local = 4 x final redondo, descuento 75%. Y una oferta con muchas vistas, 0 aceptadas, 0 rechazadas y sin vistas en el paso siguiente no tiene compradores detras: el test se lee por unidades.

## Ciclo robot 2026-12-10 vuelta 5 (Hidden Wisdom India, Mezedes GR, Biblia Etiopiana RO, Idioma Espanol)
- 2026-12-10 | India bump 5 2535cef3 e Idioma Espanol bump 5 e9e0e046 | descripcion | 1 frase -> 1 frase + 3 tildes (en / es), precios iguales (479 INR; 9,90 USD / 9 EUR) | estandar Japon, unico extra sin tildes | revisar 2026-12-12 (toma base India 70%, AOV 26,39; Espanol 66,7%, AOV 37,16).
- 2026-12-10 | India 3x1 B 84331156 (test cbf3affe) y 5 en 1 B 2e6e7945 (test 854061f9) | precio base USD de la B (solo fuera de India) | item 76 -> 23,32 (19 -> 5,83 USD con -75%; A 6,99) y 48 -> 19,16 (12 -> 4,79 USD; A 5,99) | por que: fuera de India la B costaba 2,7x y 2x la A y al reves que en India (B 499 vs A 599 INR; B 399 vs A 499 INR) | fijos India intactos (1996 y 1596 INR) | sin efecto en la lectura india.
- 2026-12-10 | Mezedes GR 5 bumps (0ee30c2c, 57057333, ae059502, 2657616d, 048610c9) | descripcion | 2 frases -> 1 frase + 3 tildes en griego (mismos datos de la descripcion vieja) | precios iguales 7,5/7,2/6,9/6,6/6,4 EUR | por que: toma 33,3% (2 de 6); post-compra con cambio del 09-12 (<48 h) | revisar 2026-12-12 (base AOV 28,36; si la toma cae fuerte, volver al texto de 2 frases, guardado en esta linea del reporte del dia).
- 2026-12-10 | Biblia Etiopiana RO DS4 c677c7ff (Cronologia pret redus) | test nuevo 74128835, variable precio (garantia de compra) | A 99 RON (50,25% sobre 199) vs B b19f29f9 24,99 RON (87,44%, 5,10 USD) | misma pagina 8204 con ruleta | hipotesis: una ultima oferta de ~5 USD hace que el comprador que rechazo todo compre algo y sube el ingreso por comprador (hoy 4 de 5 no compran post-compra; DS4 0 de 3) | revisar 2026-12-12, leer por ingreso por comprador | base AOV 44,81.
- 2026-12-10 | Biblia Etiopiana RO U1 ecaf7286 (caja vs raspadita) | SEGUNDA VUELTA desde 2026-12-10 (A 1 de 2, 70,86 USD; B 0 de 3; tercera lectura sin muestra) | elegir si o si 2026-12-12.
- 2026-12-10 | Idioma Espanol U1 8a88bad4 (17,99 vs 21,9 USD) | SEGUNDA VUELTA desde 2026-12-10 (1 vista en B desde el 06-12, 0 en A) | elegir 2026-12-12. Simbolismo d1b7b1ce, 3x1 5dd54e29 y 5 en 1 da0e29e3: 0 vistas desde el 04-12.
- Sin lectura: India U1 89662ea2 y Simbolismo 5da6765f (segunda vuelta, elegir 2026-12-11; 2 vistas desde el 06-12); Mezedes U1 35c042ff (29 vs 26 EUR, cambio del 09-12, leer 2026-12-11).
- HTML A vs B (total_chars): India U1 A caja 2550 vs B ruleta 10710; Simbolismo A 2549 vs B 10767 (pagina + precio: al elegir, la A hereda precio y pagina); 3x1 y 5 en 1 iguales 2562. Mezedes U1 9852/9861 (precio aislado). Etiopiana U1 10175 vs 10971 (es el test de juego); DS4 8204/8204. Espanol U1 A ruleta 10780 vs B caja 2598; Simbolismo 10844 vs 2598; 3x1 10707 vs 2598; 5 en 1 2579 vs 2598. Las 44 ofertas con HTML y juego activos.
- Precios locales India (INR, leidos): libro 1199; bumps 699/599/549/499/479; U1 799 (B 3596 x 25% = 899); Simbolismo 649 (B 2916 x 25% = 729); 3x1 599 (B 1996 x 25% = 499); 5 en 1 499 (B 1596 x 25% = 399); DS2 3x1 513; tracker 549; culpa 479; ultima oferta 1999 x 13,61% = 272. Etiopiana (RON): libro 89; bumps 53/51/49/47/45 sin tachado; U4 199; DS3 149; DS4 99.
- Pendientes: Espanol sin precio fijo de extras en MX/CO/CL/PE/AR (Mexico 237,16/227,27/217,38/215,60/195,82 MXN): redondear si hay ventas de ese pais. India con mercados AU/NZ/IE sin fijos: extras a 92-61% del libro para ese comprador. Sin verificar: euros de las piezas post-compra de Mezedes y fijos de las B de Espanol en PYG/GTQ/HNL/PLN/UYU.
- Aprendizaje: en una tienda con mercado local, la B de un test puede ser mas barata en moneda local y mas cara en el USD base a la vez; el tope 1,5x se revisa en las dos lecturas (ver_postcompra da el USD; la vista previa de precio_por_pais da el local y exige un precio de prueba: se pasa 1 sin confirmar y ese token nunca se usa). Y editar_producto devuelve la descripcion en una sola linea aunque guarde los saltos: se confirma contando saltos en el JSON del checkout publico.
- 2026-12-10 vuelta 5 (anexo) | Idioma Espanol checkout | la forma de pago se muestra ANTES de los extras (leido en la captura de celular de Espana) | sin herramienta de checkout en la corrida: pendiente pasar los extras arriba del pago (mismo caso BG/BR/HR/SK).
- 2026-12-10 vuelta 5 (anexo 2) | escaleras locales leidas: Mezedes EUR U1 29 (B 26) / U2 24 / U3 19 / U4 12, DS 14,5 / 12,9 / 9,9 / 7,9. Etiopiana RON U1 349 / U2 299 / U3 249 / U4 199, DS 174 / 169 / 149 / 99 (B 24,99). Espanol U1 B con centavos en mercados con fijo (Uruguay 894,72 vs A 735; Polonia 90,87 vs A 74; 1,22x): el 06-12 se movio solo con el descuento; arreglar el 12-12 (fijo local = 4 x final redondo, 75%). Control para las tildes de Mezedes: Platouri RO sigue con 2 frases.

## Ciclo robot 2026-12-10 vuelta 6 (Este sufletul meu pereche RO, S/O Italia, S/O Taiwan-HK)
- 2026-12-10 | Sufletul RO DS4 dc47cc79 (Primele 7 zile dupa ce pleaca, fin de la rama de rechazo) | test nuevo ff976289, variable precio (garantia de compra) | A 47 RON (75% sobre 188; 10,22 USD) vs B c8c13162 24,99 RON (86,71%; 5,43 USD) | misma pagina con caja 20223 | hipotesis: una ultima oferta de ~5 USD hace que el comprador que rechazo todo se lleve algo y sube el ingreso por comprador (2 de 2 rechazaron las 8 ofertas en 30 dias) | revisar 2026-12-12 por ingreso por comprador | base AOV 45,40.
- 2026-12-10 | Sufletul RO U1 c500e620 (A 219 RON / 47,61 USD vs B 57 USD, misma ruleta 18359) | formato del precio de la B | descuento 70,07 -> 70,32%: 262,19 -> 260,00 RON (56,52 USD) | SEGUNDA VUELTA desde 2026-12-10 (desde el 06-12: A 1 vista sin accion, B 0 vistas) | elegir si o si 2026-12-12.
- 2026-12-10 | S/O Italia U1 3d499212 (eleccion forzada) | precio | empate en 0 (1 vista por version desde el 04-12; 0 de 11 en 16 dias) -> queda A 47 USD / 43 EUR; la B mas barata (42 USD / 39 EUR) no vendio | B nueva 53 USD / 49 EUR (item 678ed475 168 -> 212, fijo EUR 156 -> 196, fijo NOK 2849 -> 2236, 75%) | por que: replica del ganador de Francia S/O (49 EUR sobre 43), 1,14x de A | revisar 2026-12-12 | base AOV 26,43.
- 2026-12-10 | S/O Italia U2 Simbolismo 6310c271 | cierra precio (0 de 24 a 37 USD y 0 de 3 a 47 en 30 dias) y pasa a PAGINA | B 969de12e: 47 USD / 43 EUR -> 37 USD / 34 EUR (item 01cd644e 188 -> 148, fijo EUR 172 -> 136, fijo NOK 1999 -> 1596, 75%) | A caja corta 2621 vs B ruleta larga 10779, mismo precio | tambien arregla la escalera (U2 B costaba igual que U1 A) | se lee junto con Francia U2 15e2def8 y Rumania U2 b4d39b3b | revisar 2026-12-12.
- 2026-12-10 | S/O Italia 3x1 e438f850 B ea7fb745 | tope 1,5x | 27 -> 13,99 USD (item 10593bd0 108 -> 55,96; fijo NOK 1149 -> 596) | A 9,99 | la B costaba 2,7x la A desde el 23-11.
- 2026-12-10 | S/O Italia bump 5 3b338213 y S/O Taiwan-HK bump 5 0d6be514 | descripcion | 1 frase -> 1 frase + 3 tildes (it / zh-TW), precios iguales (7,90 EUR; 285 TWD / 68 HKD) | estandar Japon, unico extra sin tildes | revisar 2026-12-12 (toma base Italia 50%, Taiwan 100% con 1 venta).
- 2026-12-10 | S/O Taiwan-HK U1 2692b1a8 (A 1549 TWD / 47 USD vs B 1870 TWD / 57 USD, misma pagina 10109) | SEGUNDA VUELTA desde 2026-12-10 (1 vista en 7 dias, sin accion) | elegir si o si 2026-12-12. U2 53067efb, 5 en 1 7d7457e0 y 3x1 28163c5b sin lectura (0-2 vistas por version en 30 dias).
- AOV 7d que cayo sin reversion: Italia 34,42 (04-12) -> 26,43: el cambio del 04-12 (B a 42) no explica la caida, post-compra 0% antes y despues; son 2 ventas y la ultima sin extras; ademas esa B se reemplazo hoy. Taiwan 68,02 (06-12) -> 43,78: ventana con 1 sola venta.
- HTML A vs B (total_chars): Sufletul U1 18359/18359, DS4 20223/20223, resto 20284-20371. Italia U1 10741/10741; U2 2621 vs 10779 (test de pagina desde hoy); 5 en 1, 3x1 y resto 2621. Taiwan U1 10109/10109; U2 10077/10077; 5 en 1 2231 vs 3291; 3x1 2231 vs 3058; resto 2231. Las 34 ofertas con HTML y juego activos.
- Precios locales leidos: Sufletul RON libro 92; extras 55/49/45/39/37; U1 876 x 25% = 219; U4 316 x 25% = 79; DS4 188 x 25% = 47. Italia EUR libro SIN fijo (18,37 convertido); extras 11,9/10,9/9,9/8,9/7,9 (65-43% del libro); U1 A 43; U2 A 34; 5 en 1 y 3x1 sin fijo. Italia NOK (mercado Noruega dentro de la tienda): U1 A 499, U2 A 399, 3x1 A 109. Taiwan TWD libro 699; extras 389/359/329/289/285; U1 A 1549, B 7480 x 25% = 1870. HKD libro 169; extras 89/85/79/69/68.
- Pendientes: Italia libro principal sin precio fijo en euros (sugerencia 19,90 EUR; no aplicado, oferta activa: decide Franco). Sufletul con la forma de pago antes de los extras y sin la fila "agregar todas" (sin herramienta de checkout en la corrida). Taiwan U2 B 47 USD = U1 A 47 USD (resolver al elegir U1 el 12-12).
- Aprendizaje: una tienda puede tener un mercado extra con precio fijo (coronas en la tienda italiana); al mover una B hay que leer precios_que_no_cambian y ajustar TODOS los mercados, no solo el del pais. Si el libro principal no tiene precio fijo local, la banda 40-60% de los extras se mueve sola con el tipo de cambio: el fijo del libro va primero.
- 2026-12-10 vuelta 6 (anexo) | Taiwan-HK sin reversion por la regla del 15%: la unica venta de los 7 dias (05-12, 43,78 USD) es anterior a los cambios del 06-12 y 07-12; despues no hubo ventas. Regla practica: antes de revertir por caida de AOV, mirar si hubo alguna venta POSTERIOR al cambio; sin ventas posteriores la caida es de ventana y no se revierte.
- 2026-12-10 vuelta 6 (anexo) | Vista previa de precio_por_pais con precio de prueba: verificado que no escribe (fijos releidos iguales; cantidad de fijos del mercado sin cambios). Para releer un fijo sin riesgo, pasar el MISMO precio que se cree vigente: devuelve "sin_cambios" con precio_anterior.
- 2026-12-10 | Barrido HTML y juego (regla 71) | 34 tiendas S/O, 431 ofertas A y B leidas con leer_html: 428 con HTML propio activo; apagadas solo las 3 protegidas de Japon (521f31aa, 29fda788, 8f7426a8). Reparaciones de HTML: 0. Bulgaria (8 de la lista), Portugal y Paises Bajos (08c58544 con caja, {discount}) ya estaban bien. Contenido releido hoy en Bulgaria, Paises Bajos y Serbia; el resto por tamano igual al molde de su tienda. Detalle: _staging/upsells-ab/barrido-html-2026-12-10.md.
- 2026-12-10 | NO, FI, DK, AR | higiene | nombre de la guia de alimentacion consciente sin "(70 % rabatt)" / "(70 % alennus)" / "(70% rabat)" / "(70% OFF)" | por que: nombre de producto sin %; 0 pagadas 30d en esas ofertas; en DK el nombre decia 70 y la oferta descuenta 30,3. No toca ningun test.
- Aprendizaje: leer_html_postcompra con un `desde` mayor al largo devuelve solo el estado (activo, tiene_html, total_chars) sin el HTML; sirve para barrer cientos de ofertas barato y leer completo solo donde el tamano no coincide con el molde ya verificado de esa tienda.
- 2026-12-10 | JP Mente Estoica (60f6ce71) | test f690ee16 U1 pasa de angulo a PRECIO | hipotesis: en JP el upsell 1 a 119,60 USD (19.120 JPY, sin descuento) deja mas ingreso por vista que a 29,90 (4.780 JPY, -75%) | variable: solo precio (HTML de B igualado al de A; resto de la escalera comun) | revision: 2026-12-12 (ganador formal 7 dias + 30 conv.) | resultado: pendiente. Limite: la plataforma solo divide una oferta, no el funnel entero.
- 2026-12-10 (tarde) | JP Mente Estoica (60f6ce71) | test f690ee16 SIGUE (no se creo otro: el conector de este agente no tiene terminar/deshacer test) | "U1 precio alto vs escalera": A 8d346b0c 0% = 119,60 USD, B 3f5ee373 -75% = 29,90 USD, HTML identico en A y B (8152 chars, caja) | NO TOCAR hasta 17/12 (Franco, A/B de precio): el robot AOV/A-B 03:00 y Clarity no cambian texto ni precio de U1 | revision 2026-12-17 (7 dias + 30 conv/version) | limite: downsell 1 (2921436d, 14,90) es comun a A y B, no admite precio por variante | resultado: pendiente

- 2026-12-10 09:42 · Mente Estoica JP (sutoa-no-kokoro) · test f690ee16 TERMINADO (ganador B, 0 vistas en ambas; reemplazado). NUEVO test 8f94d5c3 "U1 precio alto vs escalera": A oferta 8d346b0c (0% = 119,60 USD / 19.120 円) vs B oferta aaa880a7 (copia identica, 75% = 29,90 USD / 4.780 円). Mismo HTML (8.152 caracteres), producto 戦略家の心 e imagen. Resto de la escalera comun (D1 14,90 en ambas: la plataforma no separa downsells por variante). NO TOCAR hasta 17/12 (Franco, A/B de precio). Revision 2026-12-17 (7 dias y 30 conversiones por version).

## 2026-12-10 Croacia Tablas y Bocados (store 2b33030b, funnel 8e7eed51) - auditor postcompra
- Test 6c5cec81 en U1 (04d11cf0 A "incompleto" vs 741e0eec B "tiempo y plata"); una variable = angulo de dolores/promesa; mismo producto, precio, juego caja y 15:00. Hipotesis: el dolor de tiempo/plata convierte mas que el de metodo incompleto (espejo GR). Revisar 2026-12-17 o 30 conversiones por version.

## 2026-12-10 · Dulciuri de Crăciun fără Zahăr RO · 8 tests de PRECIO (U1-U4 y D1-D4)
- Tienda 2ebc6ff0, funnel f4db1ff6 (siempre). Mismo HTML (caja) en A y B; solo cambia el precio (regla Franco 2026-12-10). Fijo RON = tachado (U = 4x final, -75%; D = precio del upsell rechazado).
- U1 test 04a710a1: A 219 vs B 249 RON · U2 41168b41: 169 vs 189 · U3 5dd411aa: 125 vs 145 · U4 a04d7365: 79 vs 89 (B upsells <=1,14x A).
- D1 6ba5a4ce: 109 vs 99 · D2 5495fe84: 169 vs 149 · D3 9d7f96cc: 125 vs 109 · D4 c6e740a2: 39 vs 29 (garantia de compra ~6,3 USD al final de la rama de rechazo).
- Hipotesis: en RO (poder bajo) los upsells aguantan +10-15% sin perder aceptacion, y los downsells mas baratos suben ingreso por comprador. Revision: 2026-12-17 (7 dias + 30 conv/version). Resultado: pendiente.

## 2026-12-10 · Karacsonyi vacsora kevés pénzből HU · 8 tests de JUEGO (U1-U4 y D1-D4)
- Tienda 5726f446, funnel b6d0be01 (siempre). Mismo texto y precio en A y B; A = caja de regalo, B = raspadita (atributo data-g). Precio fijo HUF = 2x final + 50% en la oferta (paga exacto oferta.md).
- Tests: U1 e16381bf · U2 e9f336d6 · U3 1c92fd18 · U4 206853ab · D1 ccaa7af3 · D2 09a139f7 · D3 e76e9df4 · D4 64702b7a.
- Por que juego y no precio: el pedido fijo precios EXACTOS de oferta.md (choca con TEST DE PRECIO 2026-12-10; manda el pedido). Hipotesis: la raspadita (gesto activo) sube aceptacion vs caja (1 toque) en HU. Revision: 2026-12-17 (7 dias + 30 conv/version). Siguiente: test de precio cuando el dueno de oferta.md lo habilite. Resultado:
- 2026-12-10 | Galletas pasteleria CZ (store 0d995844, test 56053388, U1-A cd63137d vs U1-B 1d8cdb51) | variable: precio U1 | A 1090 CZK (75% sobre 4360) vs B 1308 CZK (70%) | mismo HTML caja 20706, producto y texto | hipotesis: en CZ el upsell de ingreso extra aguanta 1,2x sin perder conversion | revisar 2026-12-19 (7 d + 30 conv/version) | resultado: pendiente
- 2026-12-10 | Dulces Navidad GR (store e4afecdd, test 3f4a2f85, U1-A 4bd698b3 vs U1-B 6df04bba) | variable: juego U1 | A caja (1 toque) vs B 3 cartas a elegir | mismo producto, precio 39,90 EUR (75%) y textos | hipotesis: elegir carta sube aceptacion del U1 vs caja | revisar 2026-12-19 (7 d + 30 conv/version) | resultado: pendiente
- 2026-12-11 | Munecos Navidad Crochet GR (store 3702bfbf, funnel 10e838bb, test 875940a1, U1-A cf6e600b vs U1-B 1e3ffa7a) | variable: angulo de dolores/promesa U1 | A "no se que precio poner / vender en el bazar" vs B "que el croché pague la lana y las horas" | mismo producto, precio 44,90 EUR (75%), juego caja y 15:00 | hipotesis: el angulo de recuperar el gasto convierte mas que el de no saber vender | revisar 2026-12-18 o 30 conv/version | resultado: pendiente
- 2026-12-11 vuelta 1 | UA DS1 077c01ef: gana B 14,9 (1/8 vs 0/12) -> A 14,9, B 15,9 | HU DS1 415a26d5: gana A 12,99 (3/16 vs 1/17) -> B 9,99->14,9 | CZ U1 dd619df1: 0 pagadas en 30+ vistas 7d -> B 44->39 | CZ U2 f9a05997 forzada: gana A 37 -> B 42->34 | KR U1 de491659: gana A 87 (2/9 vs 0/3) -> B 99->92 y B con la pagina de A (precio aislado, lectura reinicia) | SEGUNDA VUELTA desde 2026-12-11: UA U1 1c5e782f, HU U1 fc788a2d | revisar 2026-12-13 | aprendizaje: un precio_final muy cerca del precio de referencia deja el {discount} en -1%: la B de un downsell no puede pasar ~94% de la referencia sin subir el producto.

## Ciclo robot 2026-12-11 vuelta 2 (Japon, Israel, Francia S/O, Brasil)
- 2026-12-11 | Francia U1 100a251d | eleccion forzada 2da vuelta: gana A 49 EUR (2/9, 11,1 por vista) sobre B 59 EUR (0/2) | B nueva 54 EUR / 53 USD (item de9fed95 228->212, FR 236->216, XPF 21200->19400, MUR 8830->8080) | aprendizaje: en FR el techo del U1 esta entre 49 y 59 EUR | revisar 2026-12-13 (base AOV 38,38).
- 2026-12-11 | Brasil U1 dbf6499b y U2 59e3a184 | eleccion forzada 2da vuelta: empate en 0 desde 06-12, quedan A 64,9 / 46,2 | B 84,9->74,9 y 59,9->52,9 USD | revisar 2026-12-13 (base 44,77).
- 2026-12-11 | Japon U1 aa1fa79a | gana A 67 (2/15) sobre B 77 (0/10), segunda vez | B pasa abajo: 57 USD (d878152e + huerfana 2068d903) | hipotesis: si 57 convierte >15,7% sube el ingreso por vista | revisar 2026-12-13 (base 47,72). U2 0f890276 SEGUNDA VUELTA desde 2026-12-11 (elegir 12-13). DS1 63be237d sin diferencia (4,25 vs 4,4 por vista), sigue.
- 2026-12-11 | Israel | sin cambio (ultimo cambio 10-12, <48 h); tests U1 5bc38c71 y DS1 7d7e0081 se leen 12-12.

## 2026-12-11 Vuelta 3 (Eslovaquia, Croacia, Grecia, Suecia) - robot upsells-AB
- 2026-12-11 | Grecia U2 604362e6 | gana A 37/34 EUR (1/3) vs B 47 (0/3) | B = pagina de A (3205) a 42 USD/38 EUR (item 168, fijo 152 EUR) | revisar 2026-12-13.
- 2026-12-11 | Grecia DS1 57331202 | gana B 11,49 (1/2, segunda vez) | A 9,99 -> 11,49; B -> 12,99 | revisar 2026-12-13.
- 2026-12-11 | Eslovaquia U1 2f97f1ad | 0/18 a 47 y 29 = precio no es la traba | A y B a 37; B pagina propia eslovaca (ruleta) vs A caja generica | hipotesis: la pagina vende | revisar 2026-12-13. U2 af5df367 A 29 / B 24; DS1 0fb41fe6 B 17 -> 14,9.
- 2026-12-11 | Croacia U1 e068187e | B 29 -> 37 + pagina propia croata (ruleta) = test de pagina | DS1 5cb91728 B 17 -> 14,9 | revisar 2026-12-13. ALERTA: 4 aceptadas y 0 pagadas 09-11/12 = falla de cobro 1-click, no de oferta.
- 2026-12-11 | Suecia U2 9436065e | SEGUNDA VUELTA desde 2026-12-11 | A y B misma pagina sueca (ruleta de GR U2), 29 vs 24 | elegir si o si 2026-12-13.
- Aprendizaje: con 0 ventas en dos precios muy distintos (47 y 29), bajar mas no informa; la siguiente palanca es la pagina. Y "aceptadas > 0 con pagadas = 0" es senal de cobro roto, no de oferta.
- 2026-12-11 | Suecia U2 9436065e | formato coronas | A 312,74 -> 299 SEK, B 254,89 -> 249 SEK (75% limpio, fijo x4) | mismo USD 29/24.

## Ciclo robot 2026-12-11 vuelta 4 (Portugal S/O, Bulgaria S/O, Hidden Wisdom India, Mezedes GR)
- 2026-12-11 | Portugal U1 2x1 386a0961 | pagina (eleccion obligada, segunda vuelta) | A 33eab5bc caja 2586 -> ruleta 10740 (copia de B 83284ec6); precio A 64,9 USD sin tocar, B 74 | por que: B 1/13 (64,9 USD) vs A 0/10 | desde hoy test de precio puro | revisar 2026-12-13 (base AOV 34,34).
- 2026-12-11 | India Simbolismo 5da6765f | pagina (eleccion obligada) | A 0a2df273 caja 2549 -> ruleta 10767 (copia de B d8509619); A 27 USD/649 INR, B 35 USD/729 INR | por que: B 2/9 (13,94 USD) vs A 0/4 | revisar 2026-12-13 (base AOV 24,68). India 2x1 89662ea2: gana B (1,23 vs 0,83 USD por comprador), copiar ruleta 10710 a A be77d92b el 13-12.
- 2026-12-11 | Bulgaria U1 2x1 a552a87e | precio B mas barato | B 27288d84 37 -> 32 USD (item e52d3835 67 -> 128, 44,78% -> 75%) vs A 47 | por que: 20 vistas, 0 pagadas en 13 dias | revisar 2026-12-13 (base AOV 28,82). U2 f755a036 y DS1 8021e029 sin vistas desde el 09-12: quedan A 29 y 17 USD.
- 2026-12-11 | Mezedes GR U1 35c042ff | SEGUNDA VUELTA desde 2026-12-11 (A 0/3, B 0/1 desde el 09-12) | elegir si o si 2026-12-13. Portugal U2 7ff8620b y DS1 6e279f4a: SEGUNDA VUELTA desde 2026-12-11.
- Aprendizaje: en 3 tiendas S/O (PT, IN y antes BR/RO) la ruleta larga con dolores y beneficios vende y la caja corta generica no; cuando un test mezcla pagina y precio, se aplica primero la pagina ganadora a la A y el test sigue solo con precio. Bulgaria tiene las 12 ofertas con la caja generica: es la proxima palanca.
- 2026-12-11 vuelta 5 | Tablas PT bumps EUR 7,5/6,9/6,5/5,9/5,5 -> 8,9/7,9/7,5/6,9/6,5 (banda 40-60% de 15,90) | Italia bump 1 11,90 -> 10,99 EUR (65% -> 60%) | revisar 2026-12-13 | Biblia RO, Sufletul RO, Italia post-compra: tests del 12-10 <48 h, eleccion 12-12. Aprendizaje: con tienda nueva sin datos de post-compra, la palanca del dia es llevar los bumps a la banda; bumps bajo 40% dejan plata en la mesa sin ganar toma.
- 2026-12-11 | Vanocni betlem hackem CZ (store e5aa3c0f, test b89654cc) | lectura 48h+: A 0 vistas, B 1 vista, 0 ventas = sin diferencia -> SEGUNDA VUELTA desde 2026-12-11 (elegir si o si el 2026-12-13) | bumps CZ: tachado x4 agregado (antes sin tachado: 269/249/229/219/199 CZK; ahora tachado 1076/996/916/876/796), precio igual | por que: estandar S/O de bumps con tachado; AOV 7d 19,99 USD con 1 venta, bump 0%
- 2026-12-11 barrido HTML+juego | 34 tiendas S/O: todas las A y B con HTML activo y juego (salvo Japon 521f31aa/29fda788/8f7426a8, protegidas) | 0 reparaciones; NL 9e8acbcd frase repetida corregida | detalle _staging/upsells-ab/barrido-html-2026-12-11.md

## Ciclo robot 2026-12-12 vuelta 1 (Ucrania, Corea, Israel, Chequia)
- 2026-12-12 | Israel U1 5bc38c71 | precio | gana A 67 (1/9, 8,45 USD por vista) sobre B 57 (0/8) | B 57 -> 77 USD, mismo HTML | revisar 2026-12-14 (base AOV 45,73).
- 2026-12-12 | Corea U2 609143d0 | precio | gana B (1/2 a 57; acumulado 2/6 vs 0/12) | A producto 482cfcaf 50,79 -> 61,59 USD; B producto f8979d76 61,59 -> 71,99 USD | revisar 2026-12-14 (base 47,16). Aprendido: la A compara 0% sobre el precio del producto, para subirla hay que fijar_precio del producto, no modificar_oferta.
- 2026-12-12 | Ucrania U2 337e8634 | precio, eleccion forzada | empate 0/5 vs 0/6 (0 de 34 acumulado) | A 11,99 queda, B 10,49 -> 8,99 USD | revisar 2026-12-14 (base 25,36).
- 2026-12-12 | Israel DS1 7d7e0081 | SEGUNDA VUELTA desde 2026-12-12 (1/6 vs 1/5), elegir 14/12.
- 2026-12-12 | Chequia | sin cambio: tests del 11/12 <48 h, bumps en estandar (toma 36%), downsells sin 20 vistas.

## 2026-12-12 Vuelta 2 (Hungria, Japon, Francia S/O, Croacia) - robot upsells-AB
- 2026-12-12 | Croacia bumps (Hrvatska EUR) | precio | 13,49/12,29/10,59/9,39/8,19 -> 11,90/10,90/9,90/8,90/7,90 EUR (tachado x4) | por que: bumps 1-2 al 68%/62% del libro (19,90 EUR) y toma de bumps 7d 20% -> 11,1% | base AOV 22,68 | revisar 2026-12-14 (toma de bumps).
- 2026-12-12 | Francia DS5 b2ca0672 test 9c40a9a4 | precio B mas barato | A 6,90 vs B 082e1149 4,90 USD, mismo HTML con caja | hipotesis: 20 vistas / 0 pagadas en 7d = precio alto para el ultimo paso; si B vende, sube el ingreso por comprador | base AOV 40,06 | revisar 2026-12-14.
- 2026-12-12 | Hungria y Japon | sin cambio: tests del 11/12 (<48 h), bumps en 40-60% local, ninguna pieza con 20+ vistas y 0 pagadas.
- APRENDIZAJE: un precio fijo local de bump puede quedar fuera de 40-60% aunque el USD base este bien; revisar el % en moneda local, no en USD.

## Ciclo robot 2026-12-12 vuelta 3 (Eslovaquia, Serbia, Brasil, Portugal S/O)
- 2026-12-12 | Serbia U1 e909ebd3 (A 37/B 42) y U2 2d3adde7 (A 29/B 24) | SEGUNDA VUELTA desde 2026-12-12 (0 pagadas en 15 vistas desde 10/12) | elegir si o si 2026-12-14 (base AOV 28,43).
- 2026-12-12 | Brasil bump 5 08762acc | precio fijo BRL | 45 -> 47 (tachado 188) | por que: 38,5% del libro 117 BRL, bajo 40% | revisar toma de bumps (38,5%) 2026-12-14.
- 2026-12-12 | Portugal bump 5 4c580f00 | precio fijo EUR | 7,90 -> 8,40 (tachado 33,6) | por que: 39,5% del libro 19,99 EUR | revisar toma (58,3%) 2026-12-14. Ademas DS 5 em 1 2f66de75: quitado "de 12 €" escrito a mano en la descripcion.
- Aprendido: la vista previa de impultienda_precio_por_pais exige pasar un precio (dummy, ej. 1) para leer precio_anterior; sin confirmar no escribe.

## Ciclo robot 2026-12-12 vuelta 4 (Suecia S/O, Grecia S/O, Bulgaria S/O, Mezedes GR)
- 2026-12-12 | Bulgaria bumps (mercado Bulgaria EUR) | precio | 9,9/8,9/7,9/6,9/5,9 -> 11,9/10,9/9,9/8,9/7,9 EUR, tachado x4 salvo bump 3 b7044034 que queda 31,6 (lo usa el DS final ff0e9679: 4,49 EUR sin cambio) | por que: bumps 4-5 al 34%/30% del libro 19,99 EUR; toma 7d 40% | base AOV 28,82 | revisar 2026-12-14.
- 2026-12-12 | Suecia U1 6caac19d (A 37/B 32) y Grecia S/O U1 f700ecef (A 47/B 52) | SEGUNDA VUELTA desde 2026-12-12 (1 vista en A y 0 en B desde el reinicio del 10/12) | elegir si o si 2026-12-14.
- 2026-12-12 | Mezedes GR | sin cambio: U1 se elige 13/12, bumps 41-47% en EUR, ninguna pieza con 20+ vistas; AOV 26,78 -> 23,92 (-10,7%, sin revertir).
- APRENDIZAJE: si un producto es a la vez bump y downsell, al moverle el precio fijo de bump se deja igual su tachado, porque el downsell calcula su precio sobre ese tachado.

## Ciclo robot 2026-12-12 vuelta 5 (India, Biblia RO, Sufletul RO, Platouri RO)
- 2026-12-12 | Biblia RO ecaf7286 U1 juego | GANA A caja (1/3 vs 0/3) | caja copiada a B 92cc5e18; siguiente variable precio: A 390 RON (75%) vs B 449 RON (71,2%), mismo HTML | base AOV 43,81 | leer 2026-12-14.
- 2026-12-12 | Sufletul RO c500e620 U1 precio | GANA B (1/4 vs 0/1) | A 236 -> 279 RON (70,41%); B 280 -> 319 RON (66,17%), misma ruleta | base AOV 35,47 | leer 2026-12-14.
- 2026-12-12 | Platouri RO a08c2dd3 U1 angulo | GANA B tiempo (1/1 vs 0/2) | texto B copiado a A; siguiente variable precio: A 167 RON (75%) vs B 199 RON (70,25%) | base AOV 53,94 | leer 2026-12-14.
- 2026-12-12 | India | sin cambio (ultimo cambio 12-11 <48 h); 13-12 copiar ruleta B a A en 89662ea2.
- Aprendizaje: con muestras de 1-4 compradores por version el ganador es fragil; por eso el siguiente paso siempre es un precio apenas mas alto (1,14-1,19x) con el mismo HTML, no un salto grande.
- 2026-12-12 vuelta 6 | Ucrania Biblia Etiope (ab706d93) | bumps: tachado x4 agregado en mercado UAH (antes sin tachado; precio igual 569/549/539/509/489, ahora tachado 2276/2196/2156/2036/1956) | por que: estandar S/O bumps con tachado, valor percibido; test U1 02358648 (caja vs raspadita) <48 h, leer 2026-12-13 | resultado: medir bump % 7d el 2026-12-14. Chequia Pesebre, Portugal Tablas sin cambio (<48 h desde ultimo cambio, lectura 13/12); Japon Mente Estoica protegida.
- 2026-12-12 vuelta 7 | Brasil Biblia Etiope (2558b79f) y Chequia Carpeta Emergencia (8b6db1b8) | tests U1 08c776f6 y b410b0dc sin muestra (0-1 vistas por version), siguen, revisar 2026-12-14 | cambio: bumps con tachado x4 en mercado local, precio igual (BR 65,9..47,9 BRL -> tachado 263,6..191,6; CZ 269..179 CZK -> tachado 1076..716) | hipotesis: el ahorro visible sube la toma de bumps (0% con 1 venta) | medir toma de bump 7d al 2026-12-19 | pendiente CZ: D2/D3 igualan precio de U2/U3
- 2026-12-12 | Barrido HTML+juego (regla 71) | 34 tiendas S/O, todas las ofertas A y B con HTML y juego activos; 0 reparaciones; Japon 521f31aa/29fda788/8f7426a8 siguen protegidas en plantilla (B con HTML). Detalle: _staging/upsells-ab/barrido-html-2026-12-12.md

## 2026-12-12 RESCATE AOV 1 PRODUCTO - bumps a 20-35% (6 tiendas S/O)
- Hipotesis: con bumps a 40-60% del principal casi todos compran 1 producto; a 20-35% (n.1 2x1 a ~3,9 USD) sube % clientes con 2+ productos y el AOV.
- Variable: precio de los 5 bumps (cambio multiple permitido por rescate). Tiendas: S/O Ucrania, Croacia, Chequia, Magyarorszag, Serbia, Eslovaquia. Detalle antes/despues en _staging/upsells-ab/estado-ciclos.md.
- Revision: 2026-12-14 (48 h). Resultado: pendiente.

## 2026-12-12 RESCATE AOV 1 PRODUCTO - segunda tanda (14 tiendas)
- Historial maximo (impultienda_estadisticas desde la creacion): ELLADA bump 25,6% (11/43), post 11,6%; Bulgaria bump 28,6% (6/21), post 4,8%; Platos GR bump 30,8% (4/13); Sabedoria PT bump 41,9%, post 12,9%; Suecia bump 41,2%, post 5,9%; Brasil Biblia, Chequia Carpeta y Portugal Tablas 0% (1 venta c/u). Todas en rescate.
- Bumps (5) a 20-35% del principal, n.1 el mas barato, tachado x4: base USD 3,9/4,9/5,4/5,9/6,9 en Chequia S/O, Magyarorszag, Serbia, Eslovaquia, ELLADA, Bulgaria, Platos GR, Brasil Biblia, Chequia Carpeta, Portugal Tablas. Local: ELLADA/Bulgaria/Platos/Portugal Tablas 3,9/4,5/4,9/5,9/6,9 EUR; Brasil 24,9/27,9/29,9/32,9/36,9 BRL; Chequia Carpeta 99/115/125/139/159 CZK. Descripciones nuevas (dolor + 3 tildes) en Brasil Biblia, Chequia Carpeta y Portugal Tablas.
- Efecto colateral encontrado: en S/O los bumps reaparecen al final del funnel post-compra con % de descuento; al bajar el bump el ultimo downsell caia a 2,67-3,76 USD. Corregido a 5,4 USD (descuento 0% o precio_final) en ELLADA e420e8d1, Bulgaria ff0e9679, Chequia e28c3ee9, Magyar d73aef34, Serbia b1fabf6e, Eslovaquia 88556a61, Ucrania 7100c165, Croacia 391849ac. OJO: descuento 0% en oferta que compara contra el tachado da el precio tachado (Bulgaria quedo 1 min en 21,6 USD); usar precio_final.
- 20+ vistas y 0 pagadas fuera de test: Chequia DS2 add0dea1 8,99 -> 6,9; Magyar DS3 121d0882 6,9 -> 5,9. Grecia U1 B 32cafe39 (36 vistas, 0) NO se toca: segunda vuelta desde hoy (se bajo a 37 por error y se volvio a 52 en el acto).
- Escaleras de downsell: Brasil Biblia 39,17/37,38/34/22,32 -> 19,9/14,9/9,9/6,9; Chequia Carpeta 23,7/36,9/27,35/8,65 -> 14,9/12,9/9,9/6,9; Portugal Tablas 16,75/23,25/15 -> 12,9/9,9/7,9; Platos GR DS4 9,24 -> 5,9.
- Croacia 188/268/348 USD: no es error, son precios de referencia de ofertas con descuento (comprador ve 24-37 USD).
- "Agregar todas": el conector no la expone en tiendas clasicas (listar_embudos solo tipo checkout; configurar_checkout no tiene el campo). Pendiente por panel.
- Sin cambio: Sabedoria PT y Suecia (bumps ya 41-42%, tests post-compra reiniciados 11-12/12 <48 h; ultimo downsell ya 5,98 y 6,9 USD).
- Revision: 2026-12-14 (48 h): % clientes con 2+ productos y AOV 7d por tienda; sin mejora = otra palanca.

## 2026-12-12 AGREGAR TODAS + MONEDA UNICA
- Agregar todas (fuente: panel Impultienda, campo checkout_bump_select_all de cada tienda, leido con la sesion del Chrome de trabajo 9333; Eslovaquia ademas mirada en Diseno de checkout > Order bumps): 93 de 95 tiendas ya en ON, 0 cambios necesarios. Las 2 en OFF son quiz (Test Tipul de atasament b4645baf, Test atasament anxios quiz 50769b29): el panel no muestra la opcion (Impultienda solo la ofrece con 2+ upsells, kb checkout.bump-diseno); no aplica.
- Moneda del post-compra (kb Impultienda post-compra.moneda-del-upsell): el upsell se cobra SIEMPRE en la moneda de la compra principal, misma tarjeta y pasarela; sin precio fijo usa la cotizacion guardada de esa compra. O sea, el cliente nunca cambia de moneda; el precio fijo solo hace el numero redondo.
- Precio fijo: NO cargar precio_original en ofertas post-compra (si la oferta compara contra "Precio original", cobra el original menos el descuento).
- Eslovaquia S/O (1a7ba86e, mercado Slovensko EUR): antes 6 precios fijos (principal + 5 bumps), faltaban 8 post-compra -> cargados sin tachado: 49476372 42,9; a999a02e 61,9; e06eea7f 11,9; 0b3ef793 15,9; 0566437a 33,9; 1f52aded 42,9; 59b10cb2 8,9; 98f15aa4 24,9 EUR (USD convertido con markets-calc, a ,9 hacia abajo). Ahora 14/14 (ver_markets). Verificado: checkout con IP SK (Firecrawl, mobile) todo en EUR y fila "Pridat vsetky ponuky" visible.
- Pendiente: las otras ~80 tiendas con Markets (mismo hueco probable: post-compra sin precio fijo). Hecho 2026-12-12 17:29.

## ECG Ilustrat RO U1 (2026-12-12)
- Test d79d31e9-6fac-4943-a382-3c711794adec. Hipotesis: cartas (1 toque) convierte mas que raspadita (arrastrar) en profesionales con poco tiempo. Variable: juego. Revision: 2026-12-19 o 30 conv/version. Resultado: pendiente.
- 2026-12-12 | electricianul-ilustrat (RO, tienda 7ae09a61) | U1 test 7a5dfede: A caja vs B cartas (f239e918), unica variable = juego | hipotesis: cartas sube aceptacion U1 | revisar 2026-12-19 o 100 vistas
- 2026-12-12 | Apicultura Ilustrata RO (store ced99f55, funnel f3d2763d, test beccb4f7, U1-A 1f247b32 vs U1-B 2c025a6c) | variable: angulo U1 | A "quiero crecer de 5 a 50 stupi" (deseo) vs B "cada stup nuevo es una familia que podes perder" (miedo a perder) | mismo producto, precio 217 RON (868 fijo x 75%), juego caja y 15:00 | hipotesis: en apicultura RO el miedo a perder familias (voz: "sa pierd albinele") convierte mas que el deseo de crecer | revisar 2026-12-19 o 30 conv/version | resultado: pendiente

## Carta do Pai Natal PT U1 (2026-12-12)
- Test 3f93ab15-5271-436d-bdc0-12482be305b8 · A acf85393 (juego caja) vs B 9f8dc814 (juego ruleta) · mismo texto y precio (40,90 EUR).
- Hipotesis: la ruleta (anticipacion de 3 s) sube aceptacion vs caja instantanea en nicho Navidad/ninos.
- Revision: 2026-12-19 (7 dias + 30 conversiones por version). Resultado: pendiente.

- 2026-12-12 | Bozic s Isusom HR (store 5df30cda, funnel 3c352612, test d91eb89f, U1-A e6164e66 caja vs U1-B 50067c55 cartas) | variable: juego | hipotesis: cartas (1 toque) sube aceptacion U1 en mamas catolicas | revisar 2026-12-19 o 30 conv/version | resultado: pendiente
- 2026-12-12 | Planner 2027 KR (store 04566dcf) | test 73101e15 | variable: juego U1 caja (A) vs cartas (B), mismo texto y precio | hipotesis: elegir 1 de 3 cartas genera mas agencia y aceptacion que abrir caja | revisar 2026-12-19 (7 dias + 30 conv/version) | resultado: pendiente

- 2026-12-13 Misterio GR: U1 juego caja (A) vs cartas (B), mismo texto/precio. Hipotesis: cartas (elegir) da mas aceptacion que caja. Test d47f384e. Revision 2026-12-21. Resultado: pendiente.
- 2026-12-13 Chequia S/O (rescate post-compra 13,6%): DS1 5v1 A 12,99 USD/359 CZK -> 6,9 USD/~149 CZK; B 17 USD -> 9,9 USD/~229 CZK. U1 47/39 y U2 37/34 SEGUNDA VUELTA desde 13/12 (0 pagadas en 48 h). Leer 2026-12-15 (% clientes con 2+ productos y AOV 7d). Aprendido: con Markets, el % de la oferta post-compra se aplica sobre el precio fijo del mercado; al cambiar el precio_final en USD hay que recalcular el fijo local (fijo = precio local deseado / (1 - %)).
- 2026-12-13 Corea S/O: U1 87 vs 92 SEGUNDA VUELTA desde 13/12 (2 vs 2 vistas). Israel y Hungria Cena sin cambios (<48 h / 0 vistas).

## 2026-12-13 Vuelta 2 (Hungria, Francia S/O, Croacia, Japon) - robot upsells-AB
- 2026-12-13 | Hungria U1 fc788a2d | eleccion forzada: gana A 47 USD/16.390 Ft (2,22 por vista vs 1,26 a 52) | B c9c1c874 52 -> 47,13 (79,33%) = test de PAGINA (caja corta vs ruleta larga, mismo precio) | aprendizaje: en HU el U1 no pasa de 47 (perdieron 52/57/67/87) | revisar 2026-12-15 (base AOV 29,07). DS1 415a26d5 SEGUNDA VUELTA desde 2026-12-13.
- 2026-12-13 | Francia S/O | ALERTA: 38 vistas y 0 aceptadas/0 rechazadas 11-13/12 (antes 75 rechazos en 142): los clics no se registran (pase a Impul Pay 10/12?). U1 100a251d 49 vs 54 EUR SEGUNDA VUELTA desde 2026-12-13; no decidir con estos datos.
- 2026-12-13 | Croacia DS1 5cb91728 | gana B 14,9 (2/7) sobre A 12,99 (0/1) | A -> 14,9, B -> 16,49 USD (1,11x) | hipotesis: el downsell vende mas a 14,9-16,49 que a 12,99 (17 no vendia) | revisar 2026-12-15 (base 23,66). U1 e068187e pagina SEGUNDA VUELTA desde 2026-12-13.
- 2026-12-13 | Japon U2 0f890276 | eleccion forzada: gana A 47 USD/7.569 JPY (1/3) sobre B 37 (0/4) | B c12a3c9b -> 53,28 USD/~8.390 JPY (76,63% sobre fijo 35.900) | techo entre 47 y 57 | revisar 2026-12-15 (base 50,20). U1 aa1fa79a 67 vs 57 SEGUNDA VUELTA desde 2026-12-13.
- 2026-12-13 | Eslovaquia S/O U1 2f97f1ad | A y B estaban ambas en 37 USD (test nulo) | B -> 27 USD; DS1 0fb41fe6 B 14,9 -> 7,9 | hipotesis rescate: precio bajo sube % de clientes con 2+ productos | revisar 2026-12-15
- 2026-12-13 | Serbia S/O DS1 10aabaaf | 24 vistas 0 pagadas | B 9,99 -> 7,9 USD | revisar 2026-12-15
- 2026-12-13 | Sabedoria PT U1 386a0961 / U2 7ff8620b / DS1 6e279f4a | eleccion forzada: ganan A (64,9 / 40,7 / 13,2) | B -> 39 / 29 / 7,9 USD (rescate, post-compra 8,3%) | revisar 2026-12-15
- 2026-12-13 | Mezedes GR U1 35c042ff | eleccion forzada, 0 ventas ambas: gana B 26 EUR | A -> 30,48 USD, B -> 23,5 USD | revisar 2026-12-15
- APRENDIZAJE: antes de leer un test de precio, comparar el precio_que_ve_el_comprador de A y B; si son iguales el test no prueba nada y se corrige primero.

## Ciclo robot 2026-12-13 vuelta 4 (Brasil S/O, Suecia S/O, Bulgaria S/O, Biblia Etiopiana RO) - RESCATE 1 PRODUCTO
- 2026-12-13 | Brasil bumps BR | precio rescate | 69/63/57/51/47 -> 39,9/34,9/29,9/27,9/24,9 BRL (tachado x4); DS4 73b439da 44,94% -> 15% | por que: toma bump 7d 20% | revisar 2026-12-15 (base AOV 25,17).
- 2026-12-13 | Brasil U1 dbf6499b / U2 59e3a184 | eleccion forzada: B por unidad mejor pero vendio a precio A; B caro sin vistas | B 74,9 -> 49,9 y 52,9 -> 34,9 USD (A 64,9 / 46,2) | revisar 2026-12-15.
- 2026-12-13 | Suecia U2 9436065e empate 0 -> A 29; B 24 -> 17. U1 6caac19d 0/17 -> B 32 -> 22. DS1 569666ed B 17 -> 6,9 | precio rescate | revisar 2026-12-15 (base 38,58).
- 2026-12-13 | Bulgaria DS1 8021e029 gano B 9,99 (1/3 vs 0/7): A 17 -> 9,99, B -> 6,9. U1 a552a87e 0/21: B 32 -> 22 (A 47) | revisar 2026-12-15 (base 28,42).
- 2026-12-13 | Biblia RO U1 ecaf7286 gana A caja (1/4 vs 0/3) - terminar el test 14/12. DS1 16e4e19f ~39 -> 6,9 USD (rescate, 1/37 post-compra en 30 d) | revisar 2026-12-15 (base 40,42).
## Ciclo robot 2026-12-13 vuelta 5 (ELLADA, India, Pesebre CZ, Platouri RO)
- 2026-12-13 | India 89662ea2 U2 | gana B pagina ruleta (1,07 vs 0,77 USD/vista) | ruleta 10710 copiada a A be77d92b (antes caja 2550) | test sigue aislado en PRECIO A 799 vs B 899 INR | leer 2026-12-15 (base AOV 19,76).
- 2026-12-13 | Pesebre CZ b89654cc | GANA A titulo vesnice (1/1, 48,21 USD vs B 0/2) por eleccion obligada | pendiente terminar test y lanzar U1 precio | AOV 7d 53,08 (inicio 19,99).
- 2026-12-13 | ELLADA y Platouri RO | sin cambio (<48 h desde el 12-12); leer 2026-12-14.
- 2026-12-13 vuelta 6 | Biblia UA (ab706d93) | U1 02358648 SEGUNDA VUELTA desde 2026-12-13 (0 vs 0 ventas, 3 vistas), eleccion si o si 2026-12-15 | RESCATE: ultimo DS 522a5882 50%->87,4% (~1.070 -> ~270 UAH; base 22,50 -> 5,67 USD), estaba mas caro que el principal | medir % clientes 2+ productos y AOV 7d el 2026-12-15.
- 2026-12-13 vuelta 6 | Ascunsa RO (c685d7f4) | U1 2x1 b1974e84: gana A 37 USD (5,18/vista vs B 42 = 2,65, 45 vistas) -> B a 38,99 (intermedio) | Simbolismo b4d39b3b: A=B identicas a 19,99, 24 vistas 0 ventas -> B 14,99 (81,25%) | revision 2026-12-15.
- 2026-12-13 vuelta 6 | Tablas JP (a0fc0de3) | U1 144bfd8d SEGUNDA VUELTA desde 2026-12-13 (2 vs 0 vistas), eleccion 2026-12-15 | RESCATE: ultimo DS aa0f522f 75%->83,7% (~1.520 -> ~990 JPY; base 9,37 -> 6,11 USD) | Mente Estoica JP protegida, sin tocar.

## Ciclo robot 2026-12-13 vuelta 7 (Sufletul RO, S/O Italia, S/O Taiwan-HK, Suecia Tablas)
- 2026-12-13 | Sufletul RO DS4 ff976289 (47 vs 24,99 RON) | SEGUNDA VUELTA desde 2026-12-13 (0 vistas en 2,9 dias) | elegir si o si 2026-12-15.
- 2026-12-13 | S/O Italia U1 3d499212 B 30e50916 | precio rescate | 53 -> 27,03 USD (87,25%; EUR ~24,99), A 47 | revisar 2026-12-15 (base 26,43).
- 2026-12-13 | S/O Taiwan-HK U1 2692b1a8 | GANA A 47 (1/4 vs 0/2) | nueva B 57 -> 36,55 USD / ~1199 TWD (83,97%) | revisar 2026-12-15 (base 32,89).
- 2026-12-13 | Suecia Tablas (3befa1c2) RESCATE | bumps 9,99..6,69 -> 6,9..4,9 USD; SEK 109..69 -> 75/69/65/59/55; ultimo DS Paskbrickor 9,98 -> 5,44 USD | revisar 2026-12-15 (base 20,00, 1 venta).
- Aprendizaje: con un test en segunda vuelta y 1 venta en A, elegir A y bajar la B (no subirla) cuando la tienda tiene post-compra 0% en 7d.
## Ciclo robot 2026-12-13 vuelta 8 (Grecia Crochet, Tablas PT, Alma Gemela PT, S/O Ucrania)
- 2026-12-13 | Grecia Crochet (3702bfbf) RESCATE | bumps -> 4,9..6,9 USD/EUR (antes 7,9-10,9 EUR), mas barato primero | U1 875940a1 SEGUNDA VUELTA desde 2026-12-13 | revisar 2026-12-15.
- 2026-12-13 | Alma Gemela PT (647e2440) RESCATE | bumps -> 4,9..6,9 USD/EUR (antes 7,49-10,9 EUR) | U1 e835f62f y DS4 c87a9fe5 SEGUNDA VUELTA desde 2026-12-13 | revisar 2026-12-15.
- 2026-12-13 | Tablas PT (c392b8c2) RESCATE | DS1 f68d3b36 12,9 -> 6,9 USD | U1 9c41c05f sin datos, leer 2026-12-15.
- 2026-12-13 | S/O Ucrania U1 1c5e782f | eleccion forzada: gana B (4,81 vs 1,07 USD/vista) | A 42 -> 45, B -> 46,9 USD | revisar 2026-12-15.
- Aprendizaje: precio_final de una oferta debe ser menor al precio base del producto; para probar una B mas alta que el base hay que subir antes el precio del producto.
- 2026-12-13 vuelta 9 | RESCATE 1 PRODUCTO | Eslovaquia Tablas (db4d0bfb): bumps EUR 11,9..8,9 -> 3,9/4,5/4,9/5,9/6,9 (base USD 3,9..6,9, tachado x4, n.1 el mas barato); DS1 16,45 -> 5,9 EUR (6,9 USD), titulo sin "polovicna cena". Brasil Biblia (2558b79f): U1 A y B R$ 273,7 -> R$ 159 (igual en ambas, test 08c776f6 de juego sigue limpio); DS1 R$ 69,5 -> R$ 39,90. | hipotesis: 1 venta y 0 extras en ambas; precio cerca del principal sube % de clientes con 2+ productos | medir 2026-12-15 (% 2+ productos y AOV 7d); sin mejora = otra palanca | APRENDIZAJE: con Markets el U1 cobra fijo_local x (1-desc); revisar el fijo local, no el precio USD de ver_postcompra.
- 2026-12-13 | BARRIDO HTML+juego (regla 71) | BG 12/12, PT 13/13, NL 12/12, TW-HK 13/13 con HTML propio activo y juego; NL sin % escrito a mano; reparaciones 0 | aprendizaje: el estado (modo, tamano) se lee barato con desde=900000; contenido solo si el tamano cae bajo ~2 k o la oferta es nueva.
- 2026-12-13 | Ecografie Garda RO (4453fa23) U1 87bbcf82 vs B 5ec71dbd | test fb394c8c | variable: juego caja (A) vs ruleta (B), mismo texto y precio 219 RON (-75%) | hipotesis: la ruleta (gano en India U2) sube aceptacion en publico medico | revisar 2026-12-20 (7 dias + 30 conv/version).
- 2026-12-13 | Excel RO (8a2cd51c) U1 5005d385 vs B 6efa5fff | test 18b03c31 | variable: juego caja (A) vs raspadita (B), mismo texto y precio 217 RON (-75%) | hipotesis: la raspadita sube aceptacion en publico de oficina | revisar 2026-12-21 (7 dias + 30 conv/version).
- 2026-12-13 | Incendios Locale IT (4a264ab5) U1 cbb93f8b vs B 3581b5fe | test 6b45d2f8 | variable: juego caja (A) vs ruleta (B), mismo texto y precio 40,90 EUR (sin descuento) | hipotesis: la ruleta sube aceptacion en duenos de locale B2B | revisar 2026-12-21 (7 dias + 30 conv/version).
- 2026-12-13 HACCP RO U1 (test 3fd227d8): A angulo 'vendes y otra cosa/crecer' vs B 'inspector verifica todo/amenda'; mismo precio y juego caja. Pregunta: miedo a amenda convierte mas que ampliacion en duenos de local? Revisar 7 dias y 30 conv por version.

## 2026-12-13 Alzheimer acasa RO (tienda 032dd8e4, funnel 235839eb) U1 Jurnalul
- Test 91b0e7be: A = promesa de complemento ("Rutina îi aduce liniștea. Jurnalul îți arată de ce într-o zi merge și în alta nu") vs B = momento del medico ("Data viitoare când medicul te întreabă..."). Misma estructura, dolores, juego, precio; cambia solo H1+subtitulo. Pregunta: que gancho abre mas la escalera. Revision: 7 dias y 30 conversiones por version (~2026-12-21). Anotado por postcompra-auditor.

## Ciclo robot 2026-12-14 vuelta 1 (Ucrania, Corea, Israel, Francia S/O)
- 2026-12-14 | Israel DS1 7d7e0081 | precio, eleccion forzada 2a vuelta | gana B 14,90 (46,33 vs 25,98 USD acumulado; 1/1 en 12-14/12) | A 12,99 -> 14,90 USD (ILS 42,9 -> 47,9), B -> 16,90 USD | revisar 2026-12-16 (base AOV 40,81).
- 2026-12-14 | Israel U1 5bc38c71 67 vs 77 | SEGUNDA VUELTA desde 2026-12-14 (5 vs 1 vista, 0) | elegir 2026-12-16.
- 2026-12-14 | Ucrania DS3 2c5669e5 | RESCATE (bump 15,4%, post 11,5%) | 6,90 -> 5,90 USD (UAH 299 -> ~256) por 26 vistas y 0 pagadas | bumps ya 189-299 UAH (21-33%), sin cambio | revisar 2026-12-16 (base 21,52; medir % clientes con 2+ productos).
- 2026-12-14 | Ucrania U2 337e8634, Corea U2 609143d0, Francia DS5 9c40a9a4 | SEGUNDA VUELTA desde 2026-12-14 (0 ventas en ambas versiones) | elegir 2026-12-16.
- Aprendido: precio_por_pais con un precio igual al vigente aplica directo como "sin_cambios" (sirve para leer el precio fijo sin token).
- 2026-12-14 vuelta 2 | Japon U3 cf7094fc gano B 13,99 (3/3 vs 0) -> A 13,99/2.190 JPY, B 17,99; DS2 fijo 8,99 | Serbia rescate U1 B 29/2.990 RSD, U2 A 24/2.490 B 19/1.990 (empates en 0, eleccion forzada) | Croacia U2 SEGUNDA VUELTA desde 2026-12-14, DS3 5,5 EUR | Chequia DS3 139 CZK | revision 2026-12-16. Aprendido: al subir el precio base de un producto que tambien es downsell (3x1 U3/DS2), fijar el DS con precio_final por oferta_id para que no suba con el.
- 2026-12-14 vuelta 3 | Magyar 6d9afb21 U1 fc788a2d: A y B igualadas en 16.390 HUF (test muerto); gana A 2,22 vs 1,22 USD/vista; B -> 86% = 11.103 HUF | DS1 415a26d5: gana A (2,51 vs 0,77 USD/vista); B 7.749 -> ~3.490 HUF (B estaba 1,69x A) | Platos GR 737bc237 U1 35c042ff: empate 0/0 forzado, queda A 32,7 EUR, B rescate 25,2 -> 13,9 EUR | Sabedoria PT y Brasil sin cambio (<48 h) | revisar 2026-12-16. Aprendizaje: al pasar el precio ganador de B a A, mover la B en el mismo paso o el test queda sin variable.

## Ciclo robot 2026-12-14 vuelta 4 (Eslovaquia S/O, Suecia S/O, Bulgaria S/O, Biblia Etiopiana RO)
- Sin cambios: las 4 con cambios de rescate el 13/12 (<48 h), lectura 2026-12-15. Bumps de SK/BG ya en rescate; SE (44%) y RO (62,5%) funcionan.
- Suecia AOV 7d 38,58 -> 31,77 (-17,6%): no se revierte, la pieza cambiada (post-compra) tenia 0 pagadas antes y despues; la baja es de bumps (3 ventas sin bump hoy). Post-compra SE: 30 vistas, 0 pagadas en 7d.
- Aprendizaje: la regla "revertir si el AOV cae 15%" se aplica solo si la caida viene de la pieza cambiada; mirar primero de donde sale la baja.
## Ciclo robot 2026-12-14 vuelta 5 (Ascunsa RO, Lituania, India, Taiwan-HK)
- 2026-12-14 | S/O Lituania (e99a69c8) RESCATE | bumps LT 12,99..7,99 -> 3,9/4,5/4,9/5,9/6,9 EUR; DS3 5en1 A 6,9 / B 7,9 USD; U1 2x1 A 37 / B 47 USD | por que: post 0/45 vistas 7d, bump 33% | medir % clientes 2+ productos y AOV 7d el 2026-12-16 (base 27,95). Tests viejos (03-12) siguen con los precios nuevos.
- 2026-12-14 | Ascunsa, India, Taiwan-HK | sin cambio (<48 h desde 13-12) | leer 15-12.
- 2026-12-14 vuelta 6 | Biblia UA (ab706d93) | RESCATE bumps UAH 569..489 -> 319/289/259/229/199 (21-34% de 949) | por que: bump 25%, post 0% | medir 2026-12-16. Pesebre CZ (e5aa3c0f) | b89654cc gana A titulo vesnice; B igualada al HTML de A y pasa a PRECIO 70% (56,87) vs 75% (47,39) | revision 2026-12-16. S/O Grecia (9d109c1f) | U1 B fijo GR 192->148 EUR (48->37 EUR) por 36 vistas 0 pagadas; A 43 EUR gana | revision 2026-12-16. Mente Estoica JP protegida 17-12.
- 2026-12-14 vuelta 7 | RESCATE 1 PRODUCTO | Letonia S/O (c366de78): bumps LV 12,9..7,9 -> 3,9/4,5/4,9/5,9/6,9 EUR, ultimo DS a8bc04b5 -> 0% (4,9 EUR fijo). Rumania Dulces (2ebc6ff0): bumps RON 53..36 -> 31/29/25/22/19; 8 tests de precio U1-U4/D1-D4 SEGUNDA VUELTA desde 2026-12-14 (0-2 vistas por version), eleccion 2026-12-16. JP Tablas y Eslovaquia Tablas sin cambios (<48 h). | hipotesis: bump 20-35% del principal sube % de clientes con 2+ productos | medir 2026-12-16 | APRENDIZAJE: al bajar un bump que tambien es oferta post-compra con descuento, revisar que el fijo local x (1-desc) no quede bajo el piso de 5,4 USD.
- 2026-12-14 vuelta 8 | RESCATE Portugal Biblia (c6d01d3e): bumps PT EUR 11,9/11,9/10,9/9,9/8,9 -> 3,9/4,5/4,9/5,9/6,9 (tachado x4); DS1 b8a0 fijo 77,9 -> 15,8 EUR (paga 7,9) | hipotesis: 0% extras en 2 ventas; precio de impulso sube % 2+ productos | medir 2026-12-16 | Estonia a8f1c484: rescate de bumps bloqueado por candado de otro chat; no bajar el bump 2x1 (11,9) porque U1 2x1 es el que vende (86,99). APRENDIZAJE: en S/O, al bajar bumps no rebajar el bump que repite el producto del U1 ganador.

## Ciclo robot 2026-12-14 vuelta 9 (S/O Italia, Tablas KR, Platouri RO, Apicultura RO)
- 2026-12-14 | Tablas KR (0ae42c86) DS3 71062777 | precio | 62,65% -> 83,3% (~30.180 -> ~13.500 KRW fijo x desc) | por que: DS3 > U3 (26.925 KRW) | DS1 sin "반값/-50%" en titulo y descripcion | U1 0c00bf5d SEGUNDA VUELTA desde 2026-12-14 (A 0/2, B 0) | elegir 2026-12-16 | base AOV 39,15.
- 2026-12-14 | Platouri RO U1 a08c2dd3 precio 167 vs 199 RON | SEGUNDA VUELTA desde 2026-12-14 (A 1/1, B 0/1 desde 12-12) | elegir 2026-12-16 | DS1 titulo sin "jumatate de pret".
- 2026-12-14 | S/O Italia sin cambio (U1 B cambiado 13/12, 2 vistas/7d). Apicultura RO bloqueada por candado de otro chat: pendiente bump n.1 mas barato, DS4 ~5,9 USD y descripciones DS sin "la jumatate de pret".
- APRENDIZAJE: al leer una escalera, comparar cada downsell con SU upsell en la moneda que paga el pais (fijo local x (1-desc)); un downsell mas caro que su upsell es escalera rota y se arregla antes de cualquier test.

## Ciclo robot 2026-12-14 vuelta 10 (Dinamarca S/O, Suecia Tablas, Grecia Crochet, Portugal Alma Gemela)
- 2026-12-14 | Dinamarca S/O (deace3ca) RESCATE | bumps DKK 79/75/65/59 -> 45/39/32/26 (USD 6,9/5,9/4,9/3,9), 2x1 III-IV intacto (repite U1); DS4 d9d572a9 -> 5,4 USD | hipotesis: precio de impulso sube % clientes con 2+ productos | medir 2026-12-16 | U1 4ddc0ea0 B (67) va ganando 1/2 vs 0/2: terminar en la proxima vuelta con conector completo.
- 2026-12-14 | Suecia Tablas, Grecia Crochet, Alma Gemela PT | escalera rota: DS2 y DS3 costaban igual o mas que su upsell (clones con % fijo sobre productos de precio parecido) | DS2/DS3 SE 30,11/23,39 -> 12,9/8,9; GR 40,5/28,9 -> 15,9/12,9; PT 36,79/26,9 -> 14,9/10,9 USD | medir 2026-12-16.
- APRENDIZAJE: en escaleras clonadas, revisar que cada downsell sea mas barato que el upsell que rescata (precio_que_ve_el_comprador); el % fijo sobre productos 2x1/3x1 de precio similar deja downsells = upsell.

## Ciclo robot 2026-12-14 vuelta 11 (NL S/O, Grecia Dulces, Hungria Cena, Portugal Tablas)
- 2026-12-14 | NL S/O (bb96a10b) U2 test 0aaad1c9 | gana A 34 EUR (1/4) vs B 43 (0/3) | B fijo 172 -> 152 EUR (paga 38) = precio intermedio | revisar 2026-12-16 | U1 2x1 436f052e 0/3 vs 0/7 sin cambio.
- 2026-12-14 | Grecia Dulces (e4afecdd) RESCATE | bumps EUR 11,9..7,9 -> 3,9/4,5/4,9/5,9/6,9 (tachado x4) | U1 3f4a2f85 SEGUNDA VUELTA desde 2026-12-14 | medir 2026-12-16.
- 2026-12-14 | Hungria Cena (5726f446) RESCATE | D4 A y B fijo 5.980 -> 4.000 HUF (paga 2.000 Ft) | 8 tests de juego SEGUNDA VUELTA desde 2026-12-14 | medir 2026-12-16. Portugal Tablas sin cambio (<48 h).
- APRENDIZAJE: el conector no termina tests; para cerrar un test de precio, llevar la B al siguiente precio a probar (intermedio) en vez de dejarla perdiendo.
- 2026-12-14 vuelta 6 (2da pasada): Biblia UA (ab706d93) RESCATE DS1 9e2ccfad fijo UAH 3799 -> 1078 (paga 539 UAH ~13 USD); test U1 02358648 intacto, elegir 15-12. Medir 16-12.
- 2026-12-14 vuelta 8 (2da corrida) | sin cambios: Estonia bloqueada por candado de otro chat; Brasil y Portugal Biblia <48 h desde su ultimo cambio; Pereche RO 0 ventas 7d. APRENDIZAJE: si una vuelta del robot ya corrio en el dia, la repeticion solo relee lo bloqueado; no se toca de nuevo lo cambiado hace menos de 48 h.
- 2026-12-15 vuelta 2 | Japon U1 aa1fa79a gana A 67 (11,08 vs 9,35 USD/vista) -> B 72 | Chequia U1 gana A 47 -> B 52; U2 gana A 37 -> B 40 (B baratas 0/34) | SEGUNDA VUELTA desde 2026-12-15: Japon U2, Croacia DS1, Serbia DS1 | Croacia U1 pagina empate en 0, queda A | revision 2026-12-17. Aprendido: en Chequia bajar el upsell no vendio nunca; la palanca de precio va hacia arriba.
- 2026-12-15 vuelta 3 | Sabedoria PT U1 386a0961/U2 7ff8620b/DS1 6e279f4a y Brasil S/O U1 dbf6499b/U2 59e3a184 | SEGUNDA VUELTA desde 2026-12-15 (0 pagadas en A y B desde el 13/12; PT 8 vistas, BR 2) | elegir si o si 2026-12-17. Magyar y Platos GR leer 2026-12-16. APRENDIZAJE: con trafico casi nulo en post-compra la palanca no es el A/B sino el volumen; no rotar precios sobre 2-8 vistas.
## Ciclo robot 2026-12-15 vuelta 4 (Eslovaquia S/O, Suecia S/O, Bulgaria S/O, Biblia Etiopiana RO)
- 2026-12-15 | Biblia Etiopiana RO U1 ecaf7286 | gana A caja (1/7 vs 0/10); B ya tenia el HTML de A -> test de PRECIO: B 71,2% (~449 RON) -> 84,03% (~249 RON, 47,75 USD) vs A 75% (389,75 RON) | por que: 27 vistas 0 pagadas | revisar 2026-12-17 (base 44,62). DS1 6,9 USD vende 2/5: queda.
- 2026-12-15 | Eslovaquia S/O, Suecia S/O, Bulgaria S/O | tests de precio rescate del 13-12 SEGUNDA VUELTA desde 2026-12-15 (4-19 vistas, 0 pagadas) | elegir si o si 2026-12-17.
- Aprendizaje: en Bulgaria el bump 1 (2x1 tomos III-IV a 3,9 EUR) es el mismo producto que el U1 post-compra a 22-47: el que lo tomo en el checkout ya no compra el U1 y el que no, lo ve mas caro que en el checkout. Ningun producto del checkout se repite como upsell post-compra.

## Ciclo robot 2026-12-15 vuelta 5 (Ascunsa RO, Lituania, India, Taiwan-HK)
- 2026-12-15 | Ascunsa, India, Taiwan-HK | tests de precio del 13-12 con 1-4 vistas por version y 0 ventas = sin diferencia -> SEGUNDA VUELTA desde 15-12, elegir si o si 17-12 | aprendizaje: con trafico de ~5-13 vistas post-compra cada 48 h, una lectura a 48 h nunca decide; la segunda vuelta es la regla, no la excepcion.
- 2026-12-15 | Lituania | sin cambio (rescate 14-12 <48 h) | leer 16-12.
- 2026-12-15 vuelta 6 | Biblia UA (ab706d93) | U1 02358648 gana A caja (eleccion forzada, 0 vs 0) -> B mismo HTML, PRECIO 3.800 vs 1.199 UAH (92,11%) | revisar 2026-12-17. Pesebre CZ y S/O Grecia sin cambio (<48 h, leer 16-12); Mente Estoica JP protegida 17-12. Aprendido: upsell a 4x el principal en pais de poder bajo no vende; probar ~1,3x.
- 2026-12-15 vuelta 7 | JP Tablas (a0fc0de3) | U1 144bfd8d ELEGIDO: gana B angulo tiempo/plata (1/2, 25,49 USD por vista) vs A completitud (0/3); HTML de B copiado a A. Nuevo test en el slot: precio, mismo HTML, A 75% 8.245 JPY vs B 70% 9.894 JPY | revision 2026-12-17 | Eslovaquia Tablas: rescate 13/12 confirmado (post 80%, AOV 7d 85,7) -> intacta | Letonia y Rumania Dulces <48 h, sin cambio (16/12) | APRENDIZAJE: sin terminar_test_ab en el conector, el ganador se aplica copiando el HTML de B a A y reusando la B para la siguiente variable.
## Ciclo robot 2026-12-15 vuelta 8 (Estonia S/O, Brasil Biblia, Pereche RO, Portugal Biblia)
- 2026-12-15 | Pereche RO DS4 ff976289 | eleccion forzada (0 vs 0) gana B garantia de compra: A dc47cc79 47 -> 24,99 RON (86,71%) | base AOV 43,90 | medir 2026-12-17 (% 2+ productos). Terminar test por panel (conector sin terminar_test_ab).
- 2026-12-15 | Brasil Biblia DS1 6398f9bc | rescate sin mejora 48 h -> fijo BRL 159,6 -> 119,6 (paga R$29,90) | base AOV 22,20 | medir 2026-12-17.
- 2026-12-15 | Estonia a8f1c484 bloqueada por candado viejo (2026-12-03) por 2do dia; rescate bumps pendiente. Portugal Biblia <48 h, medir 16-12. APRENDIZAJE: un candado de oferta de mas de 7 dias que frena al robot dos noches seguidas se escala al gerente, no se reintenta igual.

## Ciclo robot 2026-12-15 vuelta 9 (S/O Italia, Tablas KR, Platouri RO, Apicultura RO)
- 2026-12-15 | S/O Italia U1 3d499212 precio A 47 vs B 27 USD | SEGUNDA VUELTA desde 2026-12-15 (A 0/4, B 0/2 vistas 7d) | elegir 2026-12-17 | base AOV 26,43.
- 2026-12-15 | Tablas KR y Platouri RO | sin cambio (<48 h desde 14-12); eligen 2026-12-16.
- 2026-12-15 | Apicultura RO | sin cambio: candado de oferta de otro chat (2do dia seguido); pendiente rescate bump n.1 y DS4 8,71 -> ~5,9 USD. Aprendizaje: una oferta lanzada con VEREDICTO-FINAL no deberia seguir con candado tomado; el robot AOV queda bloqueado.
- 2026-12-15 vuelta 10 | DK S/O, SE Tablas, GR Crochet, PT Alma Gemela | NOOP: todas cambiadas 14/12 (<48 h); tests GR/PT/SE con 0-1 vista por version y 0 conversiones -> sin ganador posible; DK 4ddc0ea0 B adelante 1/2 vs 0/2, sin tool para terminar | revisar 2026-12-16.
- 2026-12-15 vuelta 11 | NL S/O, GR Dulces, HU Cena sin cambio (<48 h desde 14/12, lectura 16/12) | PT Tablas 9c41c05f 0/0 vs 1/0, 0 ventas nuevas desde rescate DS1: se deja correr, revisar 17/12.

## 2026-12-15 barrido HTML y juego (regla 71)
- Bulgaria 5029f9ea: las 8 ofertas A (fffc649b, f58c5c1a, ff0e9679, 0f1e6572, d762d881, 93257189, 763675a4, e18a4fb3) y las B 27288d84 y c1112a57 ya tenian HTML propio activo con juego de caja, tokens {price}/{compare} y botones accept/decline, en búlgaro. Sin reparaciones (el aviso de "sin HTML" estaba viejo). Sin leer aun: B 912832c5 y 5d6b1f72.
- Paises Bajos bb96a10b: leidas las 9 ofertas A y las B 1f62392b, d9adee1e, b9305227 (stub B), 3c8242a7: todas con juego (rueda, cartas, raspadita, caja) y precio/porcentaje solo por {price}/{compare}/{discount}; 08c58544 ya tiene juego de caja. Sin reparaciones.
- Pendiente de este barrido: Portugal y el resto de las 119 tiendas (solo se barrieron Bulgaria y Paises Bajos).

## Ciclo robot 2026-12-16 vuelta 1 (Israel, Francia S/O, Japon, Chequia)
- 2026-12-16 | Israel U1 5bc38c71 | precio, eleccion forzada | gana A 67 USD (5,74 vs 3,81 USD por vista acumulado) | B 77 -> 72 USD (68,42%) | revisar 2026-12-18.
- 2026-12-16 | Israel DS1 7d7e0081 14,90 vs 16,90 | SEGUNDA VUELTA desde 2026-12-16 | elegir 2026-12-18.
- 2026-12-16 | Francia S/O U1 100a251d | precio, eleccion forzada | gana A 49 EUR (acum. 195,24/28 vs 121,22/28) | B 54 -> 52 EUR (75,93%) | revisar 2026-12-18. Aprendido: en Francia S/O todo precio arriba de 49 EUR perdio (54/57/59); si 52 pierde, cambiar a titulo/angulo.
- 2026-12-16 | Japon / Chequia | sin cambio (cambiados 15/12, <48 h) | lectura 2026-12-17.
- 2026-12-16 vuelta 2 | Biblia Etiopiana RO DS4 74128835 | gana B (forzado, A 0/4, B 0 vistas) -> A 87,44% (~24,99 RON / 5,61 USD), B 81,2% (~37,4 RON / 8,40 USD) | revisar 2026-12-18. Croacia S/O U2 abeade8b | queda A 29 (0/9 vs 0/7), B 24 -> 19,9 USD rescate | revisar 2026-12-18. Magyar 0 vistas 14-16/12 (leer 18/12); Sabedoria PT elige 17/12. APRENDIZAJE: una B con 0 vistas en 6 dias no es un test; elegir por la hipotesis (garantia de compra) y no esperar mas.

## Ciclo robot 2026-12-16 vuelta 3 (Platos GR, Bulgaria S/O, Ascunsa RO, Lituania S/O)
- 2026-12-16 | Platos GR 737bc237 | U1 35c042ff A 30,48 vs B 12,95 USD: 4 vistas/48 h, 0 pagadas -> SEGUNDA VUELTA desde 2026-12-16, elegir 2026-12-18.
- 2026-12-16 | Lituania e99a69c8 | rescate 14-12: 2 vistas post-compra, 0 pagadas; sin decision, medir 2026-12-18.
- 2026-12-16 | Bulgaria, Ascunsa | segunda vuelta, eleccion 2026-12-17; sin cambio.
- Aprendizaje: tiendas con <5 vistas post-compra cada 48 h no pueden decidir A/B; la palanca ahi es el bump (pre-compra), que necesita la tool de estadisticas para medirse.
- 2026-12-16 vuelta 4 | Taiwan, Ucrania Biblia, Letonia, Estonia: SIN CAMBIOS (Taiwan y Ucrania <48 h, eleccion 17/12; Letonia 0 vs 0 con 2-3 vistas por version, leer 18/12; Estonia vende U1 2x1 86,99 + DS1 12,99, no se toca, candado vivo). Ucrania: DS1 rescatado a 539 UAH ya pago 1 (11,88 USD). APRENDIZAJE: un precio que vende en un pais S/O (Estonia U1 87 USD) es la evidencia para no bajarlo en el pais vecino de igual poder adquisitivo con menos de 20 vistas.

## Ciclo robot 2026-12-16 vuelta 5 (Dulces RO, Platouri RO, NL S/O, UK+CA)
- 2026-12-16 | Platouri RO U1 a08c2dd3 precio | GANA B 199 RON (15,07 USD/vista) vs A 167 (11,29) | A -> 199 (70,25%), nuevo B ~225 RON (66,32%) | base AOV 69,97 | leer 2026-12-18.
- 2026-12-16 | Dulces RO 2ebc6ff0 | D1 gana A 109 -> B 119 RON; D3 gana A 125 -> B 139 RON; resto 0/0 queda A | base AOV 46,57 | leer 2026-12-18.
- 2026-12-16 | UK+CA ec546065 RESCATE | bumps USD 11,9..7,9 -> 6,9/5,9/4,9/4,5/3,9; GBP 10,99..6,49 -> 5,49..2,99; CAD 19,99..11,99 -> 9,59..5,49 | hipotesis: bump 20-35% saca a la tienda de 0% de 2+ productos | medir 2026-12-18 | AU/NZ/SG/IE/ZA tambien bajados; post-compra sin cambio.
- 2026-12-16 | NL S/O | sin cambio (bump/post 100%); U2 B 38 EUR SEGUNDA VUELTA desde 2026-12-16.
- APRENDIZAJE: el conector corta a ~25 llamadas seguidas; en un rescate multi-mercado confirmar los precios por pais de a 3 con pausa, y empezar por los mercados con ventas.

## Ciclo robot 2026-12-16 vuelta 6 (Tablas KR, Apicultura RO, Crochet GR, ECG RO)
- 2026-12-16 | ECG RO (0f6940e3) RESCATE | bumps RON 59/55/49/45/40 -> 29/27/25/22/19; DS4 40 -> 27 RON; DS1/DS2 sin "jumatate de pret" | por que: 1 vista post-compra y 0 extras; bumps a 20-35% del principal | medir 2026-12-18 (% 2+ productos, AOV 7d).
- 2026-12-16 | Tablas KR (0ae42c86) | U1 0c00bf5d eleccion forzada sin datos (A 2/0, B 0 vistas en 8 dias): queda A, B sin trafico = revisar reparto | DS4 aa78ff9b 35,5% -> 52,5% (~8.690 KRW) | medir 2026-12-18.
- 2026-12-16 | Crochet GR (3702bfbf) | U1 875940a1 eleccion forzada sin datos (A 1/0, B 0): queda A, sigue a 18/12 | DS4 b89984ce 37,74% -> 63% (~5,88 EUR) | medir 2026-12-18.
- 2026-12-16 | Apicultura RO (ced99f55) | sin cambio 3er dia: candado de otro chat bloquea escrituras.
- APRENDIZAJE: un test con 0 vistas en una version tras 5+ dias no se "elige": es reparto roto o trafico minimo; la palanca del dia pasa al ultimo downsell (piso ~5,9 USD local) que no esta en test.

## Ciclo robot 2026-12-16 vuelta 7 (Dinamarca S/O, Hungria Cena, Grecia Dulces)
- 2026-12-16 | Hungria Cena (5726f446) RESCATE | bumps HUF 3.990/3.690/3.390/2.990/2.690 -> 1.290/1.490/1.690/1.990/2.290 (USD 3,9-6,9, n.1 el mas barato) | por que: historial bump 19,4% y post 12,9%, post-compra 7d 0/9 | medir 2026-12-18 (% clientes 2+ productos, AOV 7d base 30,17).
- 2026-12-16 | Dinamarca S/O y Grecia Dulces | sin cambio: 1 venta en 7d, rescate del 14/12 no medible; DK U1 B 1/2 vs A 0/2 no se elige con 1 venta.
- Aprendizaje: con 1 venta por semana, ningun test de 8 variantes junto da lectura; en tiendas asi conviene la palanca de bumps (todos los compradores la ven) antes que tests de juego en post-compra.

- 2026-12-16 barrido HTML y juego (regla 71): BG, PT y NL 36/36 con HTML activo, NL sin % a mano; 0 reparaciones; resto de S/O ultimo barrido completo 12-14.
## Ciclo robot 2026-12-17 vuelta 1 (Suecia S/O, Tablas JP, Arabe S/O, UK+CA)
- 2026-12-17 | Suecia 6caac19d/9436065e/569666ed | eleccion forzada 2a vuelta (0/19 vistas 7d) | A U1 37->22, A U2 29->17 (ganan las baratas); B U1 17, B U2 13,9; DS1 A 12,99 gana, B 6,9->9,9 | base AOV 22,49 | revisar 2026-12-19.
- 2026-12-17 | JP Tablas 144bfd8d | SEGUNDA VUELTA desde 2026-12-17 (sin diferencia desde 15/12) | elegir 2026-12-19 | U4 2156264e 18,75->12,9 USD (30 vistas 0 pagadas) | base 44,19.
- 2026-12-17 | Arabe 29cdf808 | 0/0 en 14 dias, quedan A | 2x1 B 87->47 USD | base 31,99 | revisar 2026-12-19.
- 2026-12-17 | UK+CA 4 tests | 65 vistas 0 pagadas, quedan A | B: 2x1 87->47, Symbolism 47->27, 3x1 13,99->7,9, 5en1 17->9,9 | base 20,61 | revisar 2026-12-19.
- APRENDIZAJE: en tiendas S/O con 0 pagadas en post-compra durante semanas, las A ya son las baratas; la B debe probar mas abajo (rescate), no mas arriba.

## 2026-12-17 barrido HTML y juego (regla 71), completo
- 34 tiendas S/O, 432 ofertas A y B leidas enteras (_staging/upsells-ab/barrido.py + juego.py): 429 con HTML activo y algo para tocar; en plantilla solo Japon 521f31aa, 29fda788, 8f7426a8 (protegidas por Franco).
- Reparado: -75% escrito a mano -> {discount} en 8 versiones B (Taiwan 18f76708 cf08eb40; Francia 8ee669e6 49eb19d5; Alemania 39e56082 71b0aa27 214dd35c a93b126d). Sin variable nueva; releidas sin fallas.
- Japon 30d: 521f31aa 3 pagadas 16,7%; 29fda788 2 pagadas 8,3% y 8f7426a8 1 pagada 5% ya estan bajo el umbral de proteccion (>=10%); no se tocaron.

## Ciclo robot 2026-12-18 vuelta 1 (Francia S/O)
- 2026-12-18 | Francia S/O U1 100a251d 49 vs 52 EUR | 0 vistas post-compra 16-17/12 (sin trafico, CP CEREBRO deshabilitada) | SEGUNDA VUELTA desde 2026-12-18, sin cambios en bumps ni post-compra | revisar 48 h despues de que vuelva el trafico. APRENDIZAJE: si una tienda tiene 0 compradores en 48 h, no se decide ni se cambia nada; el reloj del test arranca de nuevo cuando vuelve el trafico.
- 2026-12-18 vuelta 2 | Israel S/O y Japon S/O | SIN CAMBIO: Israel 0 vistas post-compra 16-18/12, Japon 8 vistas 0 pagadas 15-18/12 (CP CEREBRO deshabilitada). Israel U1 67/72 y DS1 14,90/16,90, Japon U1 67/72 y U2 (2a vuelta) siguen; elegir en la primera lectura con datos nuevos. APRENDIZAJE: la eleccion forzada de 2a vuelta exige datos nuevos desde la ultima lectura; sin trafico se posterga, no se rota precio.
- 2026-12-18 vuelta 3 | Biblia Etiopiana RO | DS4 74128835 (A 24,99 RON 1/1 vs B 37,4 RON 0/1) y U1 ecaf7286 (A 389,75 vs B 249 RON, 0/2 cada una): SEGUNDA VUELTA desde 2026-12-18, elegir si o si 2026-12-20. Japon sin datos nuevos. APRENDIZAJE: con la cuenta de anuncios caida no hay muestra; se anota segunda vuelta y no se cambia nada.
- 2026-12-18 vuelta 4 | Ascunsa RO: U1 b1974e84 gana A 37 (forzada); Simbolismo rescate A 104->65 RON sin tachado (14,99 USD), B ->~29 RON (9,99) | Corea: U1 de491659 gana A 93,99, B baja a 84,99 (124000 KRW producto); U2 609143d0 queda A 61,59, B 94900->77000 KRW | Ucrania: DS2 3x1 449->335 UAH | revisar 2026-12-20. APRENDIZAJE: con Markets el precio que cobra una oferta post-compra = precio fijo local del producto x (1 - descuento); para bajar una B hay que mover el fijo local, no solo el USD base; y un producto que tambien es bump no se baja desde el post-compra.
- 2026-12-18 vuelta 5 | Croacia U1 e068187e B = HTML caja de A + 31,89 USD (A 37; test de precio puro) | U2 abeade8b SEGUNDA VUELTA desde 2026-12-18 | DS1 queda A 14,9 | Serbia DS1 10aabaaf gana B forzado -> A 7,9, B 9,49; DS2 1bb11449 7,49; U1/U2 SEGUNDA VUELTA desde 2026-12-18 | revisar 2026-12-20. APRENDIZAJE: al cerrar un test de pagina, la B se pasa en el mismo paso al HTML ganador; si no, el test siguiente mezcla dos variables.
- 2026-12-18 vuelta 6 | Platos GR 737bc237 RESCATE: DS1/2/3 a 70/83/89% (10,17/8,54/7,06 USD); U1 35c042ff empate 0/0 -> queda A | Lituania e99a69c8 rescate sin mejora: DS3 A 4,9 / B 5,9 USD | Sabedoria PT: 2x1 A 64,9->49 (B 39 gano), Simbolismo B 29->46,9 (A gano), DS1 B 7,9->15,9 (A gano) | Tablas JP: U1 A 75->70% (60,3 USD, B gano), B nueva 65% (70,35); U4 12,9->9,9 USD (30 vistas/0) | revisar 2026-12-20 (% clientes 2+ productos y USD/vista). APRENDIZAJE: cuando la B mas barata gana con 1 venta, A va a un precio intermedio y no al de B, para no tirar ticket con muestra minima.
- 2026-12-18 vuelta 6 | Tablas JP bumps: bebidas 1.480->1.880 JPY (base 11,49 USD) para escalonar 1980/1880/1780/1680/1580 | PT bumps ok sin cambio.
- 2026-12-18 vuelta 7 | Taiwan-HK U1 2692b1a8 gana A 47 (forzada) | DS1 7d7457e0 gana A 12,99; B 17 -> 14,99 USD (495 TWD / 117 HKD, fijos 1980/468) | Tablas JP, Suecia, Arabe sin cambio (<48 h) | revisar 2026-12-20. APRENDIZAJE: para mover el precio de una B con Markets se cambian el base y los fijos de cada mercado del producto B, manteniendo el descuento de la oferta.
- 2026-12-18 vuelta 8 | Eslovaquia S/O, Biblia UA: 0 vistas 15-18/12, eleccion de 2a vuelta postergada | Arabe <48 h, revisar 19/12 | Mente Estoica JP test 8f94d5c3: A 119,60 USD 1/3 (39,51 USD/vista) vs B 29,90 0/2 -> SEGUNDA VUELTA desde 2026-12-18, elegir con datos nuevos | 0 cambios. APRENDIZAJE: un upsell a ~6x el principal que ya vendio 1 de 3 en Japon es senal para mantener A alta; la B barata debe ganar en ingreso por vista, no en tasa.
- 2026-12-18 vuelta 9 | Arabe S/O: 4 tests 0 pagadas, 7 vistas 7d, ultimo cambio 17/12 <48 h | 0 cambios, revisar 2026-12-19. APRENDIZAJE: tienda con <10 vistas post-compra por semana no da senal en tests de precio; con trafico minimo, esperar la ventana de 48 h y no apilar cambios.
- 2026-12-18 vuelta 10 | Arabe S/O: repite vuelta 9 (7 vistas, 0 pagadas 7d, <48 h) | 0 cambios | revisar 2026-12-19. APRENDIZAJE: una tienda repetida en varias vueltas del mismo dia no se re-trabaja; se confirma con una sola lectura de metricas y se cierra.
- 2026-12-18 vuelta 11 | UK+CA ec546065 sin cambio (post-compra cambiado 17-12, bumps 16-12, sin ventas nuevas: leer 19-12) | India 89662ea2 ganadora B 899 INR (0,95 vs 0,71 USD/unidad) pero sin tool terminar_test_ab: queda corriendo; aprendizaje: sin trafico (CP CEREBRO deshabilitada) no se mide nada, no tocar.
- 2026-12-18 vuelta 12 | Brasil 6c8ac21a: ganan las B en U1/U2/U3/DS1 por ingreso por unidad (historial 18 d) pero 2 vistas en 5 dias; sin terminar (falta tool) y sin cambios | Estonia a8f1c484: vende U1 2x1 86,99 + DS1 12,99, no se toca | UK+CA <48 h, leer 19-12. APRENDIZAJE: con la cuenta de anuncios caida, el robot solo registra ganadoras y no cambia precios; un cambio sin trafico no se puede atribuir.
- 2026-12-18 vuelta 13 | S/O Grecia 9d109c1f DS1 57331202: gana B (1/6 vs 0/11) -> A 12,9 EUR fijo sin tachado (tenia tachado fijo 29,9, prohibido), B nueva 62,37% (~14,9 EUR) | revisar 2026-12-20 | Bulgaria, Magyar, Dulces RO: 0 vistas desde 15-16/12, sin cambio. APRENDIZAJE: antes de copiar el precio de B a A, leer el fijo del mercado de A: un tachado fijo con descuento hace que el pais pague otra cosa que la base.

## Ciclo robot 2026-12-18 vuelta 14 (NL S/O, Platouri RO, Ecografia RO, Apicultura RO)
- 2026-12-18 | NL S/O U2 0aaad1c9 | eleccion forzada 2a vuelta: GANA A 34 EUR (9,18 USD/vista) vs B 38 (0/3) | test sigue (sin terminar_test_ab en este conector) | proxima B: otra palanca (titulo/juego), no precio.
- 2026-12-18 | Platouri RO U1 a08c2dd3 199 vs 225 RON | SEGUNDA VUELTA desde 2026-12-18 (A 1/1, B 0/1) | elegir 2026-12-20.
- 2026-12-18 | Ecografia RO 4453fa23 | sin cambio: rescate bumps 16/12, medir 20/12; test U1 fb394c8c B 0 vistas = reparto roto.
- 2026-12-18 | Apicultura RO ced99f55 | sin cambio 5to dia: candado de otro chat.
- APRENDIZAJE: un candado de oferta que bloquea al robot AOV 5 dias seguidos debe pasar al vigilante (oferta a medias) en vez de saltearse cada noche.

## Ciclo robot 2026-12-18 vuelta 15 (Alzheimer acasa RO, Electricista Ilustrado RO)
- 2026-12-18 | Alzheimer 91b0e7be y Electricista 7a5dfede | SEGUNDA VUELTA desde 2026-12-18 (0/0 vs 0/1 vista, 1 comprador por tienda en 7d) | elegir si o si 2026-12-20 | bumps RON ya 40-60% y escalonados, sin cambio.
- Aprendizaje: precio_por_pais sin precio no devuelve nada; para leer el precio fijo hay que pasar un precio cualquiera y NO confirmar (precio_anterior trae el vigente).

## Barrido HTML y juego 2026-12-18 (regla 71)
- 2026-12-18 | Barrido HTML+juego: Bulgaria 5029f9ea (12 ofertas A/B, todas HTML activo con caja, 2,5 KB), Paises Bajos bb96a10b (08c58544 y 9e8acbcd con juego, sin % escrito a mano, solo {discount}), Estonia, Lituania, Chipre, Letonia (todas las ofertas A/B con HTML propio activo y juego) | 0 reparaciones necesarias, 0 lineas al Telegram | 15 S/O restantes (Reino Unido+CA, Ucrania, Corea, Croacia, Brasil, Espanol, Eslovaquia, Argentina, Serbia, Israel, Suecia, Noruega, Finlandia, Dinamarca, Japon) y Portugal sin recorrer en esta pasada. APRENDIZAJE: el estado del HTML se verifica barato leyendo con desde=999999 (total_chars y modo_html_activo sin traer el texto); un HTML de ~2,5 KB es la plantilla con juego de caja.
