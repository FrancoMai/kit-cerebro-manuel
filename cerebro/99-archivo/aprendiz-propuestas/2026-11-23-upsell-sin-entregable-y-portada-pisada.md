# Propuesta: upsell vendido sin entregable; generar_ebook pisa la portada (3ra vez)
- Senal: activas una postcompra, o vas a usar impultienda_generar_ebook sobre un producto con portada.
- Causa raiz: se activa sin verificar por artefacto que cada producto tenga entregable y portada original despues de generar.
- Accion: UPDATE de [[2026-11-14-generar-ebook-pisa-portada-del-producto]] (no ADD). RECURRENCIA: 3ra vez de "generar_ebook pisa portada" (11-14, clon Grecia 11-23, S/O IT y PT 11-23) = checklist dentro de los agentes, no agente nuevo.
- Agregado al Punto clave: "Antes de generar_ebook anotar la URL de la portada; despues reponerla con editar_producto y compararla. Ningun upsell/bump activo sin entregable: listar productos del embudo y confirmar archivo en cada uno. Caso: upsells vendiendose sin entrega en 2 mercados."
- INDEX (UPDATE): - generar_ebook o postcompra -> anotar portada y reponerla despues; cada producto del embudo con entregable. [[2026-11-14-generar-ebook-pisa-portada-del-producto]]
- Checklist: 2026-11-23 | clon-tienda, postcompra-constructor | Ningun upsell activo sin entregable; generar_ebook: anotar portada antes, reponerla despues. [[2026-11-14-generar-ebook-pisa-portada-del-producto]]
- Parche: agentes clon-tienda, landing-constructor y postcompra-constructor, seccion de cierre/autochequeo: agregar la linea de checklist como paso obligatorio.
