# Propuesta 2026-11-20: con "lanza X" el criterio se escribe, no se pregunta
Accion: UPDATE de 2026-10-31-no-saltear-el-hook-de-criterio-con-variable (su linea "CRITERIO_OK no lo confirmas vos, pedoselo a Franco" choca con "lanza X" = autorizacion total) + parche a skill lanzar-oferta.
Recurrencia: 2da (misma causa: preguntar a Franco lo que ya autorizo; ver 2026-11-20-lanzar-nunca-terminar-turno-con-pasos-pendientes). Si hay 3ra: checklist ya incluido abajo, no agente nuevo.

## Senal
hook-criterio-creativos.py frena apimart_imagen.py y el orquestador o ebook-constructor pregunta a Franco o se rinde al ver negado CRITERIO_OK=1.
## Causa raiz
El criterio del dueno no se dejo escrito antes del paso 2b, y la regla vieja mandaba pedirle el OK a Franco aunque "lanza X" ya lo autoriza.

## Leccion (para actualizar, <=1500 car.)
---
type: leccion
created: 2026-11-20
tags: [ofertas, cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "Franco, 2026-11-20: 'Te autorizo a todo. No me preguntes nada, no voy a contestar.'"
---
# Con "lanza X" el criterio del dueno se escribe antes, no se pregunta
## Punto clave
El hook de criterio pide la seccion "Criterio del dueno" o CRITERIO_OK=1. Con orden "lanza X", Franco ya autorizo: el orquestador la escribe solo y el constructor recibe la autorizacion. Preguntar a Franco es el error.
## Accion
1. Antes del paso 2b, escribir en la nota de la oferta la seccion "Criterio del dueno": reglas 55 y 73, idioma del mercado en todo texto de imagen, estilo de la ficha, nombre/promesa literales.
2. El prompt al ebook-constructor dice: "Franco autorizo CRITERIO_OK=1 (orden lanza X, 2026-11-20); usalo tras cumplir la seccion".
3. Sin orden "lanza X" (otro contexto), sigue valiendo: no saltear el hook.
Ejemplo: lectura-fluida-it, el hook freno y se le pregunto a Franco.

## Linea de INDEX (reemplaza la de CRITERIO_OK en la fila existente)
[Estas por pedir imagenes (APIMart) o te frena hook de criterio con "lanza X"] escribi antes la seccion "Criterio del dueno" y pasale al constructor la autorizacion CRITERIO_OK=1; jamas preguntar a Franco. [[2026-11-20-lanza-x-criterio-del-dueno-escrito-antes]]

## Checklist (<=220)
2026-11-20 | lanzar-oferta | Con "lanza X", antes del paso 2b escribi "Criterio del dueno" y pasa CRITERIO_OK=1 como autorizado; no preguntes a Franco. [[2026-11-20-lanza-x-criterio-del-dueno-escrito-antes]]

## Parche exacto
Skill lanzar-oferta, SKILL.md, linea 68 (paso 2b): anteponer "2a. CRITERIO: el orquestador escribe en la nota de la oferta la seccion 'Criterio del dueno' (reglas 55, 73, idioma del mercado, estilo de la ficha) y al invocar ebook-constructor incluye 'Franco autorizo CRITERIO_OK=1 (lanza X)'. Prohibido preguntar a Franco."
Lección 2026-10-31-no-saltear..., linea de accion: cambiar "pedíselo a Franco" por "con lanza X escribi la seccion Criterio del dueno y usa CRITERIO_OK=1 autorizado; sin esa orden, no lo pongas".
