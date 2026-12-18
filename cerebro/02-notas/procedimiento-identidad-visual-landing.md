---
type: nota
created: 2026-10-31
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-10-31 (Franco: la landing nueva quedo plana; pidio una skill visual por oferta)"
aliases: ["Identidad visual de landing", "Procedimiento visual por oferta"]
---

# Identidad visual de la landing (por oferta)

## Punto clave
La estructura (Promesa, Dolores, Beneficios, Presentacion, Garantia, Bonos) es fija. La identidad visual NO: sale de quien compra. Una oferta para padres de chicos se ve lúdica y calida; una oferta para profesionales se ve sobria. Cada landing pasa este procedimiento antes de publicarse.

## 1. Brief visual (antes de tocar CSS)
Escribir 5 lineas, con datos de la oferta (no de gusto):
- Quien compra: edad, rol, situacion (ej. madre/padre de chico 6-10, cansado, a las 19:00).
- Emocion que tiene que sentir al llegar: ej. alivio, complicidad, "esto lo puedo hacer".
- Tono: 3 adjetivos. Ej. calido, divertido, sin sermon.
- Lo que NO debe parecer: ej. clinico, medico, "dieta", cosa seria de oficina.
- Objeto del producto: que se ve en la portada (ej. nuggets dorados, verduras, airfryer).

## 2. Paleta (derivada, no a ojo)
1. Generar la portada del producto con APIMart (ver [[apimart-generacion-de-imagenes]]) con el brief de arriba.
2. Correr `py -3 ~/herramientas/paleta.py <url o png>` sobre la portada o sobre la landing ya armada.
3. Reglas de decision:
   - 1 acento caliente que mande la accion (boton, precio).
   - 1 color de apoyo que lo acompañe (verde, azul o el que pida el objeto).
   - Fondo claro calido. Tinta oscura del mismo tono del fondo (no negro puro).
   - Los neutros tienen un matiz del acento (no grises de 0% saturacion).
   - Si `paleta.py` da 5+ familias de tono: la paleta esta armada por acumulacion, se recorta (BLOQUEAR, ver umbral de seccion 6).
4. El boton de compra usa el color de accion, nunca el de decoracion.

## 3. Tipografia
- Titulares redondeados y gruesos para publico familiar (ej. Baloo 2, Nunito). Cuerpo legible (system-ui).
- Maximo 2 familias. Carga por Google Fonts (permitido) con fallback de sistema.

## 4. Movimiento y capas
- Entradas suaves al hacer scroll (fade + 12px). Respetar `prefers-reduced-motion`.
- Una figura o forma grande de fondo por seccion (curvas, sellos, nubes). Nunca mas de 3 animaciones simultaneas.
- Contador de 15 min: caja con color de accion propio (no el del boton). Ver [[decisiones-oferta-franco-2026-10-29]] (D-contador).
- Barra flotante: sigue la regla de [[decisiones-landings-franco-2026-10-31]] (aparece al llegar a la presentacion, se oculta si sube).

## 5. Imagenes
- Todas las imagenes por APIMart (decision de Franco, 2026-10-31). Costo medido: ~0,0085 USD por imagen.
- Lista minima por landing: portada del producto (hero y presentacion), 1 imagen por beneficio o una tira, 1 sello de garantia, 1 imagen por bono.
- Tandas: pedir OK antes de generar (regla de memoria "APIMart para todas las imagenes").
- Nada de texto ni logos dentro de la imagen (el texto va en HTML).

## 6. Medir antes de publicar (obligatorio)
- `py -3 ~/herramientas/anatomia.py <url>`: tipografias, paleta pintada, botones, estructura por altura.
- `py -3 ~/herramientas/paleta.py <url>`: familias de tono. Umbral unico (igual que landing-auditor 6b): <=3 OK; 4 REVISAR; 5+ BLOQUEAR. Si no mide, SIN VERIFICAR (no entregable).
- `py -3 ~/herramientas/ojos.py foto --url <url>`: capturas por tira de celular para mirar a ojo.
- Chrome de trabajo: `ojos.py abrir`. Al terminar, cerrar solo tus pestanas (`turnos.py cerrar-mias`); nunca matar chrome.exe del 9333 (regla 69).

## 7. Checklist de salida
- [ ] Brief de 5 lineas escrito y coherente con la oferta.
- [ ] Paleta derivada de la portada, familias de tono <= 3.
- [ ] Estructura fija en orden, sin secciones extra.
- [ ] Precio solo con tokens, boton de compra solo en la presentacion.
- [ ] Contador de 15 min, sin testimonios.
- [ ] Mirada en celular (ojos foto) y anatomia sin errores.
- [ ] Chrome de trabajo cerrado.

## Señal de deteccion
- **Estas por dar una landing por lista y el look es "generico" (fondo blanco, tipografia de sistema, sin identidad) → detente: rehacer el paso 1 y 2.**
- **Estas por usar el mismo look en dos ofertas de publico distinto → detente: la paleta sale de cada oferta.**
