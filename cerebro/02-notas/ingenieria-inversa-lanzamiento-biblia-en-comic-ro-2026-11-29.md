---
type: nota
created: 2026-11-29
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-28/29 (Franco pidio ingenieria inversa del chat)"
---

# Ingenieria inversa: modelado "La Biblia en Comic" RO (2026-11-28/29)

## Punto clave
Salio LANZADA (camp <ID>, tienda biblia-benzi-desenate, 79 RON, inicio 30/11), pero con ~4 vueltas evitables: dos chats armando la misma oferta, prompt cortado por comillas, libro en formato equivocado (infografia en vez de comic) y videos/landing rehechos despues. Con las 6 reglas de abajo sale en 1 vuelta.

## Que paso (en orden)
1. Espia (modelo-espia) primero, con busqueda profunda en 8 idiomas: buena decision, dio los datos de nombre, mercado, quiz y objeciones en 1 agente (137k tokens).
2. Lanzador `claude -p "$p"` desde PowerShell: las comillas del nombre cortaron el prompt; el trabajador recibio "modela" y contesto pidiendo datos. Arreglo: prompt por stdin (`Get-Content -Raw f | claude -p`).
3. El trabajador de OTRO chat (oferta del bebe, link 2046...) se compacto, vio la carpeta de la Biblia y la armo encima: landing pisada, pixel duplicado (<ID> sin uso), ebook doble; la del bebe nunca se armo. Error de Claude. Arreglo: candado-oferta.py + hook-candado-oferta.py (v3) + regla en CLAUDE.md.
4. Libro principal salio "infografia realista" (regla por defecto) aunque el nombre dice COMIC. Franco lo rechazo. Rehecho: 60 pags comic, 4 vinetas, texto en rumano dentro de la imagen, OCR 60/60, ~0,90 USD.
5. Al cambiar el libro, videos y landing seguian con paginas viejas: 2 pedidos mas de Franco (videos + imagen de oferta comic).
6. Franco vio "Biblia in Benzi Desenate" traducido por Chrome como "en los comics" y creyo que era error: es el rumano correcto. Faltaba darle la traduccion literal al lado.

## Razonamiento que sirvio (repetir)
- Nombre con complemento de segmento: decidido por datos (3/5 competidores dicen la edad en anuncio/landing, "para que edad" en FAQ de 2/2, 6-14 = rango del unico digital que escala), no por gusto.
- Quiz: 0/6 anunciantes lo usan -> NO.
- Mercado: Rumania por regla CPM + 0 competidores (riesgo: cero competencia puede ser cero demanda; se mide con los 15 USD).
- Objecion "solo digital / pantallas" (angulo de Franco): no sacarlo de la tablet, cambiar contenido vacio por algo para toda la vida en la misma tablet; mas: Biblia real o resumida, edad, entrega, sin internet, imprimible, garantia.
- Costo del libro: traducir un PDF ajeno = NO (derechos de autor, riesgo de cuenta/pagos); 1000 pags = barato (~9 USD) pero lento de revisar; 60 pags = mejor calidad por dolar. APIMart medido: ~0,009-0,015 USD por imagen.
- Promesa interna (no publica): si vende, se hace o consigue el libro completo. Nunca decir "parte/tomo" ni "toda la Biblia".
- Imagen de oferta: solo el fondo con IA; portadas reales y precio con Pillow (cero numeros inventados, 0,015 USD).

## 6 reglas para la proxima (calidad, velocidad, tokens)
1. Al recibir lanza/modela: `candado-oferta.py tomar` ANTES de todo; prompt del trabajador por archivo+stdin con carpeta fija y `$env:CEREBRO_DUENO`.
2. El FORMATO que nombra la oferta (comic, coloreo, recetario) manda sobre el estilo por defecto del ebook; se decide en la ficha antes de la portada, mirando 5-10 paginas de la referencia.
3. Cambia el libro = en el mismo pedido se rehacen videos (solo paginas), anuncios (regla 65), carrusel, beneficios e imagen de oferta.
4. Texto en otro idioma mostrado a Franco = original + traduccion literal al lado (evita falsas alarmas).
5. Trabajadores largos en `claude -p` en segundo plano y el chat principal solo lee la linea final de estado.md: este chat llego a ~310k por contexto acumulado; abrir chat nuevo por etapa grande (oferta / correcciones post-lanzamiento).
6. Para frenar un trabajador viejo: anotar su PID al lanzarlo (en estado.md); TaskStop no mata el claude.exe hijo.
