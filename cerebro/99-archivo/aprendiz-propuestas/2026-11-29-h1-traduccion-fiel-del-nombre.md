# Propuesta: H1 = traduccion fiel del nombre (UPDATE)
Accion: UPDATE de [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]] (no ADD).
Senal: Franco lee la landing traducida al espanol y el titulo no dice su nombre exacto.
Causa raiz: el H1 en otro idioma se escribio libre y nadie lo retraduce contra el nombre literal de brief-franco.md.
Agregar a la leccion (## Punto clave): H1 en idioma del mercado = traduccion fiel del nombre de Franco, palabra por palabra (ej. "La Biblia en Comic" = "Biblia in Benzi Desenate", no "...in benzi desenate" libre ni "en los comics"). Accion: anotar en la ficha nombre_original + nombre_traducido + retraduccion al espanol; el landing-auditor retraduce el H1 publicado y compara con brief-franco.md; distinto = CORREGIR.
Linea INDEX (sumar al final de la linea 56): " H1 traducido: retraducir al espanol y comparar con el nombre literal."
Checklist (2026-11-29, landing-auditor): Retraduci el H1 al espanol y comparalo con el nombre de brief-franco.md; distinto = CORREGIR. [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]]
Parche: landing-auditor, "Compuerta nombre y promesa de Franco", agregar ese chequeo de retraduccion.
Nota aparte (no leccion nueva): dos orquestadores en una tienda ya lo cubre CANDADO DE OFERTA = NOOP.
Recurrencia: 2da vez de nombre no literal (2026-11-19, 2026-11-29); a la 3ra, checklist obligatorio en verificar-ficha.py.
