# Propuesta aprendiz 2026-11-30: run.js recibe (paso.js, parte-de-url), no el id de pestana

Accion: UPDATE (parche de prompts; sin leccion nueva, sin linea de INDEX)
Senal: run.js da "no hay pestana" al pasarle el id de `turnos.py pestana`; o falla con paso.js en /tmp en Git Bash.
Causa raiz: el bloque NAVEGADOR comun de los prompts dice "run.js/cdp-page.js reciben ESE id", pero run.js lee argv = [paso, url, out] (verificado en run.js linea 7).
Recurrencia: 1ra vez registrada.

## Parche exacto
En ~/herramientas/*.prompt.md, linea 1 (bloque NAVEGADOR; esta en whop-semanal, whop-verificacion-horaria, whop-verificacion-revision, atencion-diaria, contracargos-diario, contracargos-semanal, paypay-japon-diario), reemplazar:
"(devuelve su id; los scripts run.js/cdp-page.js reciben ESE id)"
por:
"(devuelve su id, para cerrarla; run.js se llama `node run.js <paso.js> \"<parte de la url>\"` y cdp-page.js `<parte de la url> <comando.js>`; paso.js con ruta absoluta de Windows, nunca /tmp)"
Y la plantilla/generador de ese bloque, si existe (grep "reciben ESE id" en ~/herramientas).

## Linea de checklist (<=220)
2026-11-30 | tareas con Chrome de trabajo | Llama run.js con (paso.js, parte de la url) y paso.js en ruta absoluta de Windows; el id de turnos.py es solo para cerrar la pestana.

APRENDIZAJE: verificar la firma de un script (argv) antes de seguir lo que dice un prompt sobre sus argumentos.
