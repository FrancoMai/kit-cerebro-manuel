---
name: escala-vertical
description: MODO 2 (carril profundo). Convierte una oferta YA VALIDADA Y ESCALADA en "caballo de batalla" - app en vez de libro, upsells dentro de la app, creativos UGC/animados/formatos de la competencia, robots de escala vertical. Usar SOLO cuando Franco diga "escalemos vertical X", "escala vertical X", "modo 2 con X" o "carril profundo X". NUNCA en ofertas nuevas, en testeo ni en lanza/modela/clona: eso es modo 1 y sigue igual.
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py bot-escala oferta-precios anuncios-meta --pieza skill-escala-vertical` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


> Antes de producir, nombra las herramientas y tecnicas que usaria el mejor profesional de este rubro para esta pieza y usalas; no actues un personaje.
> Copy: 1) escribi la version base; 2) magnifica el argumento central x10; 3) escribi el contraargumento mas fuerte del cliente y respondelo en el texto; 4) segui el proceso de un copywriter profesional (investigacion de voz del cliente -> gancho -> prueba -> oferta), nunca 'mejoralo' a secas. Nombre y promesa de Franco siguen literales.


# Modo 2: escala vertical (Franco, 2026-12-11)

Modo 1 (lanza, modela, clona, renovaciones, luca_bot, reglas de hoy) NO cambia en nada.
Esta skill solo actua sobre LA oferta que Franco nombro. Nota de fondo: [[modo-2-escala-vertical]].

## Paso 0 · Candado (obligatorio, antes de cualquier otra cosa)
La oferta tiene que estar VALIDADA y ESCALADA. Se mide con datos reales, nunca de memoria:
1. Escalada (regla RENOVACION EN OFERTA ESCALADA de CLAUDE.md): la misma oferta ACTIVA en 5+ mercados
   (activo = gasto hoy + ultimos 7 dias en las 3 cuentas (TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O; Franco 2026-12-18), regla 60). Fuente:
   `02-notas/tabla-rendimiento-por-mercado.md` (mercados_tabla.py) + `herramientas/logs/bot-luca-ultimo.md`.
2. Vendiendo: ventas reales de Impultienda en esos mercados (no Meta).
3. Buena ganancia: ROAS real del conjunto de mercados, ultimos 7 dias cerrados, >= 1,8 (umbral de ganadora vigente)
   y ganancia neta positiva (venta x 0,948 - gasto). PROVISORIO hasta que Franco fije otro numero.
Si falla cualquiera: NO se hace nada y se responde en 2 lineas:
"Acordate: el modo 2 es solo para una oferta validada y escalada. Hoy <oferta> esta en <N> mercados con ROAS <x> (faltan <lo que falta>)."
Aunque Franco insista sin decir "igual", se le recuerda una vez; con "igual"/"hacelo igual" se sigue (orden directa, regla 28) y se anota en el diario.

## Paso 1 · Ficha del modo 2
Carpeta `_staging/modo2-<oferta>/` (candado-oferta.py como en las ofertas) con `estado.md`: mercados, ROAS, ticket, AOV,
que frentes se activan y en que orden. En [[registro-pruebas-meta-ads]] toda prueba de esta oferta va marcada MODO2.

## Los 6 frentes (se activan de a uno, en este orden, cada uno con su verificacion)

### A · App en vez de libro (Area de miembros de Impultienda)
Fuente: base de conocimiento oficial de Impultienda (consultada 2026-12-11), plan Unlimited.
- Crear: impultienda_crear_area_miembros -> configurar_area_miembros (nombre de la app = nombre de la oferta, idioma, Multidivisa o Markets).
- Contenido: el libro pasa a MODULOS (guardar_categoria_miembros / guardar_contenido_miembros): un tema por modulo, texto + imagen + video corto;
  goteo por dias para habito diario; archivos con cargar_archivo_miembros (https publica, <=50 MB); videos con cargar_video_miembros + estado_video_miembros.
- Upsells dentro de la app: productos de acceso (guardar_producto_acceso) con "Mostrar en la app" = aparecen en "Mas para vos";
  pagina de venta propia por producto (guardar_pagina_venta_producto_miembros, sin scripts). Post-compra en Marketing > Upsells post-compra (solo tras el acceso principal).
- Precios por pais: precio_por_pais por market. Pago unico con Impul Pay o Stripe; suscripcion SOLO Stripe.
- Landing del area: HTML propio (guardar_landing_miembros) con {{checkout_url}} {{price}} {{original_price}}; misma estructura ganadora de 8 bloques y reglas 56 y 74.
- Criterio de Lauti (postcompra/SKILL.md Paso 6, kit 20/11): cero PDF, una sola pantalla con lo comprado y debajo lo no comprado bloqueado con boton de compra, desbloqueo por el mail de compra, "dia 1" que lo haga empezar, link al grupo/soporte en gracias, nada que se cobre sin existir. El area de miembros ya trae todo eso; lo unico que no trae son herramientas con JavaScript (cronometro, checklist): el texto del area se guarda sin scripts. Se suman solo si el producto las necesita, como contenido "Link".
- Pixel, CAPI, Clarity y Utmiflow igual que cualquier tienda (reglas 23, 68 y Vigentes).
- DECIDIDO (Franco, 2026-12-11): como lo hace Lauti: en vez del PDF, una web con login por email, que muestra EXACTO lo que el cliente compro (principal, bonos, upsells), se siente su espacio unico y premium, muy simple y estetica; adentro, upsells nuevos unicos y muy valiosos creados por Claude, comprables en 1 clic sin friccion (meta: vender sin anuncios).
- SIN CONFIRMAR: compra en 1 clic con la tarjeta ya guardada. La doc de Impultienda dice solo "va a pagar con su email ya cargado" (no tarjeta guardada). Preguntar a Impultienda antes de prometerlo; no se construye backend propio de pagos.

### B · Creativos nuevos (UGC, animados, formatos de la competencia)
1. Investigar formatos: Biblioteca de Anuncios (ads_library_search) del nicho y nichos parecidos en los mercados donde corre; skills espia-ofertas y desarme-completo;
   receta de Lauti `de-link-a-creativos` (leer del kit, ver "Kit de Lauti"). Salida: tabla formato -> cuantos anunciantes, dias activos, ejemplo.
2. Producir por formato, de mas probado a menos:
   - UGC a camara: metodo-6c y ugc-dopamina (ya instalados) + la "escalera de 6 variantes" de la plantilla 2 de anunciante-supremo.
   - B-roll + voz, Claymation, 3D explicador (tipo Zack D Films), viral macro, musical: plantillas 1-4 y anuncio-* de anunciante-supremo.
   - Sets de variantes: cada anuncio cambia UN solo eje (gancho / estructura / puesta en escena / voz / corte) y reusa clips ya pagados.
3. Costo: cada script muestra el costo y corre con `--si --max-usd N`. Primer anuncio de cada formato = piloto de 1; el lote recien si el piloto se ve bien.
4. Siguen en modo 2: idioma del mercado (CERO INGLES), voz Gemini o la del motor, sin marca de agua (64), UTM (20), cuenta (60), borrar lo reemplazado (65), vigia de aprobacion.
   DECISION DE FRANCO PENDIENTE: si las reglas de formato del modo 1 (59, 61, 63) valen o no para estos formatos.
5. Suben como RENOVACION (regla RENOVACION EN OFERTA ESCALADA): campana nueva, nunca conjunto en la original.

### C · Manejo de anuncios y presupuesto
- Robots de ejemplo de Lauti (esqueletos-robots/): escalera_topes (busca el tope de costo), freno_de_mano (corta en el dia el escalado que pierde fuerte),
  cola_diaria (prende N conjuntos nuevos por mercado y dia), auditor_y_freno_de_reglas (juzga cada decision).
  Se adaptan a meta_ads.py, corren SIEMPRE primero en simulacro (2+ noches) y pasan a real solo con OK escrito de Franco (regla 14).
- Skills ya instaladas y dormidas en modo 1: bot-de-escala (surfeo por franja), escala-madrugada, jurado (alarmas de renovacion).
- DECISION DE FRANCO PENDIENTE: si las campanas de esta oferta salen de luca_bot.py o conviven.

### D · Landing y checkout
Clarity diario (ya existe), desarme-completo y evaluar-landing sobre las 3 mejores de la competencia del nicho; un cambio por vez, medido.

### E · Organico
programar-reels-organicos + meta_organico.py (kit de Lauti): reels de los creativos aprobados en la pagina y en Instagram por API oficial.
Requiere la app de Meta con pages_manage_posts e instagram_content_publish (la app se publico el 10/12; permisos SIN VERIFICAR). Nunca navegador en Facebook.

### F · Medicion
Cada semana: ticket promedio, toma de upsells en la app, ROAS por mercado, decisiones de los robots (acertadas o no). Se reporta, no se cambian reglas solas.

## Kit de Lauti: como se usa sin ensuciar el modo 1
Las piezas del 25/11 NO se instalan en ~/.claude/skills (si estan ahi se disparan solas en cualquier chat).
Se leen o se copian a la carpeta de la oferta cuando el frente las necesita:
`git -C ~/2docerebro-lautaro-cuvalo show origin/main:<ruta>` (ej. claude/skills/anunciante-supremo/SKILL.md, herramientas/esqueletos-robots/README.md).
anunciante-supremo completo (Node + Remotion, npm install ~300 MB) se instala UNA vez en `_staging/modo2-motor/` con `git archive`, no en ~/.claude.
No se usan nunca: pexels_bajar.py (regla 63) y tab_fija.py (regla 69).

## Decisiones de Franco (2026-12-11) - MANDAN sobre lo de arriba
Estado: PREPARADO, NO EJECUTADO. Nada del modo 2 corre hasta que Franco diga "escalemos vertical X".
1. App: compra en 1 clic con tarjeta guardada esta confirmada en el POST-COMPRA de Impultienda (Stripe e Impul Pay con tarjeta; doc oficial), NO dentro de la app ("Mas para vos" lleva al pago con el email cargado; paginas de producto sin scripts). Franco: si Impultienda limita, se hace a nuestra manera. PRIORIDAD ABSOLUTA de la app (Franco 2026-12-11): que el cliente siga comprando upsells adentro; upsells con HTML y JUEGOS son clave.
   PRUEBA DECISIVA (cuando el plan Unlimited este activo, desde 2026-12-14): en un area de prueba, pagina de venta de un producto dentro de la app con un juego SOLO CSS (ruleta o raspadita sin JavaScript, con :target o casillas). La doc de Impultienda dice que guarda HTML+CSS sin scripts y que los juegos solo CSS se mueven (lo dice del editor de post-compra). Terminado = el juego gira en celular real y el boton lleva al pago. PASA = app de Impultienda. FALLA = app propia (web con login por email + upsells con juego que compran en una tienda clasica de Impultienda, cuyo post-compra si tiene 1 clic y juegos). Plan B intermedio: el juego vive en una Pagina de tienda clasica (acepta HTML propio) enlazada desde un banner o contenido "Link" de la app.
2. Creativos: todos los formatos de Lauti (UGC, animados, 3D, musicales, competencia) con el motor y el estilo de Lauti. Del modo 1 queda SOLO 1 video por tanda con nuestro estilo clasico (interpretacion de Claude, confirmar). Las reglas 59, 61 y 63 NO aplican al resto de la tanda del modo 2. El modo 1 no cambia.
3. Robots: "Luca 2" = robots de Lauti en SIMULACRO 7+ dias sobre la oferta, comparando cuanto habrian ganado vs lo que hizo luca_bot.py. Mientras, manda luca_bot.py tal cual. Luca 2 es un script aparte: nunca toca luca_bot.py ni su plan.
4. Vida del cliente: vender dentro de la app + email marketing (Brevo por Impultienda: impultienda_automatizacion_brevo) a los que ya compraron. Los anuncios siguen igual.
5. Goteo: 1 modulo por dia.
6. Contracargos: usar el registro de acceso a la app como evidencia (procedimiento-contracargos-diario).
7. Medicion y optimizacion: analisis diario (ticket por cliente, que compra y que no, toma de cada upsell, ROAS por mercado), reporte cada 4 dias, bot que optimiza app y upsells (dentro de la franja 01:00-04:00, regla 72).
8. Suscripciones: solo Stripe.
9. Organico: SOLO en la pagina de Facebook de la oferta (no Instagram). Cada video lleva una palabra en el copy; quien la comenta recibe un mensaje privado con el link y el descuento de la oferta. Via oficial: Messenger "private replies" (1 mensaje por comentario, doc oficial Meta); permiso pages_messaging de la app SIN VERIFICAR.
