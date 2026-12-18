# Propuesta aprendiz 2026-12-14 (v2, correccion de Franco): nada trabado sin deteccion y arreglo automatico; pixel/compartir nunca se le pide a Franco

Accion: UPDATE (vigilante y skills ya existen; se agregan senales y un paso automatico; no agente nuevo). Recurrencia: pixel escalado a Franco 3 veces en chats de Ecografia RO = causa raiz + checklist en los moldes que arman en CP CEREBRO 2 (3 strikes).

## Senal de deteccion
(1) Sesion de trabajador "working" en `claude agents` con jsonl sin entradas nuevas >2 h; lanzar-trabajador responde "YA HAY UNA VIVA".
(2) Error Meta 1815045 (pixel sin acceso a la cuenta) al armar en CP CEREBRO 2, o un chat que le pide a Franco compartir el pixel.
(3) Una pregunta de la torre a Franco que no es plata, marca ni irreversible.

## Causa raiz
(1) El vigilante mide la pantalla/huella, no el mtime del jsonl; un disco lleno congelo la sesion 26 h sin cambiar su estado. (2) Los chats trataron el compartir pixel como permiso de Franco, cuando Claude tiene autorizacion completa y ya existe `~\herramientas\compartir-pixel.py` (verificado hoy: CP CEREBRO 2 en shared_accounts del pixel <ID>). (3) Ninguna regla obligaba a resolver y no preguntar lo no-URGENTE.

## Leccion (borrador, <=1500 car.)
---
type: leccion
created: 2026-12-14
tags: [meta-ads, cerebro-ia]
status: propuesta
moc: pendiente
---
# Nada trabado sin deteccion; pixel y compartirlo los hace Claude solo
## Punto clave
Sesion "working" con jsonl sin cambios >2 h (o disco <1 GB) = colgada: stop y retomar sola, avisando a la torre. Compartir el pixel con una cuenta (CP CEREBRO 2) NUNCA se le pide a Franco: Claude tiene autorizacion completa. Error 1815045 o armado en cuenta distinta = correr `compartir-pixel.py` y verificar shared_accounts, sin escalar. Todo lo que la torre pregunte que no sea plata, marca o irreversible lo resuelve Claude.
## Accion
1. Vigilante: jsonl quieto >2 h con estado working = TRABADA: `claude stop` + `lanzar-trabajador -Retomar -Dueno <dueno del candado>` + aviso torre.
2. Armado en CP CEREBRO 2: primer paso = `compartir-pixel.py` (idempotente) y verificar; ante 1815045 repetirlo y reintentar. Nunca pedirle a Franco.
3. Candado: el dueno (cola-ofertas) deja pasar a sus subagentes.
4. Torre: pregunta no-URGENTE = la responde Claude (regla 75, autoresolutor).
5. Torre en vivo: mostrar por oferta estado claro (viva / colgada / esperando recurso) y desde cuando.

## Linea INDEX
- [meta-ads] **Sesion colgada sin deteccion; pixel sin compartir a CP CEREBRO 2 (1815045)** -> stop+retomar solo; compartir-pixel.py automatico, nunca pedir a Franco [[2026-12-14-sesion-colgada-y-pixel-cuenta-2]]

## Linea checklist (<=220)
2026-12-14 | gerente/vigilante, lanzar/clonar/modelar | Sesion working sin jsonl nuevo >2 h = stop y retomar sola; pixel a otra cuenta o error 1815045 = compartir-pixel.py solo, nunca pedirlo a Franco | [[2026-12-14-sesion-colgada-y-pixel-cuenta-2]]

