---
type: leccion
created: 2026-10-23
tags: [productos-digitales, landings, verificacion]
status: activa
recurrencias: 1
validada: 2026-10-23
moc: "[[moc-productos-digitales]]"
---

# No digas "ya lo publiqué" hasta ver el cambio en la página pública

## Punto clave
Después de cualquier cambio en una tienda, landing, campaña o archivo compartido, releé el resultado desde afuera (curl a la URL pública, ads_get_*, listado de Drive) y recién ahí decí "hecho". Si no pude verificar, decí "lanzado, sin verificar".


## Qué pasó
Le dije a Franco "ya lancé la actualización de la landing con las reseñas" cuando el script en segundo plano había terminado sin imprimir nada. Al verificar con curl la página pública no tenía las reseñas, y el reintento lo bloqueó el sistema. Además mi aviso de "Te quedan 4 pestañas" y similares se apoyaban en estados que no había releído.

## Por qué pasó
Tomé "el comando se lanzó / terminó con código 0" como "el cambio está en vivo". Un script de navegador puede terminar sin guardar (conexión lenta, clic perdido) y las tareas en segundo plano no muestran su salida.

## Cómo evitar
Después de cualquier cambio en una tienda, landing, campaña o archivo compartido, releé el resultado desde afuera (curl a la URL pública, ads_get_*, listado de Drive) y recién ahí decí "hecho". Si no pude verificar, decí "lanzado, sin verificar".

## Señal de detección
Estás por escribir "ya quedó publicado / actualizado / subido" → detente: ¿lo leíste en la página pública o en la API después del cambio?
