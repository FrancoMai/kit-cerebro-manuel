---
type: ficha-regla
created: 2026-12-11
version: 2026-12-18
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "CLAUDE.md vigente, literal (generar-fichas.py v2); texto largo en [[claude-md-texto-completo-2026-12-11]]"
aliases: [Ficha Anuncios y campanas de Meta]
---
# Ficha de reglas: Anuncios y campanas de Meta

## Punto clave
Reglas operativas de anuncios y campanas de meta, LITERAL de CLAUDE.md; cada regla vive en UNA sola ficha. Manda lo vigente.
Cambiar una regla = CLAUDE.md + su ficha (propagar-regla.py). Historia y texto largo: [[claude-md-texto-completo-2026-12-11]].

## Reglas

### Vigentes (2026-10-31): leer esto primero
- GEO FRANCIA (Franco, 2026-11-24): Francia = FR + LU + CH + Quebec (regions key 535). NL siempre con BE.
- ANUNCIOS COMPLETOS Y VIGIA POST-LANZAMIENTO (Franco, 2026-11-24): Lanzar termina con anuncios vivos (0 borradores); ultimo paso de lanza/clona/modela = agente `meta-vigia` de fondo cada 15 min. Todo cambio de anuncios: revisar cada 15 min hasta aprobado; rechazado = max 1 apelacion, despues cambiar (2026-12-10). [[2026-11-24-tras-lanzar-agente-vigila-aprobacion-cada-15-min]]
- PRESUPUESTO EN LA CAMPANA / CBO (Franco, 2026-11-29): campana nueva con presupuesto en la campana, conjunto sin daily_budget; salvo BIDCAP o pedido de Franco; ABO publicadas no se tocan. [[reglas-armado-campanas-meta]]
- CAMBIO MASIVO EN ANUNCIOS PUBLICADOS = AVISAR ANTES (Franco, 2026-12-02): decir que, cuantas campanas y que baja, y esperar OK; con OK, piloto en 2-3 campanas con 3 dias cerrados antes de extender (Claude 2026-12-12, aprendiz, regla 75). Multianunciante, Secuencia, "Lo mas destacado del sitio web" y "Coleccion" prohibidos y verificados en cada campana. [[2026-12-10-meta-post-id-tambien-lleva-receta-mejoras-ia]] [[2026-12-02-meta-avisar-antes-de-editar-anuncios-publicados]]
- SEGURIDAD META (Franco, 2026-12-03): solo API oficial; cero navegador por script en Facebook; tras una baja, apelar, nunca otra cuenta. Lo que solo da la web (apelaciones) = Claude in Chrome, ritmo humano, nunca de noche; el Chrome de trabajo nunca entra a Facebook. DUDA SOBRE META (Franco 2026-12-17): antes de decidir algo de Meta que no se sabe (limites de cambios por hora/dia, politicas, bajas), ir a los manuales oficiales de Meta (Centro de ayuda / developers); si no esta, preguntar a la IA de soporte de Meta por Claude in Chrome; nunca inventar umbrales. [[2026-12-03-meta-solo-vias-oficiales-sin-navegador-automatico]]
- NOMBRE DE CAMPANA EN ESPANOL (Franco, 2026-12-05): campana nueva = oferta en espanol + pais + fecha, ej. "Italia Higado Sano - 06/12/26"; solo el nombre de la campana. Renovaciones (2026-12-08): "<Pais> <Oferta> - RENOVACIONES - dd/mm/aa".
- ENTREVISTAR PRIMERO (Franco, 2026-12-11): pedido grande o ambiguo sin meta, ejemplo o criterio de terminado = 2-4 preguntas cortas con opciones numeradas antes de arrancar; si es claro, ejecutar directo (manda la autonomia). [[2026-12-11-mejoras-videos-claude]]
- MOC: moc-meta-ads, moc-productos-digitales, moc-cerebro-ia; antes de actuar, el MOC y el INDEX de lecciones.

