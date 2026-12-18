---
type: leccion
created: 2026-12-18
tags: [meta-ads]
status: validada
moc: pendiente
source: "Franco, sesion 2026-12-18; ayuda oficial de Meta (articulos <ID>, <ID>, <ID>, <ID>); artifact de mentores 'Como ordenar tus cuentas publicitarias'"
aliases: [Meta tumbo CP CEREBRO y CP CEREBRO 2 por cambios masivos]
---
# Meta tumbo CP CEREBRO y CP CEREBRO 2 por cambios masivos y pagina castigada

## Punto clave
El 16/12 CP CEREBRO tuvo 3.038 cambios en un dia (1.005 cambios de creativo) y 407 anuncios rechazados o con problemas (351 "Video no valido"), justo despues de que Meta suspendiera Good Living Today por estafas (15/12) y se migraran en masa sus anuncios a Good Life Today. CP CEREBRO cayo; CP CEREBRO 2 cayo 12 h despues por compartir activos. La tarjeta de Whop tambien tumbaba cuentas. Desde 2026-12-18 hay 3 cuentas nuevas (MindSet Primero) y reglas de contingencia.

## Accion
- Cuentas (regla 60): TESTEOS GLOBAL act_<CUENTA_META> (testeos, max 10 nuevas/dia), ESCALA Winners act_<CUENTA_META> (escalas, replicas, idioma, renovaciones, BIDCAP), ESCALA GLOBAL S/O act_<CUENTA_META> (solo S/O); pagina Create True Life <ID> (S/O <ID>); sin instagram_user_id. Las viejas: solo lectura de historial. Lista unica: ~/herramientas/cuentas_meta.py.
- Nunca migrar en masa anuncios de una pagina castigada a otra: apelar y rearmar despacio.
- Max ~200 anuncios activos/en revision por pagina (limite Meta 250 sumando todas las cuentas que la usan).
- 5+ rechazos en un dia en una cuenta = frenar cambios en esa cuenta ese dia.
- Ningun update que pause o prenda de rebote; S/O aislada en su cuenta y pagina.
- Segundo administrador real + 2 pasos; cuenta nueva en USD y hora AR antes de la 1a campana; nunca abrir cuentas para esquivar una sancion.
- Tarjeta: nunca Whop en Meta; solo Mercury.
- Bot y tableros: las campanas migradas tienen el MISMO nombre; luca_bot.py y ampliacion_idioma.py suman la gemela vieja por nombre (solo GET) para no perder vida, gasto ni ventas.

Fuente de la regla: [[ficha-regla-anuncios-meta]] (regla 60).

## Correccion de Franco (2026-12-18 18:13 y 18:16, chat Cuentas publicitarias de Meta bajadas)
- Error: en la migracion quedaron muchos anuncios rechazados en S/O y campanas con 1 solo anuncio en vez de los 4-5 que mas vendieron. Regla: cada campana migrada lleva sus 4-5 anuncios que mas vendieron; un rechazado o algo mal hecho se corrige y reemplaza, nunca se desiste de la campana ni de la oferta.
- Error: campanas de ESCALA (ej. Pesebre de Navidad en crochet) armadas en TESTEOS GLOBAL. Regla: TESTEOS GLOBAL = testeo de la oferta en 1 o max 2 paises; si pega, toda su escala va a ESCALA Winners con el MISMO pixel de la oferta.
- Al cerrar: verificar campana por campana (cuenta correcta, cantidad de anuncios, 0 rechazados prendidos) y anotar la causa y la solucion aca.
