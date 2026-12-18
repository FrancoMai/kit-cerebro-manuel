---
type: procedimiento
created: 2026-11-26
tags: [meta-ads]
source: "Franco, sesion 2026-11-26 (pidio que quede guardado); verificado en vivo con Italia S/O"
status: activa
moc: "[[moc-meta-ads]]"
---

# Armar una campana BIDCAP (copia con limite de puja) de una ex ganadora

## Punto clave
BIDCAP = copia PUBLICADA ACTIVA (programada 00:00 AR del dia siguiente; nunca borrador ni pausa, Franco 2026-11-26; la publica el ejecutor 01:45) de la campana en break-even, con SOLO su mejor anuncio, limite de puja = costo por venta real y 15 USD/dia. La original no se toca. Meta rechaza copiar 3+ objetos juntos por la API directa: se copia por partes, o con ads_duplicate_entity (copia toda la campana como borrador en una sola llamada).

## Cuando
luca_bot.py avisa BIDCAP (4 dias, ROAS <= 1,12, 40 USD, ex ganadora). Si el aviso dice "lo arma Claude", se hace esto. Cuenta ESCALA Winners act_<CUENTA_META> (S/O: ESCALA GLOBAL S/O act_<CUENTA_META>) (Franco 2026-12-18; si el conector no la habilita: Graph API). Origen en CP CEREBRO/CP2 deshabilitadas = se lee y se arma de cero en la nueva.

## Pasos (via conector, deja BORRADOR; Franco lo mira y publica)
1. ads_get_ad_accounts: confirmar la cuenta ESCALA Winners (o ESCALA GLOBAL S/O). Leer conjunto y anuncios de la campana (ads_get_ad_entities, filtro campaign.id).
2. Mejor anuncio = el de mas compras en la ventana (por ID: los anuncios copiados comparten nombre).
3. ads_duplicate_entity entity_type=campaign, copy_count 1, name "<campana> - BIDCAP" -> crea borrador con todo.
4. Sobrantes: por cada anuncio que NO es el mejor, ads_update_entity discard_draft_changes=true (vista previa) y de nuevo con confirmation_token. Son copias nuevas propias, seguro.
5. Campana: SOLO fields status=PAUSED (si no, el borrador queda ACTIVE y al publicar sale prendido). NO tocar su presupuesto ni su bid_strategy: la original es de presupuesto por conjunto y ponerle presupuesto a la campana la vuelve CBO y enreda todo (errores "Can't set ad set and campaign budget" / "No budget for campaign").
6. Conjunto, TODO en una sola llamada: {"bid_strategy":"LOWEST_COST_WITH_BID_CAP","bid_amount":<centavos, 13,85 USD = 1385>,"daily_budget":1500,"is_autobid":false,"campaign_goal":{"type":0}}. Sin "is_autobid":false el borrador sigue con puja automatica y marca "Bid amount can't be set for LOWEST_COST_WITHOUT_CAP"; sin "campaign_goal" sale "Retention days need an NCA goal". (Verificado en vivo 2026-11-26: queda con 0 errores, misma estructura que la original, rendimiento igual.)
7. Verificar leyendo el borrador (object_state=draft) de campana, conjunto y anuncio.
8. (Franco, 2026-11-26: "la dejaste en borradores") NO se deja en borrador: se PUBLICA para MANANA. Nombre de campana, conjunto y anuncio con la fecha de manana (la copia trae la fecha vieja de la original), anuncio con prefijo PS/PC, start_time de campana y conjunto = manana 00:00 America/Argentina/Buenos_Aires (-0300) (la copia trae "ahora"). La copia NO trae los UTM (regla 20): reponer el creativo inline en el borrador con object_story_spec + url_tags (sin standard_enhancements: error 3858504). Despues ads_activate_entity publish_as_active=true, leer en vivo (url_tags del creativo nuevo incluidos) y lanzar meta-vigia.

