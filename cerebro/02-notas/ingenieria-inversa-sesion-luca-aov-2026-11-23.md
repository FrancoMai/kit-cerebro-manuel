---
type: nota
created: 2026-11-24
tags: [cerebro-ia, productos-digitales]
status: activa
moc: moc-cerebro-ia
source: "Claude, sesion 2026-11-23/24 (llamada Luca + AOV)"
---
# Ingenieria inversa: sesion llamada Luca + AOV (2026-11-23/24)

## Punto clave
El pedido era transcribir la llamada de Luca, resumirla y aplicar los cambios a las ofertas NUEVAS. Terminó en una sesión de ~300k tokens que tocó tiendas vivas, tiendas pausadas, Portugal, 45 libros y un /goal que no podía cerrarse.
Regla nueva: un objetivo por chat. Antes de ampliar el alcance, avisarle a Franco en una línea y abrir otro chat.

## Que paso (orden real)
1. Transcribir. Primero se probó Whisper (falló PyAV), después Gemini 2.5 (dio 404) y al final funcionó Gemini 3.8-flash por Files API. Se perdieron 2 vueltas.
2. Resumen y decisiones D41-D49. Bien: corto y guardado.
3. El alcance creció: precios en tiendas vivas, A/B, bumps, Portugal, 45 libros, juegos S/O. Todo lo pidió Franco, pero nunca le avisé que nos íbamos del objetivo (regla 33 d).
4. Errores y vueltas atrás:
   - Agentes tocaron tiendas pausadas y hubo que revertir.
   - Un agente cambió el precio B en un test que medía otra cosa.
   - En Italia el tachado quedó mal (fijar_precio no cambia precio_por_pais).
   - generar_ebook pisó portadas.
   - El botón Guardar quedó frenado por un permiso.
5. /goal con una condición que dependía de Franco: los UTM de Italia S/O necesitaban su permiso. El objetivo no podía cumplirse y el chat quedó girando.

## Mejoras (que cambia la proxima vez)
- Transcribir: directo Gemini 3.8-flash por Files API (mp3 mono 32k). Whisper queda solo de respaldo.
- Tiendas vivas: antes de mandar agentes a tocar tiendas, armar UNA lista blanca de tiendas con campaña ACTIVE en Meta. Pasarles solo esos IDs y prohibirles cualquier otra.
- Tests A/B: pasarle al agente la lista exacta de tests y qué variable mide cada uno. Solo puede tocar el precio en los tests de precio.
- Cada cambio de precio se verifica en este orden: fijar_precio, después precio_por_pais del país, después la página en vivo (tachado = final/0,25).
- Libros: anotar la portada antes de generar_ebook y reponerla después.
- /goal: la condición solo puede incluir lo que Claude hace solo. Lo que necesita a Franco va en la condición como "o anotado como pendiente de Franco".
- Tokens: un chat por objetivo (llamada / precios en vivas / auditoría). Al pasar 150k, cerrar con /orden y abrir uno nuevo.
- Agentes en paralelo con prompt angosto y salida a archivo. Ya es regla 54; esta vez se cumplió a medias.
- Alcance del auditor = alcance del pedido. Si encuentra algo que no tiene que ver (ej. UTM de un anuncio viejo cuando se pidio mejorar pre y post compra), va como aviso de una linea y NUNCA frena el cierre. Caso: el /goal de la noche quedo trabado horas por eso.
- UTM: antes de decir que faltan, mirar impultienda_campanas_utm (ventas con utm_source=facebook). url_tags vacio en el creativo NO prueba nada: S/O IT tenia 12 de 13 ventas con UTM (2026-11-24). Falsa alarma = no tocar anuncios que venden.
