---
type: leccion
created: 2026-11-26
tags: [productos-digitales]
status: activa
moc: "[[moc-productos-digitales]]"
---
# Clon: la entrega por link tiene que ser del idioma del mercado

## Punto clave
Al duplicar una tienda, los productos con entrega por link pueden seguir apuntando a la carpeta del pais original. El comprador paga un upsell y recibe el libro en otro idioma o el principal otra vez. tiene_entregable=true no prueba contenido.

## Que paso
S/O Hungria, duplicada desde Italia: los upsells III y IV quedaron con el link de la carpeta italiana y clon-auditor lo dejo pasar. Arreglo: Quitar link en el panel, generar_ebook con IA en el idioma del mercado (de a uno: el token de vista previa vence si cambia el cupo), reponer la portada (editar_producto imagen subir, PUT, confirmar). Ver tambien [[2026-11-26-auditoria-tiendas-filtrar-activas-antes-de-reportar]].

## Accion
1. Al clonar, cada upsell/bump/bono con link: leer la URL (panel, Editar link) y listar la carpeta con rclone. Debe ser del idioma del mercado y distinta de la del principal y de otro producto.
2. Si apunta al original: Quitar link, generar_ebook en el idioma del mercado, reponer portada.
3. Cierre: mail de prueba al comprador y abrir los PDF (solo si hay via automatica; si no, SIN VERIFICAR).
4. tiene_entregable no vale como evidencia.

## Verificacion de PDF (2026-11-26)
`tiene_entregable=true` no prueba contenido ni idioma. Para abrirlos: mail de prueba del panel (Emails al comprador) + script `~/herramientas/entregas/probar-entregas.js` (extrae links de Gmail) y `analizar.py` (paginas + idioma). 17 clones S/O verificados: idioma correcto y ningun upsell entrega el principal.