## Via bot (API directa)
RETIRADA (2026-11-28): el token del bot no puede crear anuncios (app en modo desarrollo, 1885183; sin permiso de anunciante, 1885499). El bot solo deja la orden en herramientas/logs/bidcap-pendiente.json y la arma herramientas/bidcap-ejecutor.ps1 (claude -p + conector, receta de abajo) a las 01:45 dentro de Cerebro-Ampliacion-Idioma. Probado en vivo con Hungria (camp <ID>). Raiz (revisada 2026-11-28): la app "Claude Cerebro" (<ID>) esta Sin publicar y publicarla pide verificacion del negocio + revision de Meta (no es un boton); la pagina Good Living Today no esta en el negocio "2000 recetas" del bot: acceso aprobado por Franco y pagina asignada al usuario Claude (ADVERTISE, 2026-11-28): el token del bot ya crea anuncios desde la publicacion (validate_only OK); copiar el anuncio con /copies sigue fallando (1885183, app sin publicar). Decision: el camino definitivo es el conector, aun con la pagina aprobada. El ejecutor usa Sonnet y solo corre si hay pendientes (0 tokens las noches sin BIDCAP).

## Que hace el bot con una BIDCAP ya prendida (Franco, 2026-11-30; reemplaza lo del 26/11)
Campana activa cuyo nombre termina en BIDCAP (luca_bot.py, rama BIDCAP, parametros bidcap_* del plan):
- Los dias NO cuentan para apagar. Sin ventas: se APAGA con 30 USD gastados en total (hoy incluido). Con ventas: igual que las normales (60 USD, 4 dias cerrados, ROAS <= 1,12).
- 4 dias cerrados con ROAS real > 4 -> presupuesto x2, puja IGUAL; repetible, cada subida espera 4 dias cerrados sin cambios.
- 24 h prendida sin invertir (<1 USD) -> limite de puja +25% (presupuesto no), cada madrugada hasta que gaste.
- La copia sale publicada activa por el ejecutor 01:45. Simulacro: no escribe.
Para que no arme otra copia, el estado del bot guarda e["bidcap"] en la campana original (Italia S/O <ID> ya anotada).

## Pendientes conocidos
- Puja del bot (costo por venta de su historia, ej. 13,85 USD en Italia): decidida por Franco, esta bien asi (2026-11-26). No se cuestiona.
- Via bot (API directa): copia por partes y puja con bid_strategy + bid_amount; no probada en vivo (el is_autobid es solo del borrador del conector).
- La rama BIDCAP del bot paso simulacro sin errores pero no se ejercito con una BIDCAP real prendida.

## Receta rapida por conector (12 llamadas; la primera vez costo ~45 y ~100k tokens)
Orden exacto, sin leer nada de mas:
1. ads_get_ad_accounts una vez (regla 60) y ads_get_ad_entities de los anuncios de la campana con fields id,name,omni_purchase (el mejor = mas compras; no leer el borrador de un anuncio: vuelca ~8k tokens de creativo).
2. ads_duplicate_entity campana (name "... - BIDCAP").
3. ads_update_entity del conjunto con los 5 campos de la seccion Pasos (la respuesta ya trae active_errors: esa es la verificacion, no hace falta releer).
4. ads_update_entity campana status=PAUSED.
5. 4 previews de discard en paralelo y 4 confirmaciones en paralelo (el token caduca si el borrador cambia: primero editar, despues previsualizar).
6. Un solo get_ad_entities draft del conjunto para confirmar validation y active_errors vacios.

## Errores de la primera vez (no repetir)
- Tocar presupuesto o bid_strategy de la campana: la vuelve CBO -> 2 borradores rehechos.
- Editar sin leer los valores del borrador: la causa real estaba en is_autobid y campaign_goal; leer UNA vez el conjunto en borrador antes de editar.
- Declarar "arreglado" antes de verificar por artefacto (regla 9).
- Listar como "pendiente" un parametro que Franco ya definio (la puja): no se cuestiona salvo pedido.
- Ahorro de tokens: cargar los esquemas de las tools en UNA sola ToolSearch; no listar cuentas ni conjuntos enteros; no leer borradores de anuncios.
