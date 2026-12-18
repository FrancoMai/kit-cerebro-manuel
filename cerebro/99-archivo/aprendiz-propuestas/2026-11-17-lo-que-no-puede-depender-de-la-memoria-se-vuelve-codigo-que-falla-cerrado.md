# Propuesta aprendiz 2026-11-17: lo que no puede depender de la memoria del orquestador se vuelve codigo que falla cerrado (ADD)
- Senal: el orquestador activa o da por lanzada una campana y se salto etapas (sellos de auditoria, upsells, pasarela, anuncios); Franco lo detecta despues. Tambien: "se me olvido" / "reverificar rapido" en un cierre.
- Causa raiz: el cumplimiento de las etapas dependia de que el orquestador las recordara y se autocertificara; las reglas en texto se olvidan, el codigo que falla cerrado no.
- RECURRENCIA: 3er strike (nunca-a-medias rec 1 y 2 el 2026-11-14, y este caso 2026-11-17) = causa raiz + chequeo dentro del flujo existente, NO agente nuevo. Ya se construyo.
- Leccion `2026-11-17-lo-que-no-puede-depender-de-la-memoria-se-vuelve-codigo`:
  ---
  type: leccion
  created: 2026-11-17
  tags: [cerebro-ia, meta-ads]
  status: activa
  recurrencias: 3
  moc: moc-cerebro-ia
  source: "Franco, sesion 2026-11-17"
  ---
  # Lo que no puede depender de la memoria se vuelve codigo que falla cerrado
  ## Punto clave
  Si un paso obligatorio solo existe como regla escrita, el orquestador lo va a olvidar tarde o temprano. Todo paso que mueve plata o no se puede deshacer se convierte en un chequeo de codigo que NIEGA la accion si falta evidencia (falla cerrado) y deja un registro medible.
  ## Que paso
  Se activaron ofertas con etapas saltadas. Se construyo `herramientas/chequeo-lanzamiento.py`: exige las 9 etapas de `sellos.py` con sello APROBAR vigente, escribe log por oferta y `metricas-lanzamiento.jsonl` (mide el % real de cumplimiento). `hook-armado-meta.py` niega `ads_activate_entity` si la campana esta mapeada en `_staging/<oferta>/estado.md` y el chequeo falla.
  ## Accion
  1. Ante un error de proceso, preguntar primero: se puede chequear por script? Si si, escribir el chequeo y colgarlo de un hook antes de agregar otra regla en texto.
  2. El chequeo falla cerrado: sin evidencia = niega; dato ilegible o campana no mapeada = tambien niega y avisa por que.
  3. Al crear una campana, registrar su id en `_staging/<oferta>/estado.md` (sin eso el candado no la ve).
  4. Cada error nuevo se vuelve una linea mas del chequeo, no un agente nuevo.
  5. Revisar a diario los anuncios ya vivos con el mismo chequeo.
  Ejemplo: activar con etapas sin sello APROBAR.
- Linea de INDEX (area meta-ads / cerebro-ia):
  - **Estas por activar una campana o dar por lanzada una oferta, o por escribir una regla de proceso en texto** -> corre `chequeo-lanzamiento.py`; el hook niega la activacion si falta un sello; todo paso que mueve plata se vuelve codigo que falla cerrado, no memoria; registra el id de campana en estado.md al crearla. [[2026-11-17-lo-que-no-puede-depender-de-la-memoria-se-vuelve-codigo]] [[2026-11-14-lanzamiento-nunca-a-medias]]
- Linea de checklist (<=220): 2026-11-17 | orquestador, armador | Registra el id de campana en estado.md al crearla; activar solo con chequeo-lanzamiento en verde; todo paso obligatorio nuevo va como chequeo de codigo. [[2026-11-17-lo-que-no-puede-depender-de-la-memoria-se-vuelve-codigo]]
- Parches exactos:
  - Agente armador de campana (seccion post-ads_create_campaign): agregar "escribir el id de campana en `_staging/<oferta>/estado.md`" (sin esto el candado no mapea).
  - Skill lanzar-oferta, etapa de activacion: "correr `chequeo-lanzamiento.py <oferta>`; rojo = volver a la etapa que falta (regla 67), no pedir OK a Franco".
  - Lecciones: sumar `recurrencias: 3` y enlace a la nueva en `2026-11-14-lanzamiento-nunca-a-medias` (UPDATE, no leccion duplicada).
- Pendientes de implementar (no son leccion): revision diaria de anuncios vivos; que cada error nuevo sume un chequeo.
- Accion: ADD (leccion nueva) + UPDATE (recurrencias de la leccion nunca-a-medias).
