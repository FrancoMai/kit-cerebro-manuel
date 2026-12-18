---
type: leccion-proceso
created: 2026-12-02
tags: [productos-digitales, meta-ads]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-12-02 (clon S/O JP -> arabe EG+MA+SA)"
---
# Ingenieria inversa: clon S/O arabe EG+MA+SA (2026-12-02)

## Punto clave
Orden 17:25 -> LANZADA 19:15 (~1 h 50, ~1 h 10 de trabajo real). 1 trabajador de fondo, 1 vuelta de auditores, 4/4 anuncios aprobados en 30 min. Se perdieron ~40 min por 3 errores del orquestador: prompt con regla vieja, freno por tope de tiendas y vigilante que leyo un veredicto viejo.

## Linea de tiempo
- 17:27 carpeta + candado + pedido (adaptado del molde UA + RTL de IL) -> trabajador lanzado a los 3 min.
- 17:55 NO LANZADA: 60/60 tiendas; la compra del addon la nego el filtro de permisos; traducciones, imagenes, videos y OCR adelantados en paralelo (bien).
- ~18:00 Franco compra la tienda; se retoma por SendMessage (lanzar-trabajador -Retomar dice "YA HAY UNA VIVA" si la sesion esta ociosa).
- 18:04 el vigilante corto en falso: tomo la linea "(anterior) VEREDICTO-FINAL" como final.
- 19:15 LANZADA. Impul Pay unica (sin mada en ninguna pasarela), 999 EGP / 199 MAD / 75 SAR.

## Errores y causa raiz
1. **Pedido con regla vieja** (conversion personalizada por dominio, retirada 2026-11-23): el prompt de Franco venia de otro chat mio y lo copie sin chocarlo contra la skill. Regla: toda instruccion de un prompt armado por Claude se contrasta con la skill vigente; si choca, manda la vigente y se avisa en 1 linea (no "manda tu orden de hoy").
2. **Tope de tiendas**: no se miro `impultienda_ver_plan` (tiendas usadas/limite) en el PRE-VUELO. Franco ya habia comprado tiendas. Va al paso 0 del pedido: ver tiendas libres; si 0, avisar a Franco en el PRIMER minuto y seguir con traducciones/videos.
3. **Vigilante**: contaba cualquier linea con "VEREDICTO-FINAL". Arreglado: solo lineas que EMPIEZAN asi (backup .bak-2026-12-02). Al reabrir, el veredicto viejo se borra o renombra.
4. **Retomar una sesion ociosa**: usar SendMessage con notify_when_idle, no -Retomar.

## Lo que funciono (repetir)
- Molde UA + bloque RTL de IL con reemplazos: pedido listo en 2 min.
- Trabajo independiente de la tienda (traduccion, libros, videos, OCR) en paralelo mientras la tienda estaba frenada: al destrabar solo falto tienda + Meta.
- Arabe: arabic-reshaper + python-bidi; montar_ar.py para PDF RTL; libro de 358 bloques en arabe sin 429.
- Multipais con una sola tienda: Markets por pais con precio fijo, Impul Pay unica.

## Quedo abierto (no por error de proceso)
- Panel de Impultienda bloqueado por "Agrega tu celular": 3 bonos de relleno, collage de libros extra, precio de 3 B de A/B, token Clarity. Paso de Franco.
- Borradores de la cuenta: Graph no los ve; mirarlos en el Chrome de trabajo.
- Apple Pay en SA sin ver (solo Safari). mada: ninguna pasarela lo da; mada co-brand pasa como tarjeta.

## Ahorro de tokens
- El chat principal llego a ~190k sobre todo por el contexto fijo + avisos repetidos de tareas de fondo. Clon = chat nuevo; responder a avisos sin novedad en 1 linea.
- **Aviso del trabajador sin probar**: le pase a Franco 'panel bloqueado por Agrega tu celular' y el cartel se cerraba. Todo bloqueo se prueba antes de pedirle algo a Franco. Sesion de fondo en estado 'blocked' (esperando permiso) = lanzar-trabajador.ps1 ahora la frena y la retoma.
