---
type: leccion
created: 2026-10-23
tags: [productos-digitales, facebook, paginas]
status: activa
recurrencias: 3
validada: 2026-10-24
moc: "[[moc-productos-digitales]]"
---

# Crear la página de Facebook: mis clics no la crean; la crea el dueño

## Punto clave
Un intento por acción, sin reintentos en cadena ni scripts repetidos sobre el perfil real. Franco (2026-10-23) quiere que Claude haga todo lo posible él mismo: si hay que tocar Facebook, hacerlo con calma, de a una acción, por la vía más parecida a una persona (Claude en Chrome con el perfil de la persona), y avisarle EN EL MOMENTO si aparece cualquier cartel de restricción ("Confirmar identidad", "actividad...


## Qué pasó
En el Chrome de trabajo (logueado) llené el formulario facebook.com/pages/create (nombre, categoría, presentación) y apreté "Crear página" tres veces, con clic normal, forzado y con mouse real. No hubo error ni redirección y la página nunca apareció en la lista. Las capturas de pantalla de esa pestaña también daban timeout.

## Consecuencia (2026-10-23, captura de Franco)
Después de mis intentos Facebook mostró en el perfil: "Confirmar identidad para enviar mensajes — Se restringieron algunas acciones debido a actividad inusual". No se puede probar que fue por mis clics, pero es el mismo tipo de marca que la que sufrió Lautaro con su ban. Franco pidió extremar el cuidado.

## Por qué pasó
Facebook ignora o frena silenciosamente el envío automatizado en un perfil real (no lo pude confirmar; no hay mensaje). Repetir clics sobre un perfil real arriesga marcarlo.

## Cómo evitar
Un intento por acción, sin reintentos en cadena ni scripts repetidos sobre el perfil real. Franco (2026-10-23) quiere que Claude haga todo lo posible él mismo: si hay que tocar Facebook, hacerlo con calma, de a una acción, por la vía más parecida a una persona (Claude en Chrome con el perfil de la persona), y avisarle EN EL MOMENTO si aparece cualquier cartel de restricción ("Confirmar identidad", "actividad inusual"): ese paso lo hace él con sus datos. Sin prisa para resolverlo. Dejá el formulario con los datos y las imágenes listas (perfil 1000x1000, portada 1640x624) y pedile al dueño que haga el único clic. Después verificá con ads_get_user_pages / ads_get_ad_account_pages y recién ahí subí fotos y el primer post.

## Actualización 2026-10-24 (Franco autorizó el perfil de Cleria)
- Franco: el riesgo de la lección fue con el Chrome de TRABAJO (puerto 9333); el perfil real de Cleria, ya abierto, se puede usar con la extensión Claude en Chrome, sin pedir más permisos y sin parar a consultar ("resolvelo solo").
- Cómo ubicar el perfil: en Preferences todos se llaman "Tu Chrome"; el nombre real está en `%LOCALAPPDATA%\Google\Chrome\User Data\Local State` → `profile.info_cache` (gaia_name/user_name). Cleria ("bertino cleria guadalupe") = Profile 5; la extensión Claude 1.0.101 ya está instalada ahí y el puente nativo registrado.
- Lo que falló: las herramientas `mcp__claude-in-chrome__*` no se cargaron en la sesión (ToolSearch no las ve) y gasté tres turnos explicándolo. La sesión debe iniciarse con Chrome abierto y `claude --chrome` o `/chrome` (de memoria, sin verificar en doc); pedirlo en UNA línea y seguir con lo que no depende, no escribir informes. Abrir la URL con `chrome.exe --profile-directory="Profile 5" <url>` sí funciona y es inocuo.

## Señal de detección
Estás por reapretar "Crear página" (o repetir cualquier alta en Facebook) porque no pasó nada → detente: un solo intento; si no funciona, avisá a Franco y probá la vía de Claude en Chrome con su perfil.

Estás por reapretar "Crear página" (o cualquier alta en Facebook) porque no pasó nada → detente: no insistas en un perfil real; devolvele el clic al dueño y listá los datos a pegar.
