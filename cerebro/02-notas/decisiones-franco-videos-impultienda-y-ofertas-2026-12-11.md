---
type: decision
created: 2026-12-11
tags: [ofertas, productos-digitales, cerebro-ia]
status: vigente
moc: pendiente
source: "yo, sesion 2026-12-11 (Franco eligio que integrar de 2 videos de YouTube: Jony de Impultienda 'Productos Digitales 2027' y 'Ofertas irresistibles 113k en 7 dias')"
aliases: [Decisiones videos Impultienda y ofertas irresistibles]
---

# Decisiones de Franco tras 2 videos (2026-12-11)

## Punto clave
Desde el 14/12 la clonacion la hace la herramienta de Impultienda (controles de calidad igual). Promesa = "logra X en T mediante <metodo>" + subpromesa; nombre corto con MAGIC; cada bono mata una objecion real y el stack vale 4-10x el precio. Ganadoras: un producto, muchos subnichos. Oferta de salida del checkout: prender donde sirva.

## D1. Plan Unlimited (desde 2026-12-14)
Usar TODOS sus beneficios (tiendas, bonos y upsells ilimitados, prioridad con los duenos, clonacion a paises).

## D2. Clonacion con Impultienda (desde 2026-12-14)
- "clona X" deja de duplicar y traducir a mano: tienda/landing/imagenes/ebooks los clona `impultienda_lanzar_clon_paises` (vista previa con `impultienda_ver_clon_paises`, seguimiento `impultienda_listar_clones`, publicar `impultienda_publicar_clon`).
- Sigue igual: clon-auditor (congruencia total), revision A MANO de precios (piso 19,99 USD en ganadoras, precio del original vivo), pasarela del pais, pixel/CAPI, Utmiflow, Clarity, checkout (email+nombre+apellido), cero ingles. Anuncios y videos de Meta NO los traduce Impultienda: siguen por clon-videos y meta.
- LIMITE (doc del conector, verificado 2026-12-11): cada clonacion pide que el VENDEDOR acepte una "declaracion de derechos" y cuesta tokens (1 token = 0,01 USD). Claude no puede aceptarla por Franco: la vista previa + el texto de la declaracion se le muestran y Franco dice "acepto". Un pais por idioma por familia de tienda (otro pais del mismo idioma = se suma a Markets).
- Los clones nacen OCULTOS: publicar es paso aparte.

## D3. Oferta de salida del checkout (orden: prender ya donde sea optimo)
Como funciona (doc Impultienda, verificado 2026-12-11): Diseno de checkout -> "Oferta de salida"; nace apagada; juego o cartel con UN premio 5-30% (default 10%; >15% se come la venta extra); aparece entre 15 s y 3 min en el checkout, max 1 vez cada 7 dias por navegador, y una parte NO la ve (Impultienda mide si suma). Descuento al total del carrito, vence en 15 min. NO aparece con Whop (Impul Pay comun), suscripciones, carrito recuperado, downsell o cupon.
Decision de Claude: tienda por tienda, prendida en "ruleta" 10% (coincide con los juegos de la regla 71); en tiendas Impul Pay no se muestra = no se toca. Pendiente: el conector llego al tope diario el 2026-12-11 15:34; aplicar en la siguiente ventana.

## D4. Multidominio
Segun el video aun no salio (sin fecha). Revisar en la base de conocimiento de Impultienda cuando el conector vuelva.

## D5. Area de miembros = modo 2 (app). Suscripciones = idea a sugerir cuando encaje (via webhook Stripe/Impul Pay); no se aplica sola.
## D6. A/B de landing y checkout: existe, no es prioridad ahora.

## D7. Un producto, muchos subnichos (ganadoras)
Toda oferta GANADORA (ROAS real >=1,8) se modela a si misma para otros subnichos (mismo producto de base, otra landing, angulo, avatar y anuncios), en lo que no funciono o no se probo. Va al [[banco-de-ideas-de-ofertas]] como filas. Ejemplo del video: la misma "Biblia de ensaladas" para emprender gano y para comer sano no.

## D8. Promesa (regla dura, toda oferta nueva/modelada)
"Logra <resultado medible> en <tiempo> mediante <metodo con nombre propio>" + subpromesa debajo ("accederas a ... para que empieces en los proximos <tiempo>"). Vender el DESPUES, no caracteristicas (nada de "300 paginas"). Simple: la entiende una abuela. Palabras del avatar. Mecanismo = causa oculta -> problema -> solucion nueva, con nombre propio. Si Franco dio nombre/promesa, mandan los suyos (NOMBRE Y PROMESA); esto arma lo que el no dio.
## D9. Nombre corto MAGIC (cuando Franco no da nombre)
Magnetico, Avatar, Goal (resultado), Intervalo (tiempo), Contenedor (formato: biblia, metodo, kit).

## D10. Stack (regla dura, toda oferta)
Cada bono mata UNA objecion real del avatar (no tengo tiempo -> version de 10 min; no se por donde empezar -> plan de 7 dias; y si no me sirve -> garantia). Cero bonos de relleno. Valor total del stack 4-10x el precio (tachado coherente). Cantidad: los 3 bonos exactos de la regla 56 (el video usa 5; manda Franco).

## D11. Investigar el problema, no solo el producto (con cautela)
En la Biblioteca de Anuncios buscar tambien el PROBLEMA: si se venden libros fisicos, juegos o cursos para ese dolor = senal de hambre que SUMA puntaje. Pero NO valida sola: la compuerta sigue siendo productos digitales con anunciantes reales en Meta. Nunca lanzar algo solo porque se venden fisicos.

Fuera: precio por pais del video (queda la version del cerebro, D5 de Luca). Contador real vs contador de 15 min: manda la regla de Franco.

## D12. Conector de Impultienda sin cuota = panel por el Chrome de trabajo (Franco 2026-12-11, regla dura)
Si el conector (MCP) da "limite de consultas / maximo diario", o la tarea no necesita el conector: entrar al panel por el Chrome de trabajo (9333, via turnos.py) con `manos.py`/`ojos.py` (CDP, JavaScript que lee/escribe y devuelve texto corto). Orden de preferencia por tokens: 1) JS que llama a lo que usa el propio panel y devuelve JSON recortado; 2) JS que lee el texto puntual; 3) captura miniatura solo si hace falta ver. NUNCA Claude in Chrome (caro en tokens) ni capturas completas. Solo si es realmente optimo (pocos pasos, verificable por artefacto); si es largo o riesgoso, esperar a que vuelva la cuota (se renueva a diario) y anotarlo. Escrituras masivas: de a una tienda (leccion 2026-12-11 cambio masivo secuencial).
