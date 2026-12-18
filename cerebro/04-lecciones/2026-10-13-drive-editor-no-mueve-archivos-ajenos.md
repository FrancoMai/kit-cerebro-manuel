---
type: leccion
created: 2026-10-13
tags: [cerebro-ia]
source: "Lautaro, cerebro propio (leccion del 2026-10-13, recurrencia 2026-10-15), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 2
validada: 2026-10-15
moc: moc-cerebro-ia
---

# Un editor de Drive no puede mover archivos de otra persona

## Punto clave
- Antes de prometer mover algo, mirar el owner con get_file_metadata. Si no es la cuenta conectada, que lo mueva su dueno (o que transfiera la propiedad a esa cuenta). Nunca copiar duplicando. - RENOMBRAR si funciona como editor (2026-10-14: 35 carpetas renombradas "SUBIDO - "). Si no se puede mover, al menos marcar el estado en el nombre.


## Qué pasó
Al pasar tandas de POR SUBIR a SUBIDOS, Drive respondio "The caller does not have permission":
carpetas y archivos eran de Nahue y la cuenta conectada al Claude de Lautaro era editora. Ademas
se recomendo de memoria una unidad compartida, que es de Workspace pago y tampoco acepta
archivos de otro dueno.

Recurrencia 2026-10-15: el conector tampoco pudo mandar a la papelera archivos subidos por otra
cuenta. Se hizo desde Chrome: seleccionar con cmd-clic y tecla Delete (va a la papelera,
recuperable 30 dias).

## Por qué pasó
En un Drive personal solo el dueno de un archivo lo cambia de carpeta (doc oficial de Google).
Ser editor no alcanza.

## Cómo evitar
- Antes de prometer mover algo, mirar el owner con get_file_metadata. Si no es la cuenta
  conectada, que lo mueva su dueno (o que transfiera la propiedad a esa cuenta). Nunca copiar
  duplicando.
- RENOMBRAR si funciona como editor (2026-10-14: 35 carpetas renombradas "SUBIDO - "). Si no se
  puede mover, al menos marcar el estado en el nombre.
- Lo que Nahue sube a su Drive personal y el Claude de Lautaro tiene que mover: lo mueve Nahue,
  o se pasa la propiedad a la cuenta del conector de Lautaro.

## Señal de detección
Estás por mover o mandar a la papelera archivos de Drive → ¿el dueño es la cuenta conectada? Si
no: Chrome (cmd-clic + Delete) o que el dueño del archivo lo mueva o transfiera la propiedad.
