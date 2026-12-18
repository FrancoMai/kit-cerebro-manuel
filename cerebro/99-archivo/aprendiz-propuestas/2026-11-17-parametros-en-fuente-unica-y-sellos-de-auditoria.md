# Propuesta aprendiz 2026-11-17: parametros en fuente unica y auditar una sola vez (ADD)
- Senal: "lanza X" se frena o yerra; dos reglas dan cifras distintas (estructura, presupuesto), un hook marca falso positivo, o un auditor reabre una pieza ya aprobada y no tocada.
- Causa raiz: los mismos parametros vivian copiados en muchas skills/agentes/notas sin fuente unica, y la aprobacion no tenia huella por pieza; los hooks/validadores detectaban palabras sueltas, no contradicciones ni estado real.
- Leccion `2026-11-17-parametros-en-fuente-unica-y-sellos-de-auditoria`:
  ---
  type: leccion
  created: 2026-11-17
  tags: [cerebro-ia, meta-ads]
  status: activa
  moc: moc-cerebro-ia
  ---
  ## Punto clave
  Un parametro operativo (estructura, presupuesto, cuenta) vive en UN archivo (`ficha-lanzamiento-vigente`); skills y agentes lo citan, no lo copian. Cada pieza aprobada se sella con huella (`herramientas/sellos.py`, `_staging/<oferta>/sellos.json`) y solo se reaudita lo editado despues del sello.
  ## Que paso
  Cifras viejas y nuevas coexistian; las prohibiciones de workers se aplicaban a auditores; el hook confundia palabras con estados (detectaba "lanzar" en cualquier frase, CORREGIR en una explicacion anulaba APROBAR, aprobaciones valian entre ofertas, presupuesto borraba la aprobacion).
  ## Accion
  1. Al cambiar una cifra, editar SOLO la ficha y grep de la cifra vieja en skills/agentes; borrar la copia, dejar enlace.
  2. Un hook/validador lee el veredicto estructurado y la huella por oferta y pieza, nunca palabras sueltas.
  3. Antes de auditar, mirar el sello; si la huella coincide, citarlo y no reauditar.
  4. Si dos reglas chocan, vale la fecha mas nueva de la ficha; no devolverlo a Franco.
- INDEX: **Estas por escribir una cifra de lanzamiento en una skill/agente, o por reauditar una pieza ya aprobada** -> la cifra va solo en la ficha vigente y se cita; antes de auditar mira el sello (huella) y reaudita solo lo editado despues; hooks leen veredicto y huella por pieza, no palabras. [[2026-11-17-parametros-en-fuente-unica-y-sellos-de-auditoria]]
- Checklist (<=220): 2026-11-17 | lanzar-oferta + auditores + hooks | Cita parametros solo de la ficha vigente; no reaudites piezas con sello vigente; valida por veredicto y huella por pieza, no por palabras. [[2026-11-17-parametros-en-fuente-unica-y-sellos-de-auditoria]]
- Parche exacto: skill lanzar-oferta y agentes meta-armador/meta-auditor/creador-creativos/video-auditor: ya aplicados por el orquestador (reemplazar cifras copiadas por "ver ficha-lanzamiento-vigente"); verificar con grep "1-1-5\|25 USD" en .claude/.
- Registro de pruebas Meta: no aplica.
- Accion: ADD. Recurrencia: SI, 2da vez de "se frena el lanzamiento" tras nunca-bloqueado (misma familia: reglas contradictorias); a la 3ra, validador automatico de contradicciones (grep de cifras fuera de la ficha) dentro de validar-agentes.py, no agente nuevo.