## Moldes a cambiar (hacer `propagar-regla.py buscar "pixel"`, "vigilante", "CP CEREBRO 2")
- ~/herramientas/gerente/gerente.py (vigilante ~228-258 CAIDA/QUIETA/TRABADA): TRABADA tambien si mtime del jsonl >7200 s con estado working, o disco libre <1 GB -> stop + retomar + aviso.
- ~/herramientas/hook-armado-meta.py / meta_ads.py: ante error 1815045 invocar compartir-pixel.py y reintentar una vez antes de fallar.
- .claude/skills/lanzar-oferta, clonar-oferta, modelar-oferta (paso de cuenta, cuenta-del-dia.py): "si la cuenta es CP CEREBRO 2: correr `py -3 ~/herramientas/compartir-pixel.py` y verificar shared_accounts; NUNCA pedirle a Franco compartir el pixel (autorizacion completa)".
- .claude/skills/clonar-oferta/SKILL.md ~263 (Retomar sesion ociosa) y .claude/skills/gerente/SKILL.md ~32: "YA HAY UNA VIVA con jsonl quieto >2 h: claude stop y -Retomar -Dueno <dueno>".
- candado-oferta.py: subagentes de la sesion duena pasan el candado.
- 02-notas/ficha-regla-anuncios-meta.md y CLAUDE.md (regla 75 / linea UNA PASARELA no; en TOPE 10 POR CUENTA): sumar una linea "pixel compartido a CP CEREBRO 2 lo hace Claude con compartir-pixel.py, nunca se le pide a Franco" + enlace.
- ficha-regla-forma-trabajo (regla 75): "pregunta de la torre que no sea plata/marca/irreversible = la resuelve Claude".
- Torre (127.0.0.1:8787): vista por oferta con estado y antiguedad de la sesion (punto 2 de Franco: claridad).
- Memoria: feedback nuevo "pixel y compartirlo = Claude, nunca Franco" y una linea en MEMORY.md.
- Patron viejo para `viejo`: buscar "pedirselo a Franco" / "pedir a Franco" junto a "pixel" o "acceso a la cuenta".

## Fila registro-pruebas
No aplica (no es prueba de Meta).

---
# Seccion disco: liberar espacio solo con lo seguro (correccion de Franco 2026-12-14, version 2)
## Senal de deteccion
Disco bajo o plan de limpieza que toque cache/perfiles de navegador, Descargas, Documentos o archivos personales; o que NO limpie Temp/papelera/temporales por prohibirlo de mas.
## Causa raiz
La version anterior de esta propuesta (y el chat) prohibio Temp y papelera: interpretacion de mas. Franco los autoriza; lo prohibido es solo lo personal y de navegador.
## Punto clave
Se puede borrar solo: Temp (usuario y C:\Windows\Temp), papelera, temporales de Claude e intermedios de ofertas en desuso, siempre que sea seguro y no afecte ofertas ni procesos corriendo. Prohibido: cache/perfiles de navegador, Descargas, Documentos, archivos personales. Si no alcanza: ESPERA-RECURSO + URGENTE.
## Accion
1. Autoresolutor: autorizar vaciar Temp y papelera (sin tocar archivos en uso ni ofertas vivas); negar solo navegador/Descargas/Documentos/personal.
2. Prevuelo de disco (lanzar-trabajador.ps1 <20 GB) y blindaje: limpiar Temp, papelera, temporales de Claude e intermedios de ofertas en desuso; verificar que no haya proceso ni oferta usandolos.
## Linea checklist (<=220)
2026-12-14 | torre/autoresolutor, blindaje, todo agente | Liberar disco: Temp, papelera, temporales de Claude e intermedios en desuso SI, sin afectar ofertas ni procesos; nunca navegador, Descargas, Documentos ni personal | [[feedback-liberar-disco-solo-lo-seguro]]
## Moldes a cambiar (`propagar-regla.py buscar "liberar disco"` y "Temp")
- herramientas/autoresolutor.py: permitir Temp/papelera/temporales; negar solo navegador/Descargas/Documentos/personal.
- plan de blindaje (02-notas/procedimiento-*blindaje*): restaurar limpieza de Temp y papelera con chequeo de procesos/ofertas en uso.
- 02-notas/ficha-regla-forma-trabajo.md (regla 75, prevuelo de disco): linea del checklist + enlace a la memoria.
- lanzar-trabajador.ps1 (prevuelo <20 GB): limpiar lo seguro primero; si no alcanza, ESPERA-RECURSO.
- Memoria feedback-liberar-disco-solo-lo-seguro.md (UPDATE): lista permitida y prohibida como arriba.
- Patron viejo para `viejo`: "nunca Temp" / "Temp del sistema, papelera" como prohibido.
Accion: UPDATE. Recurrencia: error de sobreinterpretacion corregido el mismo dia.