### Reglas duras
17. Campana recien creada: sacale el catalogo (promoted_object con catalogo = null y verificar). [[2026-10-12-meta-borrador-se-convierte-en-catalogo]]
19. Toda prueba de Meta se aprende (criterio de Lautaro, 2026-10-15): cada campana o tanda al [[registro-pruebas-meta-ads]] con anuncio madre, hipotesis y fecha de revision; vencida, [[protocolo-aprendizaje-meta-ads]].
52. Memoria y plugins sin costo oculto (Franco, 2026-11-07): claude-mem desactivado; plugins sin uso en 15 dias, fuera. Playwright si (2026-12-03), menos para Meta/Facebook.
54. Agentes en paralelo, cero reintentos iguales (Franco, 2026-11-11): lo independiente en una tanda; excepcion Meta (2026-12-09): crear/activar de a un mercado por cuenta; cambios masivos en Impultienda = 1 trabajador secuencial (2026-12-11). [[2026-11-11-agentes-no-reintentar-igual-y-salidas-grandes-a-archivo]]
60. CUENTAS Y PAGINAS (Franco 2026-12-18; reemplaza CUENTA UNICA CP CEREBRO 2026-12-11, TOPE 10 POR CUENTA 2026-12-12 y "metodo 10 y 10"): CP CEREBRO (<ID>) y CP CEREBRO 2 (<ID>) quedaron DESHABILITADAS por Meta: se LEEN solo como historial (ventas/ROAS de las campanas migradas con el mismo nombre) y nunca se escriben. Todo se crea por Graph API (token meta_ads._token(), system user Claude 2.0) en una de las 3 cuentas del portfolio MindSet Primero (<ID>, USD, hora AR); confirmar account_id antes de crear:
   - ESCALA GLOBAL S/O act_<CUENTA_META>: solo Sabiduria Oculta, pagina <ID>.
   - TESTEOS GLOBAL act_<CUENTA_META>: toda oferta nueva, modelada o clon en testeo; MAXIMO 10 campanas nuevas por dia de inicio (la 11 espera al dia siguiente, nunca va a otra cuenta); pagina Create True Life <ID>.
   - ESCALA Winners act_<CUENTA_META>: ganadoras escaladas, replicas, idioma, renovaciones, BIDCAP; pagina <ID>. Mercado ganador = su campana de escala va a ESCALA Winners.
   Sin instagram_user_id. Good Living Today (<ID>) y Good Life Today (<ID>) nunca mas. La cuenta la da `py -3 ~/herramientas/cuenta-del-dia.py <inicio> --reservar <carpeta>` (testeo = TESTEOS con tope 10; S/O = ESCALA GLOBAL S/O; escala/replica/idioma/renovacion/bidcap = ESCALA Winners); hook-armado-meta.py y meta_ads.py frenan cuentas y paginas viejas. Lista unica en `~/herramientas/cuentas_meta.py`. COLA: "encola" + prompt exacto + fecha = `cola-ofertas.py agregar`; tarea Cerebro-Cola-Ofertas cada 20 min lanza todas las vencidas a la vez (sin tope fijo; frena solo la capacidad de la PC, capacidad.py).
   Actividad: cuentan las 3 cuentas nuevas (historial de CP CEREBRO, CP CEREBRO 2 y francia solo lectura); gasto de hoy + ultimos 7 dias (last_7d excluye hoy).
   TARJETA (Franco 2026-12-18): nunca tarjeta de Whop en Meta (tumbo las cuentas); solo Mercury.
   SEGURIDAD Y CONTINGENCIA (leccion 16-17/12: 3.038 cambios en CP CEREBRO el 16/12, 1.005 cambios de creativo, 407 anuncios rechazados o con problemas -351 "Video no valido"-, pagina suspendida por estafas el 15/12; CP CEREBRO 2 cayo 12 h despues por activos compartidos): (1) nunca migrar en masa anuncios de una pagina castigada a otra: pagina castigada = apelar y rearmar despacio; (2) maximo ~200 anuncios activos o en revision por pagina (limite de Meta 250 sumando todas las cuentas que la usan); (3) 5+ rechazos en un dia en una cuenta = frenar cambios en esa cuenta ese dia; (4) ningun update que pause o prenda como efecto colateral; (5) S/O aislada en su cuenta y su pagina; (6) segundo administrador real y verificacion en 2 pasos en el portfolio; (7) cuenta nueva en USD y hora AR antes de la primera campana; (8) nunca abrir cuentas para esquivar una sancion (tras una baja: apelar). Fuente: ayuda oficial de Meta (articulos <ID>, <ID>, <ID>, <ID>) + artifact de mentores "Como ordenar tus cuentas publicitarias". [[2026-12-18-meta-cuentas-caidas-por-cambios-masivos]]
