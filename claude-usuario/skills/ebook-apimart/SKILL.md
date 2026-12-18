---
name: ebook-apimart
description: "Arma ebooks infoproducto de nivel editorial para ofertas de Franco, con APIMart (gpt-image-2) para las fotos e ilustraciones y HTML local para el texto, marcos, tarjetas y tablas. Usar cuando Franco pida crear un ebook, libro, guia, patrones, recetario o manual para una oferta, o cuando diga 'libro para la oferta', 'paginas del ebook', 'como el libro de referencia'. Adaptada de ebook-higgsfield: lo de Higgsfield se cambio por APIMart."
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py ebooks-portadas --pieza skill-ebook-apimart` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


> Antes de producir, nombra las herramientas y tecnicas que usaria el mejor profesional de este rubro para esta pieza y usalas; no actues un personaje.


# Skill: Ebook con APIMart

Hace ebooks como el libro de referencia de Franco (`Downloads/LIBRAZO DE EJEMPLO.pdf`, "La Biblia del Esqueje", 55 paginas; copia de trabajo en `_adjuntos/libro-referencia-ebook-estilo.pdf` del cerebro). Lo que se toma es la COMPOSICION de cada pagina. La paleta, la tipografia y el tema salen de la oferta, nunca del libro de referencia.

## Estandar de ilustracion (Franco, 2026-11-07) — obligatorio

Todo ebook de toda oferta debe ser EXTREMADAMENTE vistoso, llamativo y lleno de ilustracion, aunque el contenido sea un paso a paso muy simple. Dos referencias fijas: la Biblia del Esqueje y `Calma Canina Cocina` (36 pags; acuarela, mini-ilustracion por paso, iconos circulares, cajas DATO CLAVE/EVITA, portadas de seccion, glosario ilustrado). Ver [[reference-libro-calma-canina-cocina]] y [[feedback-ebook-extrema-ilustracion-auditor]].

- Cero paginas de solo texto. Meta: 100% de paginas con ilustracion, >= 90% con 2+ elementos ilustrados.
- Cada paso lleva su mini-ilustracion; cada ingrediente/item, su icono circular; cada seccion, portada a pagina completa; un personaje o estilo de dibujo consistente.
- ILUSTRAR EL METODO, NO DECORAR (Franco, 2026-11-21, obligatorio, todos los libros de todas las ofertas): "mas ilustrativo" NO es sumar fotos de personas haciendo X. Es ilustrar los procesos, metodos y partes fundamentales: cada paso a paso se dibuja COMPLETO, paso por paso, de principio a fin (ej. preparar un te: agua, temperatura, infusion, tiempo, colado, servido; cada etapa con su dibujo numerado), mas diagramas, esquemas y secuencias de cada metodo clave. El libro tiene que verse con mas valor percibido porque el lector ve el proceso entero dibujado. Una imagen suelta de una persona realizando la accion NO cuenta como ilustracion. En el plan (`piezas.json`) cada proceso/metodo lleva su secuencia de pasos ilustrados; `ebook-auditor-previo` y `ebook-auditor` lo exigen: proceso sin secuencia ilustrada completa = CORREGIR.
- Si el presupuesto de APIMart (tope de la memoria) no alcanza para esa densidad: NO bajar la ilustracion en silencio; avisar a Franco con numeros y proponer sets reutilizables de iconos/personaje, o el generador gratis de Impultienda.
- DOBLE COMPUERTA (Franco, 2026-11-07): (1) ANTES de la primera llamada a APIMart, guardar el plan y `piezas.json` en `_staging/<entregable>/` y pasarlos por el agente `ebook-auditor-previo`; su veredicto y prediccion se guardan en `auditoria-previa.md`. Solo se genera con APROBAR (con MEJORAR se usa el `piezas.json` corregido que devuelve; BLOQUEAR = no se gasta). Una pieza de prueba de estilo va primero. (2) DESPUES, antes de entregar, subir o decir "listo": agente `ebook-auditor` (mide el libro y juzga si el previo acerto; anota en [[registro-aprendizaje-ebooks]]). Solo se entrega con APROBAR.
- Caso que origino la regla: libro de Pan sin gluten PL (39 pags, 10 con imagen) rechazado.

## Regla de oro (cambia respecto de Higgsfield)

**No se genera la pagina entera como imagen.** Franco rechazo ese camino en Polonia (2026-10-31): el texto dentro de la imagen sale mal, sobre todo en polaco, y el resultado se ve "horrible".

- **HTML local** (lo arma Claude): titulo, textos, numeros, precios, pasos, marcos, barras, rotulos, tarjetas de icono, tablas, pie de pagina, numero de pagina.
- **APIMart** (`gpt-image-2`): solo fotos de contexto y piezas graficas sin texto (producto, proceso, ilustracion botanica o tecnica, textura de fondo).
- Una imagen de APIMart nunca lleva texto adentro. Si un diagrama necesita rotulos, los pone el HTML encima.

Ver [[feedback-estructura-libro-biblia-esqueje]] y [[feedback-no-generar-imagenes-sin-entender-referencia]].

## Antes de empezar: criterio y verificacion (obligatorio)

1. **Criterio de la oferta.** El freno de `apimart_imagen.py` bloquea la generacion hasta que la marca local y el criterio esten confirmados. Pedirle a Franco: paleta (sale de la landing o portada aprobada), tipografia, marca local por pais, idioma del libro. Sin esto no se genera nada.
2. **Entender la referencia.** Abrir el render de la pagina equivalente de `_staging/libro-referencia-ebook/` (p04 portada, p10 diagrama con tarjetas, p20 venta, p55 cierre) y decir en UNA linea que se entendio. Si no queda claro, preguntar o sugerir antes de gastar.
3. **Relevamiento.** Si ya esta en la conversacion, no preguntar de nuevo. Si falta: nicho, avatar, promesa, cantidad de capitulos o items, precio (lo fija la oferta), paleta, nombre del libro, idioma y mercado.

## Paso 1: estructura por tipo de pagina

No hay una estructura fija de "3 paginas por item". Se arma por tipo de pagina, como el libro de referencia:

1. Portada: titulo grande, subtitulo, caja con lo que trae, cifras en circulos, cita.
2. Indice o bienvenida: lista numerada con linea punteada y numero de pagina en color de acento.
3. Tipos o anatomia: tres recuadros con icono, diagrama tecnico grande, caja de aviso.
4. Paso a paso: pasos numerados a la izquierda, foto a la derecha.
5. Ficha de item (receta, especie, patron): encabezado oscuro, panel de datos, foto grande y "Como venderlo" con cuatro tarjetas.
6. Dato curioso: icono de bombilla, caja "Sabias que", foto y cuatro tarjetas.
7. Grilla de pasos PASO 1..6, alternando colores.
8. Materiales, glosario y consejo.
9. Escalar o vender: flujo, linea de tiempo, banner con la clave.
10. Cierre: fondo oscuro, titulo, resumen en 6 pasos numerados dentro de marco.

Todas las paginas llevan pie con nombre del libro y numero de pagina.

Elegir solo los tipos que la oferta necesita. Cada pagina debe tener sentido propio: nada de imagenes sueltas con texto encima.

## Paso 2: separar texto local y imagen APIMart

Por cada pagina, en una tabla corta:
- Que va en HTML (todo el texto, marcos, iconos vectoriales, tablas, precios).
- Que va en APIMart (una o dos fotos o ilustraciones sin texto).
- Que se dibuja con SVG simple en HTML (lineas tecnicas, cotas, flechas, cuadriculas).

Mostrarle la tabla a Franco antes de generar la primera tanda. Es decision suya si lo que se ve no es lo que quiere.

## Paso 3: piezas de APIMart

- Prompts en ingles, sin texto dentro de la imagen, sin marcas, sin personas reconocibles, sin emojis. Plantillas en `references/prompts-apimart.md`.
- Piezas en `_staging/<entregable>/piezas.json` con `slug`, `prompt`, `size` y `resolution`. Verificar que el tamano del formato pedido exista antes de usarlo (el script trae "4:5" por defecto).
- Cantidad y costo: antes de la tanda, mostrar cuantas piezas son y cuanto cuestan. El costo por imagen no esta confirmado: la nota del cerebro dice 0,0085 a 0,015 USD y el docstring del script dice ~0,05 USD. Usar el campo `cost` de la primera imagen real para dar el numero.
- Correr con: `py -3 ~\herramientas\apimart_imagen.py piezas.json <carpeta-salida>` (con `--solo slug1,slug2` para una o dos piezas).
- Gasta saldo: solo con OK de Franco para la tanda. Una pieza de prueba tambien pide OK.
- Verificar cada PNG abriendolo: el archivo existe, se ve bien, no tiene texto ni logos, la composicion sirve para la pagina.

## Paso 4: armar cada pagina en HTML

- Formato 2:3 (pagina de referencia 814 x 1213 pt). Medidas base: 1000 x 1500 px.
- Paleta y tipografia de la oferta, en variables CSS al tope del archivo.
- Texto en el idioma del mercado. Un texto por rotulo, sin mezclar idiomas.
- Imagenes de APIMart embebidas por ruta relativa, con marco fino y sombra suave.
- Prueba de texto: nada cortado, nada encima de otro bloque, sin desbordes.
- Un HTML por pagina en `_staging/<entregable>/paginas/`. Un render PNG por pagina en `_staging/<entregable>/render/`.
- Render: con el navegador local que este instalado (confirmar cual antes; la muestra de Polonia `pagina-muestra-v2.html` es el ejemplo de referencia).

## Paso 5: verificar y ensamblar

1. Abrir cada PNG renderizado y revisar: texto correcto en el idioma, cifras y precios iguales a la oferta, pie con numero de pagina, nada cortado.
2. Ensamblar el PDF con Pillow + pypdf (ver `references/ensamblar-pdf.md`). Nombre profesional, sin "v3_final_DEFINITIVO".
3. Revisar el PDF final por paginas (no solo el log del script).

## Reglas no negociables

1. No testimonios ni contadores de urgencia inventados. Las ofertas nuevas no los llevan (regla 44 del cerebro).
2. Ningun precio aparece sin que venga de la oferta.
3. Paleta, tipografia y marca salen de la oferta, no del libro de referencia.
4. Ninguna imagen de APIMart con texto dentro.
5. Cada imagen generada se verifica abriendola. Un log "OK" no prueba nada.
6. Sin OK de Franco no se gasta saldo de APIMart.
7. Objeto de deseo (2026-11-25): cada pagina con marco completo ornamentado, fondo con textura, capitulo a sangre; cero aspecto revista o fondo blanco. Prueba de 3 paginas (apertura, contenido, cierre) antes del lote.

## Checklist antes de entregar

- [ ] Criterio y marca local confirmados por Franco
- [ ] Render de referencia entendido y dicho en una linea
- [ ] Tabla texto local vs imagen APIMart aprobada
- [ ] Cada pagina tiene su tipo y su pie con numero
- [ ] Ninguna imagen con texto dentro
- [ ] Precios y cifras iguales a la oferta
- [ ] PDF ensamblado y revisado pagina por pagina
- [ ] `ebook-auditor-previo` APROBO el piezas.json antes de generar
- [ ] Agente `ebook-auditor` devolvio APROBAR (cero paginas de solo texto, mini-ilustracion por paso)

## Relacionadas
- Notas: [[referencia-estilo-ebook-libro-ejemplo]], [[apimart-generacion-de-imagenes]]
- Referencias de esta skill: `references/prompts-apimart.md`, `references/ensamblar-pdf.md`


REGLA DE FRANCO 2026-11-19 (dura, ebooks y videos): PROHIBIDO todo adorno, marca, recorte o imagen opaca suelta en las esquinas o bordes (ej. clase orn, recorte de ornamenti.png, cuadrado de hojas arriba a la derecha). Ilustracion DENTRO del contenido: si. En video, lo unico permitido en una esquina es la portada miniatura abajo a la derecha (regla 64). Al copiar build_ebook.py/ebook.css de otra oferta, quitar ORN/orn. Auditores: mirar las 4 esquinas de al menos 5 paginas interiores (o cuadros de video); cualquier recuadro, marca o recorte opaco = CORREGIR.
