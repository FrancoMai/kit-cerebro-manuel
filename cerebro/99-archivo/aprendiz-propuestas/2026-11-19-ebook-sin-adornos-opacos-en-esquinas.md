# Propuesta aprendiz 2026-11-19: ebook sin adornos opacos en esquinas

ESTADO: PENDIENTE de confirmacion de Franco (aun no dijo si el cuadrado lo ve en libro o en video). Analisis: en videos finales no hay nada arriba a la derecha; en ebooks SI.

## Senal de deteccion
Pagina interior de ebook con `<img class="orn ...">` (recorte JPG de fondo crema, sin transparencia) en una esquina, con borde/recuadro visible. Franco: "cuadrado arriba a la derecha".

## Causa raiz (una frase)
Un adorno rectangular no pedido por ninguna skill se colo en los scripts de una oferta (build_ebook.py y ebook.css, img-web/orn.jpg recortado de ornamenti.png), se copio a la siguiente oferta y ningun auditor miro las esquinas.

## Leccion propuesta (archivo 04-lecciones/2026-11-19-ebook-sin-adornos-opacos-en-esquinas.md)
```
---
type: leccion
created: 2026-11-19
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Ebook: sin adornos, marcas ni recortes opacos en las esquinas

## Punto clave
Un recorte de imagen con fondo opaco pegado en una esquina se ve como un cuadrado raro. Ninguna skill lo pide: nacio en el script de una oferta y se copio a la siguiente sin que nadie lo viera. Franco lo rechazo (2026-11-19).

## Que paso
Las paginas interiores de dos ebooks llevaban un JPG de ornamento (fondo crema, sin transparencia) en la esquina superior derecha, con borde visible. Se heredo al clonar el script.

## Accion
- Ebook-constructor: ningun elemento decorativo en esquinas (ni orn, ni marca, ni logo, ni recorte). Al copiar build_ebook.py/ebook.css de otra oferta, buscar y quitar `orn`, `tr`, `tl`, `br`, `bl` y recortes sueltos.
- ebook-auditor-previo y ebook-auditor: mirar las 4 esquinas de varias paginas interiores (miniatura); cualquier recuadro, marca o recorte opaco = CORREGIR.
- Ilustracion dentro del contenido: si; adorno suelto en esquina: no.
```

## Linea de INDEX
- [productos-digitales] Estas por maquetar o auditar un ebook (o copiar su script de otra oferta) -> sin adornos, marcas ni recortes opacos en las esquinas; mirar las 4 esquinas de varias paginas. [[2026-11-19-ebook-sin-adornos-opacos-en-esquinas]]

## Linea de checklist (<=220 caracteres)
2026-11-19 | ebook-constructor / ebook-auditor / ebook-auditor-previo | Ningun ebook lleva adornos, marcas ni recortes opacos en las esquinas; al copiar un script quitarlos y auditar las 4 esquinas de varias paginas. [[2026-11-19-ebook-sin-adornos-opacos-en-esquinas]]

## Parches exactos (no aplicados)
- ebook-constructor, seccion de maquetado/reglas: agregar "Prohibido todo adorno, marca o recorte en las esquinas de las paginas (clase orn y similares). Al reutilizar build_ebook.py/ebook.css de otra oferta, eliminarlos."
- ebook-auditor y ebook-auditor-previo, seccion de checklist visual: agregar "Mira las 4 esquinas de al menos 5 paginas interiores (miniatura): cualquier recuadro, marca o recorte opaco = CORREGIR."
- Limpieza de datos (decision de Franco, no la hace el aprendiz): quitar `<img class="orn tr" ...>` y reglas `.orn` en _staging/oferta-fegato-it/ebook/{build_ebook.py,ebook.css} y _staging/oferta-pressione-alta-it/ebook/{build_ebook.py,ebook.css}.
- Revisar skill ebook-apimart y hooks: Franco pidio sacarlo de "skills, hooks y agentes"; grep de `orn` en ellos (el analisis dice que no lo piden).

## Recurrencia
Primera vez de esta causa. No hay 3 strikes: sin checklist nuevo mas alla de la linea; sin agente nuevo.

## Registro de pruebas Meta
No aplica.

## Accion: ADD
(Grep de INDEX: la linea de la esquina inferior derecha de video es otra senal, regla 64; no cubre ebook.) Si Franco confirma que el cuadrado esta en videos, cambiar a NOOP/UPDATE y revisar el montaje.
