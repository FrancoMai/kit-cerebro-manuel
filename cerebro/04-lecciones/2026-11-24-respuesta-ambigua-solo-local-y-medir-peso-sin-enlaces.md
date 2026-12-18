---
type: leccion
created: 2026-11-24
tags: [cerebro-ia]
status: activa
moc: "[[moc-cerebro-ia]]"
---
# Respuesta ambigua: solo lo local y reversible; medir peso sin enlaces

## Punto clave
Si la respuesta del dueno a una propuesta con opciones no es clara en un punto, se ejecuta solo lo local y reversible. Lo que sale de la PC (subir a la nube) o borra en masa espera una orden clara. Para el peso en disco: excluir enlaces y medir el espacio libre real.

## Accion
1. Ambiguo = hacer solo nota y rescate de documentos locales. Subidas a nube, borrados y envios: una pregunta simple con opciones numeradas.
2. Lo que el dueno dijo "lo dejo en la PC" no se sube nunca.
3. Peso: medir sin enlaces/junctions (node_modules suele ser un enlace a una sola copia). Anotar espacio libre antes y despues de borrar; si la diferencia no cierra, decirlo.
Caso: archivado de ofertas descartadas. Se lanzo rclone a Drive sin pedirlo, y 104 GB "de node_modules" eran 133 enlaces a una copia; libre subio ~15 GB tras borrar ~150 GB, sin explicar.
