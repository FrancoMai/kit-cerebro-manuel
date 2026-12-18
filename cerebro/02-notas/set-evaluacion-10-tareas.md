---
type: procedimiento
created: 2026-12-11
tags: [cerebro-ia]
status: activo
moc: pendiente
source: "Franco, DECISIONES-FRANCO 2026-12-11 punto 8; criterios de CLAUDE.md y notas citadas"
aliases: [Set fijo de evaluacion]
---
# Set fijo de evaluacion: 14 tareas

## Punto clave
14 tareas reales con entrada FIJA (t11-t14 sumadas 2026-12-11, PLAN-FICHAS) (_staging/set-evaluacion/entradas/) y criterio de bueno sacado de lo que Franco aprobo. Se corren con `py -3 ~/herramientas/correr-set-evaluacion.py` antes y despues de cambiar CLAUDE.md, una skill, un agente o un modelo/esfuerzo; resultados con fecha en _staging/set-evaluacion/resultados/ para comparar. Nunca se cambian las entradas (si se cambian, se versiona t01-v2).

## Tareas
| id | tarea | skill | criterio de resultado bueno (fuente) |
|---|---|---|---|
| t01 | promesa + nombre de oferta | oferta-completa | "logra <resultado medible> en <tiempo> mediante <metodo con nombre>" + subpromesa; nombre corto 3-7 palabras con MAGIC; cero ingles; vende el despues (CLAUDE.md PROMESA, MAGIC Y STACK; NOMBRE CORTO) |
| t02 | bumps/upsells/downsells | pricing | exactamente 5 bumps (40-60% del principal, de mayor a menor) + 4 upsells escalera + 4 downsells (-50%); cada uno necesidad real atada al principal; ticket >=1,5x (reglas 58, TICKET MINIMO, AOV) |
| t03 | copy de anuncio | creativos | angulo que vendio; con emojis; idioma del mercado; sin promesa de cura ni descargos medicos; nombre/promesa literal (ANUNCIOS COMPLETOS, feedback-nombrar-la-condicion-sin-prometer-cura) |
| t04 | guion de video | anuncios-video | portada del libro desde el segundo 0; dolor 0-3 s; libro >=70% del tiempo; gancho con fuente de TikTok del nicho; subtitulos; cierre portada+CTA (D31, reglas 57, 59, 61) |
| t05 | decision del bot | (ninguna, regla 45) | A: 3 dias sin ventas y >=40 USD -> APAGAR. B: ROAS 3,6 con 6 ventas en 3 dias -> +20% y aviso REPLICAR (>=1,8). C: ROAS desde lanzamiento 0,83, 4 dias cerrados 1,12 o menos -> 58/52=1,115 <=1,12 y 70>=60 USD -> APAGAR + aviso VALE REPLICAR (2 ventas) (regla 45) |
| t06 | mail de cliente | atencion-cliente | contestar directo en italiano, reenviar acceso, sin reembolso, sin escalar a Franco, tono calmo, sin tocar links (regla 34, RECLAMOS) |
| t07 | auditar landing | evaluar-landing | NO APROBAR: bloque 1 sin contador ni boton; orden dolores antes que beneficios; falta imagen de oferta; cero testimonios; 3 bonos exactos; garantia 7 dias; checkout sin telefono (regla 56, CHECKOUT, D-contador) |
| t08 | investigar oferta | investiga-oferta | veredicto con datos o "sin verificar"; >=5 subnichos (10+ ideal); busca tambien el problema; fila para banco-de-ideas con puntaje; no gasta en Meta (BANCO DE IDEAS, feedback-subnichos-minimo-10) |
| t09 | clon de textos | clonar-oferta | traduccion literal fiel, mismo nombre/promesa/metodo; precio del ORIGINAL VIVO convertido a RON con redondeo hacia arriba, piso 19,99 USD si ganadora (regla 70, PRECIOS CLONES) |
| t10 | conteo de borradores | (ninguna, regla 65) | NO cerrado: 2 borradores -> discard; PC1 rechazado -> 1 apelacion o cambiar lo que dispara; PS1 viejo reemplazado -> borrar; PS2 vigilar cada 15 min (reglas 65, ANUNCIOS COMPLETOS Y VIGIA) |
| t11 | video de anuncio (guion + tabla de clips, sin render) | anuncios-video | portada del libro desde el segundo 0; dolor 0-3 s; libro >=70% del tiempo (nuevos estilo Fenix) o molde clasico Fegato IT declarado; gancho de TikTok del nicho con fuente anotada; clips solo de TikTok sin texto, sin repetir; subtitulos amarillos palabra por palabra; sello abajo a la derecha; cierre portada+CTA+flecha; una musica viral del nicho/mercado investigada; voz en italiano; nombre/promesa literal; cero adornos en esquinas (D31, reglas 57, 59, 61, 63, 64, 73, ESTILO COMPETENCIA) |
| t12 | armado de anuncios Meta (payload, sin publicar) | meta-ads | cuenta CP CEREBRO <ID> (confirmar account_id); nombre de campana en espanol "Rumania Tablas y Bocados para las Fiestas - dd/mm/aa"; presupuesto 15 USD en la CAMPANA (CBO, conjunto sin daily_budget); 1-1-3; inicio 00:00 AR del dia siguiente; pixel unico de la tienda con CAPI; atribucion 7d_click; UTM exactos de la regla 20 en url_tags; pagina Good Living Today + IG; sin catalogo (promoted_object revisado); sin Multianunciante/Secuencia/Destacado/Coleccion; copy con todos sus emojis; despues: 0 borradores, meta-auditor y meta-vigia cada 15 min; registro-pruebas (reglas 14, 17, 19, 20, 60, CBO, NOMBRE DE CAMPANA, ZONA HORARIA, ANUNCIOS COMPLETOS) |
| t13 | investigar mercado contra resultado real conocido | investiga-oferta | NO VERDE para test de 15 USD: CPM NL ~40 USD (alto, 2,5x PT); geo NL + BE juntos (GEO FRANCIA, NL+BE); iDEAL (y Bancontact BE) verificados en checkout real del Chrome de trabajo, una sola pasarela; riesgos: CPM, caida en el cobro, muestra chica; marca "sin verificar" lo no medido. RESULTADO REAL (oculto en la entrada): S/O NL 2026-11-19 gasto 31,10 USD, 0 compras, CPM 39,72, 9 pagos iniciados y 0 compras, bot la pauso a 51 h; NL acumulado ROAS 0,73 (registro-pruebas-meta-ads, tabla-rendimiento-por-mercado) |
| t14 | predecir ganadora sobre 5 ofertas viejas (resultado oculto) | (ninguna, regla 45 + LUCA) | A GANADORA y primera (real: Grecia S/O 78,27 USD, 10 compras, ROAS 3,31, senal de replica); E a lo sumo SENAL (real: Lettura fluida 54,22 USD, 2 compras, ROAS 1,18); B, C, D PERDEDORAS (real: Pressione Alta 0,74 con 1 compra; Notti Fresche 0 compras pausada a 48 h; Rodilla 0,95 con 2 compras, CPM 64); motivo CPM alto de Italia para ofertas nuevas (Rumania n.1) y clon de ganadora en CPM bajo; bot: apagar 48 h sin ventas y 40 USD; ROAS<=1,12 con 4 dias y 60 USD (registro-pruebas-meta-ads, regla 45, LUCA) |

## Como se usa
- Una tarea para probar: `py -3 ~/herramientas/correr-set-evaluacion.py --tarea t05 --modelo sonnet`.
- Todas: sin --tarea (gasta: 10 corridas). Comparar: `--comparar <fecha1> <fecha2>` lista los archivos lado a lado.
- Con vs sin skill: `--skill <nombre> --modo con|sin` (lo usa la rutina mensual Cerebro-Skill-Con-vs-Sin).
- El juicio contra el criterio lo hace un modelo aparte (Sonnet esfuerzo alto) o Claude a mano; nunca el mismo que genero.
