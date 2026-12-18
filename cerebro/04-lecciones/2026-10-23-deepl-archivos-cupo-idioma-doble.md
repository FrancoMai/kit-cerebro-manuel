---
type: leccion
created: 2026-10-23
tags: [productos-digitales, traduccion, deepl]
status: activa
recurrencias: 1
validada: 2026-10-23
moc: "[[moc-productos-digitales]]"
---

# DeepL: el cupo son archivos x idiomas, y un diálogo esconde el botón

## Punto clave
Antes de iniciar, leé el botón: "Iniciar N traducciones" debe dar N = cantidad de archivos. Desmarcá el idioma que no querés con su casilla (input checkbox, `force`). Contestá el diálogo del PDF. Para esperar el resultado, no uses un texto genérico como "traducidos" (aparece en "0 de 3 traducidos"): esperá "Traducido"/"Descargar". Archivos de 20 MB tardan en subirse por CDP: poné timeout largo.


## Qué pasó
Al traducir la Guía 1 a polaco, el selector de idioma de llegada vino con español y al sumar polaco quedó "español y polaco": el botón decía "Iniciar 2 traducciones" y habría gastado 2 de los 20 archivos del plan. Además "Iniciar" no hacía nada visible porque, con "Formato de descarga en PDF: Preguntar siempre", abre un diálogo (Conservar PDF / Word) que hay que contestar y confirmar con "Traducir archivo".

## Por qué pasó
El selector de idioma de DeepL en archivos es de selección múltiple (casillas), no de elección única; y el cupo (20) cuenta cada idioma de llegada por archivo.

## Cómo evitar
Antes de iniciar, leé el botón: "Iniciar N traducciones" debe dar N = cantidad de archivos. Desmarcá el idioma que no querés con su casilla (input checkbox, `force`). Contestá el diálogo del PDF. Para esperar el resultado, no uses un texto genérico como "traducidos" (aparece en "0 de 3 traducidos"): esperá "Traducido"/"Descargar". Archivos de 20 MB tardan en subirse por CDP: poné timeout largo.

## Señal de detección
Estás por apretar "Iniciar traducciones" en DeepL → detente: ¿N = archivos?, ¿solo el idioma de llegada que querés?, ¿diálogo del PDF contestado?
