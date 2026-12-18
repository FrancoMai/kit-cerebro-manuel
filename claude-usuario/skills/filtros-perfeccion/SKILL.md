---
name: filtros-perfeccion
description: Pasa TODO entregable (landing, creativo, video, producto, mail, tienda) por 2 a 5 filtros de perfeccion antes de mostrarselo al dueno; cada filtro encuentra lo que esta mal, lo arregla y vuelve a renderizar. Usar SIEMPRE antes de entregar algo hecho para una oferta, y cuando el dueno diga "filtros", "pasalo por los filtros", "revisalo a tope", "que no me llegue nada mal hecho".
---

# Filtros de perfeccion (regla 71)

Nada llega al dueno sin pasar minimo 2 filtros (landing, creativos y producto: los 5).
Cada filtro: MIRAR el artefacto real (screenshot al 100 % en celular 390 px, frames del
video, paginas del producto) -> listar defectos concretos -> ARREGLAR -> volver a mirar.
Un filtro que no encontro nada que mejorar no cuenta: se mira de nuevo con mas exigencia
(minimo 3 defectos por filtro en la primera vuelta, ver memoria mejorar-lo-existente).

## Los 5 filtros, en orden
1. REFERENCIA: lo comparo lado a lado con la pieza que copio (landing ganadora, winner).
   Si no vi la referencia real, frena aca y conseguila. Estructura, cantidad de imagenes,
   densidad visual y nivel de produccion igual o mejor que la referencia.
2. VISUAL: screenshot completo en celular. Cada bloque tiene imagen o mockup real
   (nunca solo texto), jerarquia clara, nada cortado, tildes bien, sin restos de IA
   (manos, texto deformado), formato correcto (videos 9:16).
3. VENTA: el cliente en 5 segundos entiende que es, para quien, cuanto sale y que recibe.
   Gancho, promesa, prueba, bonos con imagen, garantia, CTA repetido; precio y tachado
   x3,5; palabra "PDF" = 0; idioma nativo sin calcos.
4. REGLAS: pasa las reglas duras que tocan (25, 31, 37, 40, 54, 55, 59, 61) y la skill
   especifica (/evaluar-landing para landings, auditoria de imagen de /creativos).
5. OJO FRESCO: otro motor lo revisa sin mi contexto (Codex por codex_tarea.py, o un
   subagente con solo el archivo y el objetivo). Lo que encuentre se arregla.

## Entrega
Al dueno va solo la version final + una linea: "pasó N filtros; arreglé: a, b, c".
Si algo no se pudo arreglar (falta referencia, producto inexistente), se dice antes
de entregar y no se entrega como terminado.
Registro de cada pasada en _staging/<entregable>/filtros.md (defectos y arreglos).
