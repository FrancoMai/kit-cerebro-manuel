---
type: leccion
created: 2026-11-17
tags: [cerebro-ia, meta-ads]
status: activa
recurrencias: 3
moc: moc-cerebro-ia
source: "Franco, sesion 2026-11-17 (eligio: el candado frena siempre, la orden 'lanza' no lo salta)"
---
# Lo que no puede depender de la memoria se vuelve codigo que falla cerrado
## Punto clave
Si un paso obligatorio solo existe como regla escrita, el orquestador lo olvida tarde o temprano. Todo paso que mueve plata se vuelve un chequeo de codigo que NIEGA la accion sin evidencia y deja registro medible. Si falta una etapa, se vuelve a ella y se corrige solo (regla 67); ni "lanza" lo salta.
## Accion
1. Ante un error de proceso: se puede chequear por script? Si si, chequeo colgado de un hook antes que otra regla en texto.
2. `py -3 ~/herramientas/chequeo-lanzamiento.py <oferta>` exige las 9 etapas de sellos.py con APROBAR vigente; `hook-armado-meta.py` niega `ads_activate_entity` si la campana esta en `_staging/<oferta>/estado.md` y el chequeo falla.
3. Al crear una campana, escribir su id en `_staging/<oferta>/estado.md` (sin eso el candado no la ve).
4. Cada error nuevo = una linea mas del chequeo, no un agente nuevo. Porcentaje real: `chequeo-lanzamiento.py metricas`.
Pendiente: revision diaria de anuncios vivos.

Medir antes de cifrar (2026-11-19): ante una duda de fiabilidad, primero mapear que areas tienen control mecanico independiente; sin medir no dar numeros. Huecos abiertos: escrituras impultienda_*, "listo" sin verificar, campanas activas.
