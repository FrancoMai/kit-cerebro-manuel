---
type: nota
created: 2026-10-24
tags: [productos-digitales]
source: "Sesion Claude + Franco, 2026-10-23 (hecho y verificado en vivo salvo lo marcado)"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Receta Polonia", "Como se hizo Polonia"]
---

# Como se hizo Polonia: Impultienda, DeepL, ChatGPT y Drive

## Punto clave
Todo se opera desde el Chrome de trabajo (puerto 9333, `~/herramientas/chrome-trabajo`, con sesion de Shopify, Impultienda, DeepL, ChatGPT y Drive). `connectOverCDP` de Playwright se cuelga cuando Chrome esta cargado: usar CDP crudo sobre UNA pestana (WebSocket de `http://127.0.0.1:9333/json`; ejemplos en `~/pl-launch/rawpublish.js`, `gpt2.js`, `gpt10.js`). Una pestana por tarea, cerrada al terminar con `PUT /json/close/<id>` (leccion de pestanas, `limpiar.sh`).

## Impultienda (verificado)
- Crear tienda: Todas las tiendas > Crear nueva tienda > Empezar configuracion > idioma (no se cambia despues), nombre, subdominio, email > "Omitir: voy a pegar mi propio HTML" > Crear.
- Landing: Panel > Diseno de tienda > Contenido = un textarea con el HTML completo. Tokens: `{{price}}`, `{{original_price}}`, `{{savings}}`, `{{currency}}`; boton de compra `<a href="/checkout">`. Las imagenes base64 dentro del HTML se alojan solas al guardar. Escribir con el setter nativo del textarea + evento input y luego "Guardar". Leer siempre lo publicado antes y verificar con curl a la URL publica con `?v=<random>` (cache).
- Precios exactos por pais: activar modo Markets, crear market con pais y moneda PLN; precio base en USD y precio PLN en "Precios por mercado" del ebook. Multidivisa solo convierte.
- Ebook: Diseno de ebooks > Ver mas opciones > "Precio, titulo y mas" (nombre, descripcion, precio, precio original, link de descarga externa). "Subir imagen" = portada del checkout (input file que acepta image/*). Archivos de mas de 50 MB: link externo de Drive.
- Pagos: Configuracion > Pagos. Stripe lo conecta Franco; "Metodos de pago locales" (BLIK) desactivado hasta configurarlo.
- No leer la pagina Meta / Tracking: tiene tokens (el sistema lo bloquea).

## DeepL archivos (verificado)
- Plan de Franco: 20 archivos en total (usados 6). <URL> subir con `setInputFiles` (PDF de 20 MB: timeout largo; maximo 50 MB por llamada).
- El idioma de llegada es de seleccion MULTIPLE: desmarcar espanol; "Iniciar N" debe dar N = archivos. Formalidad informal; imagenes incrustadas activadas (traduce texto dentro de imagenes). Dialogo "Conservar PDF" y "Traducir archivo". Un PDF de 20 MB tarda ~12 min. Descarga con el boton "Descargar ZIP de nuevo" (evento de descarga). Calidad buena y conserva el diseno.

## ChatGPT imagenes (verificado)
- chatgpt.com con la sesion de Franco. Adjuntar con `DOM.setFileInputFiles`, escribir con `Input.insertText`, enviar con clic en "Enviar". El resultado es un `<img src="blob:...">` de 1254x1254: leerlo con fetch del blob y guardarlo. Pedir "cambiar SOLO el texto, mismas posiciones, letras polacas". Ver [[transcreacion-landings-y-anuncios-por-idioma]].

## Clon de landing (verificado)
- Modelo = tienda francesa (`entreprendreavecsagesse-store.myshopify.com/products/sww`). El HTML publico trae el bloque `eos-landing` con CSS y JS. `~/pl-launch/fr/build_pl_from_fr.py` extrae, traduce y arma el HTML. Auditar con `comparar-landing.py` y `auditar-landing.py` (en `~/herramientas`).

## Drive (parcial)
- Carpetas creadas con el conector (create_file con mimeType de carpeta). Subir archivos: Chrome de trabajo, Nuevo > Subir archivo, de a uno. Hacer publica una carpeta NO se pudo: el sistema lo bloquea; lo hace Franco (Compartir > Acceso general > Cualquier persona con el enlace > Lector).

## Limites del sistema (no esquivar)
Agregar permisos propios, hacer publico un archivo de Drive, tocar Business Settings de Meta por navegador y leer tokens quedan bloqueados aunque Franco lo autorice en el chat; se destraban en /permissions o los hace Franco.