65. Rehacer = borrar lo anterior en Meta (Franco, 2026-11-17): lo reemplazado se borra en el mismo paso; cierre con cero borradores; nunca borrar lo activo con ventas sin orden; en campana viva lo nuevo nace en pausa y se cambia 00:00 AR. [[claude-md-detalle-2026-12-03]] (regla 65) [[2026-11-28-meta-cero-borradores-en-toda-la-cuenta-al-cerrar]]
69. Un solo navegador de trabajo y nadie pisa a nadie (Franco, 2026-11-19): Chrome de trabajo (9333) via `turnos.py`; nunca tocar pestanas ajenas. Facebook nunca por aca. [[2026-11-19-un-solo-navegador-de-trabajo-turnos]]

## Tambien aplican (viven en otra ficha)
- ver ficha-regla-clonar: clones en TESTEOS GLOBAL (regla 60); 16. Cobro antes de anuncios; 62. Clonar identico vs oferta nueva
- ver ficha-regla-landing-tienda: ZONA HORARIA; UTMIFLOW; 20. Todo anuncio lleva los UTM de Impultienda; 26. Impultienda; 68. Un solo pixel por tienda de Impultienda
- ver ficha-regla-postcompra: AOV
- ver ficha-regla-ebooks-portadas: ESTILO COMPETENCIA EN VIDEOS Y EBOOKS
- ver ficha-regla-bot-escala: Ventas; Mismo anuncio no va dos veces en las escalas, salvo estrateg; 11. El criterio lo declaro yo, en la nota; 14. Nada que mueva plata sin orden explicita; 45. Bot que ejecuta, todos los dias
- ver ficha-regla-oferta-precios: 25. Claude es el CEO
- ver ficha-regla-pasarelas-cobro: 41. "No pares hasta que este al 100%" se cierra entero

### Aprendizajes automaticos

## Notas de detalle
- Aprendizajes viejos movidos por tope: [[ficha-detalle-anuncios-meta]]
- [[2026-11-24-tras-lanzar-agente-vigila-aprobacion-cada-15-min]] [[reglas-armado-campanas-meta]] [[2026-12-10-meta-post-id-tambien-lleva-receta-mejoras-ia]] [[2026-12-02-meta-avisar-antes-de-editar-anuncios-publicados]] [[2026-12-03-meta-solo-vias-oficiales-sin-navegador-automatico]] [[2026-12-11-mejoras-videos-claude]] [[2026-10-12-meta-borrador-se-convierte-en-catalogo]] [[registro-pruebas-meta-ads]] [[protocolo-aprendizaje-meta-ads]] [[2026-11-11-agentes-no-reintentar-igual-y-salidas-grandes-a-archivo]] [[feedback-cuenta-meta-solo-francia]] [[claude-md-detalle-2026-12-03]] [[2026-11-28-meta-cero-borradores-en-toda-la-cuenta-al-cerrar]] [[2026-11-19-un-solo-navegador-de-trabajo-turnos]]

- RECHAZADO APAGADO NO SE TOCA (Franco 2026-12-14): solo se apela o reemplaza un rechazado PRENDIDO (anuncio, conjunto y campana en ACTIVE); rechazado apagado o en campana apagada no importa y no se renueva. Lo aplica vigia-rechazos.py.

- DUPLICADO EN DOS CUENTAS (Franco 2026-12-14): queda prendida la campana con MAS VENTAS en el historial maximo (hasta hoy), no la de mas ROAS; la otra se apaga.

- PIXEL SIN ACCESO EN LA CUENTA (Franco 2026-12-14): antes de crear anuncios en cualquier cuenta (hoy TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O), si Meta devuelve error 1815045 (cuenta sin acceso al pixel) se corre `py -3 ~/herramientas/compartir-pixel.py <pixel> <cuenta>` y se reintenta una vez (meta_ads.py lo hace solo); nunca se le pide a Franco compartir el pixel. [[ficha-regla-anuncios-meta]]
- SG/TW EN GEO (2026-12-14, 3ra vez): regional_regulated_categories (SINGAPORE_UNIVERSAL/TAIWAN_UNIVERSAL) + regional_regulation_identities con beneficiario y pagador (ids en herramientas/identidades-regionales.json); sin id verificado se saca el pais; meta_ads._pedir y hook-armado-meta.py lo frenan; meta-auditor vacio o aviso Lugares = BLOQUEAR. [[2026-12-14-sg-tw-categoria-regional-exige-identidades]]
- CUENTAS Y PAGINAS 2026-12-18: texto completo en la regla 60 de arriba (3 cuentas MindSet Primero, paginas, tope 10 en TESTEOS, tarjeta Mercury, seguridad y contingencia). Historia: 2026-12-16 Good Life Today; migracion en _staging/migracion-cuentas-2026-12-18.
