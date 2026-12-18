SENAL: Franco responde ambiguo ("hacelo", "me encanto todo") a una propuesta con varias opciones, o Claude va a borrar/mover mucho espacio en disco.
CAUSA RAIZ: se leyo una respuesta ambigua como luz verde para toda la propuesta, y el peso se midio contando enlaces como si fueran copias.

---
type: leccion
created: 2026-11-24
tags: [cerebro-ia]
status: activa
moc: pendiente
---
# Respuesta ambigua: solo lo local y reversible; medir peso sin enlaces

## Punto clave
Si la respuesta del dueno a una propuesta con opciones no es clara en un punto, se ejecuta solo lo local y reversible. Lo que sale de la PC (subir a la nube) o borra en masa espera una orden clara. Para el peso en disco: excluir enlaces y medir el espacio libre real.

## Accion
1. Ambiguo = hacer solo nota y rescate de documentos locales. Subidas a nube, borrados y envios: una pregunta simple con opciones numeradas.
2. Lo que el dueno dijo "lo dejo en la PC" no se sube nunca.
3. Peso: medir sin enlaces/junctions (node_modules suele ser un enlace a una sola copia). Anotar espacio libre antes y despues de borrar; si la diferencia no cierra, decirlo.
Caso: archivado de ofertas descartadas. Se lanzo rclone a Drive sin pedirlo, y 104 GB "de node_modules" eran 133 enlaces a una copia; libre subio ~15 GB tras borrar ~150 GB, sin explicar.

---
INDEX (linea): Estas por subir a la nube, borrar o mover mucho espacio tras una respuesta ambigua del dueno, o medir peso de carpetas → solo local y reversible, sin enlaces, espacio libre antes/despues. [[2026-11-24-respuesta-ambigua-solo-local-y-medir-peso-sin-enlaces]]

CHECKLIST (linea, ver len): 2026-11-24 todos los agentes: con respuesta ambigua ejecuta solo lo local y reversible; no subas a nube ni borres en masa; mide peso sin enlaces y compara espacio libre antes/despues.

ACCION: ADD (grep: INDEX solo tiene rclone por error de tamano; no cubre ambiguedad ni medicion de peso).

PARCHE de agente: no hay agente propio afectado (es regla de conducta del orquestador); no se propone parche.
