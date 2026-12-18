# Propuesta aprendiz 2026-11-26: clon con link de entrega del pais original
Accion: ADD (leccion nueva). Solapa parcial con [[2026-11-26-auditoria-tiendas-filtrar-activas-antes-de-reportar]] (punto 4: upsell con contenido del principal = hallazgo) pero es otra causa: duplicar copia el link del original. Enlazar ambas.

## Senal de deteccion
Vas a duplicar/clonar una tienda a otro pais, o a auditar un clon: upsells, bumps o bonos con entrega por LINK (carpeta de Drive).

## Causa raiz
duplicar_tienda copia el link de entrega del original (idioma viejo) y clon-auditor dio OK mirando solo tiene_entregable=true, que prueba que hay algo y no que sea del idioma ni del producto correcto.

## Leccion (<=1500 car.)
---
type: leccion
created: 2026-11-26
tags: [productos-digitales]
status: activa
moc: "[[moc-productos-digitales]]"
---
# Clon: la entrega por link tiene que ser del idioma del mercado

## Punto clave
Al duplicar una tienda, los productos con entrega por link siguen apuntando a la carpeta del pais original. El comprador paga un upsell y recibe el libro en otro idioma o el principal otra vez. tiene_entregable=true no prueba contenido.

## Que paso
S/O Hungria, duplicada desde Italia: los upsells III y IV quedaron con el link de la carpeta italiana. Un comprador hungaro pagaria por III y IV y recibiria PDF en italiano. clon-auditor lo dejo pasar. Arreglo: Quitar link en el panel, generar_ebook con IA en el idioma del mercado (de a uno: el token de vista previa vence si cambia el cupo), reponer la portada (editar_producto imagen subir, PUT, confirmar).

## Accion
1. Al clonar, cada upsell/bump/bono con link: leer la URL (panel, Editar link) y listar la carpeta con rclone. Debe ser del idioma del mercado y distinta de la del principal y de otro producto.
2. Si apunta al original: Quitar link, generar_ebook en el idioma del mercado, reponer portada.
3. Cierre del clon: mail de prueba desde Emails al comprador y abrir cada PDF recibido.
4. tiene_entregable no vale como evidencia: sin leer URL y carpeta, "SIN VERIFICAR".

## Linea de INDEX
- [productos-digitales] Estas por clonar una tienda o auditar un clon -> todo upsell/bump/bono con link de entrega: leer URL y carpeta (rclone), idioma del mercado y distinto del principal; tiene_entregable no prueba nada; cierre con mail de prueba y PDF abiertos. [[2026-11-26-clon-entregables-por-link-apuntan-al-idioma-del-mercado]]

## Linea de checklist
2026-11-26 | clon-auditor | Leer URL y carpeta de cada entrega por link del clon: idioma del mercado, distinta del principal | [[2026-11-26-clon-entregables-por-link-apuntan-al-idioma-del-mercado]]

## Parches exactos
- .claude/agents/clon-tienda.md, despues de la NORMA FUNDAMENTAL (linea 8), agregar: "ENTREGAS POR LINK (2026-11-26): tras duplicar, cada upsell/bump/bono con link de entrega apunta aun al original. Quitar link, generar_ebook en el idioma del mercado (de a uno), reponer portada. Al terminar, mail de prueba al comprador y abrir los PDF."
- .claude/agents/clon-auditor.md, antes de "## Compuerta RODEO" (linea 32), agregar seccion "## Compuerta ENTREGAS": "Por cada producto con entrega por link: leer la URL (panel, Editar link), listar la carpeta con rclone, comparar idioma con el mercado y que no sea la del principal ni de otro producto. tiene_entregable=true NO alcanza. Falla = CORREGIR; sin poder leer = SIN VERIFICAR. Exigir evidencia del mail de prueba con PDF abiertos."

## Recurrencia
Misma familia que la auditoria con proxy (2da vez). Aun no 3 strikes: el checklist dentro de clon-auditor ya es el parche.
