---
type: leccion
created: 2026-12-14
tags: [meta-ads, cerebro-ia]
status: validada
moc: pendiente
source: "yo, sesion 2026-12-14"
---
# Sesion colgada sin deteccion y pixel sin acceso: lo resuelve Claude solo
## Punto clave
Trabajador trab-* en working/blocked con jsonl quieto >2 h y sin VEREDICTO-FINAL = colgado: el vigilante lo frena y retoma solo (tope 2/dia por oferta). Auxiliares blocked >60 min se cierran solas. Error Meta 1815045 (pixel sin acceso a la cuenta) = `compartir-pixel.py` y verificar shared_accounts; nunca pedirselo a Franco.
## Senal
- Sesion "working" con jsonl sin entradas hace >2 h; lanzar-trabajador dice "YA HAY UNA VIVA".
- Error 1815045 al armar en otra cuenta, o un chat que le pide a Franco compartir el pixel.
## Causa raiz
- El vigilante miraba el estado, no el mtime del jsonl; un disco lleno congelo una sesion 26 h.
- Tres chats de Ecografia RO escalaron el pixel a Franco como permiso suyo.
## Accion
1. `gerente/colgados.py` + `vigilante.py`: jsonl quieto >2 h = `claude stop` y retomar con el dueno del candado; tope 2/dia; despues aviso a la torre.
2. `meta_ads.py` ante 1815045 dispara `compartir-pixel.py` (idempotente), verifica y reintenta.
3. Disco bajo: Temp, papelera, temporales de Claude e intermedios viejos solo si es seguro; nunca cache/perfiles de navegador ni archivos de Franco ([[feedback-liberar-disco-solo-lo-seguro]]).
## Ejemplo
Ecografia RO: pixel <ID> sin compartir con CP CEREBRO 2; resuelto con compartir-pixel.py y lanzada 15/12.


## Actualizacion 2026-12-14 noche
Caso nuevo: carpeta oferta-* HUERFANA (trabajador muerto por error de cobro de Claude, sin VEREDICTO-FINAL). colgados.huerfanas en vigilante.py la retoma a los 40 min quieta, tope 2/dia, despues alarma al gerente. Probado en seco con Pesebre Crochet FR.
