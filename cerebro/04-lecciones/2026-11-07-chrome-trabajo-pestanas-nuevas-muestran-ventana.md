---
type: leccion
created: 2026-11-07
tags: [cerebro-ia]
source: "yo, sesion 2026-11-07 (Claude), con el dueno como fuente del sintoma"
status: activa
recurrencias: 3
validada: 2026-11-08
moc: moc-cerebro-ia
---

# Chrome de trabajo: pestanas nuevas muestran la ventana y roban el teclado

## Punto clave
- Pestanas nuevas siempre con `Target.createTarget` y `background: true`. Probado el 2026-11-07: 8 s sin restauraciones. - Minimizar con `ShowWindow(h, 7)` (SW_SHOWMINNOACTIVE) y posicion de restauracion fuera de pantalla (-32000). Si Chrome la restaura sola, nace invisible. - VIGILANTE RETIRADO (2026-11-07, orden de Franco): vigilante.exe/.cs y su log estan en chrome-trabajo\retirado-vigilante\.


## Qué pasó

Franco escribe en otra app y, al abrir pestanas nuevas en el Chrome de trabajo (9333), la ventana aparecia en pantalla y le sacaba el teclado. Yo primero le eche la culpa a una pestana de Impultienda sin probarlo; el dueno lo corrigio. Ademas, el vigilante minimizaba la ventana en posicion visible y con activacion: el log del 5 de noviembre tiene mas de 500 restauraciones por hora.

## Por qué pasó

- Playwright `newPage()` y los enlaces `target=_blank` abren pestanas en primer plano; Chrome restaura la ventana minimizada para mostrarla.
- `SW_SHOWMINIMIZED` activa la ventana al minimizarla: cada ciclo le quita el foco a Franco.
- Dejar la posicion de restauracion en (100,100) hace que cualquier restauracion se vea.

## Cómo evitar

- Pestanas nuevas siempre con `Target.createTarget` y `background: true`. Probado el 2026-11-07: 8 s sin restauraciones.
- Minimizar con `ShowWindow(h, 7)` (SW_SHOWMINNOACTIVE) y posicion de restauracion fuera de pantalla (-32000). Si Chrome la restaura sola, nace invisible.
- VIGILANTE RETIRADO (2026-11-07, orden de Franco): vigilante.exe/.cs y su log estan en chrome-trabajo\retirado-vigilante\. El Chrome de trabajo arranca con abrir-oculto.ps1 SIN vigilante; para verlo: mostrar-ventana.ps1; para esconderlo: minimizar-en-pantalla.ps1 -Puerto 9333. Verificado por artefacto: 9333 responde, ventana minimizada, cero procesos vigilante.
- Bucle del vigilante (causa de la sobrecarga): al minimizar, reiniciaba el conteo sin enfriamiento y Chrome la restauraba cientos de veces por segundo, robando foco. Si vuelve a hacer falta un vigilante: enfriamiento de 3 s tras cada minimizado.
- Timer colgado en cdp-page.js: cada `send` dejaba un setTimeout de 20 s vivo y cada comando tardaba ~20 s (medido 20,3 s vs 0,28 s tras limpiar con clearTimeout). Al escribir un cliente CDP: borrar el timer al responder.
- No levantes el Chrome de trabajo solo para probar si estaba cerrado: deja el estado como lo encontraste (regla 43).
- NUNCA `browser.close()` sobre `connectOverCDP`: cierra el Chrome de trabajo entero (me pasó dos veces el 2026-11-07). Para cerrar tus pestanas: `Target.closeTarget`.
- Las ventanas emergentes de extensiones (Minea, AdSparo) son ventanas aparte. Sin vigilante nadie las oculta solo: medi con la lista de ventanas del proceso, no solo con la principal, y si aparecen, cerralas (pestania o ventana) en vez de culpar a la pagina.
- Antes de decir "no aparece" o "ya quedo", mide: pestana de prueba en background y en foreground, y mira el log del vigilante.
- Recurrencia 3 (2026-11-08): la ventana volvio a aparecer con un chat activo y yo le pregunte a Franco que chat lo causo, sin leer antes esta leccion ni la memoria feedback-cerrar-navegador-de-trabajo (regla 35). Ya estaba documentado. Antes de preguntar por un fallo del navegador de trabajo: leer esta leccion y la memoria, y medir el estado (9333, ventana, pestanas) por artefacto. Franco pidio ese estado como regla: ventana nunca visible, sin procesos de fondo, solo se abre por comando o pedido directo.

## Señal de detección

- **Estás por abrir una pestana (newPage, target=_blank, tabs_create) en el Chrome de trabajo, o por tocar minimizar-en-pantalla.ps1, abrir-oculto.ps1 o cdp-page.js → usa background:true, verifica por artefacto (9333 responde, ventana minimizada) y no culpes a una pagina sin probarlo.**
