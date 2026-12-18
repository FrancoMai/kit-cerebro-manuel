---
type: nota
created: 2026-11-29
tags: [cerebro-ia, productos-digitales]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-29 (chat de la oferta del bebe, modelada de BebeZen)"
---
# Ingenieria inversa: modelar BebeZen (Somn bebe RO) 2026-11-29

## Punto clave
Lo que mas costo NO fue la oferta: fue elegir bien la carpeta, lanzar al trabajador y arreglar cosas rotas por otros chats.
Regla: carpeta fija + id del competidor al arrancar, prompt del trabajador en archivo, y antes de reescribir una herramienta compartida leer su version actual.
Las imagenes de la landing (oferta y bonos) se verifican mirando QUE muestran, no solo que existan.

## Que paso (en orden)
1. Pedido: modelar BebeZen (page id 2046...) M1, nombre y quiz con datos, fecha 30/11.
2. ERROR 1 (carpeta equivocada): un trabajador anterior compactado armo la Biblia en Comic dentro del chat del bebe. Causa raiz: prompt "segui en <carpeta>" + carpeta elegida tarde. Fix: `candado-oferta.py --id <page id>` (CARPETA EQUIVOCADA si la carpeta no menciona el id) en lanzar, modelar y clonar.
3. ERROR 2 (prompt cortado): PowerShell 5.1 corto un `$p` multilinea con comillas. Fix: instrucciones en `workerN.txt` y prompt de 1 linea "Lee el archivo X y cumpli todo".
4. ERROR 3 (Headroom): el perfil de PowerShell envolvia `claude` con headroom y el trabajador fallo. Fix: se quito el envoltorio. CORRECCION de Franco: solo Headroom sale; PowerShell se usa normal (yo habia escrito "-NoProfile" de mas: sobre-corregir tambien es error).
5. ERROR 4 (sed con \U): un reemplazo con sed rompio texto de 3 skills (mayusculas y ruta). Fix: script .py con find/replace exacto y verificacion. Regla: ediciones de texto con barras o rutas Windows = Python, no sed.
6. ERROR 5 (pisada entre chats): otro chat reescribio candado v3 y borro el `--id`. Fix: re-agregarlo encima de v3. Regla: herramienta compartida = leer version actual justo antes de escribir.
7. ERROR 6 (verificador demasiado amplio): la regla nueva de nombre corto hacia fallar fichas viejas. Fix: aplicar solo a fichas creadas desde la fecha de la regla.
8. Lanzada: camp <ID>, 79 RON, sin quiz, M1. Despues Franco marco imagen de oferta y bonos flojas (escena / paginas internas en vez de tapas): se rehicieron (bundle sin fondo con -75% y tapas reales) y landing-auditor aprobo en la vuelta 2.
9. Regla nueva de Franco: promesa larga (>~60 caracteres) = nombre corto de 3-7 palabras en tapa y producto.

## Que hacer distinto la proxima (calidad, velocidad, tokens)
- Al arrancar: `candado tomar <carpeta> --id <page id>` ANTES de leer nada mas. Ahorra el desvio entero.
- Trabajador `claude -p`: siempre archivo de instrucciones + claude.exe directo. Nunca prompt multilinea en PowerShell.
- Landing: bloque 3 = libro principal + bonos como libros, sin fondo, con descuento; bloque 8 = tapas reales. El landing-auditor lo mira en la miniatura en la primera vuelta (ya quedo en su punto 6a).
- Nombre corto desde la investigacion (campo `nombre_corto` de la ficha), no despues del lanzamiento: rehacerlo con videos ya en Meta cuesta mucho.
- Cuando Franco corrige un alcance ("solo Headroom"), cambiar SOLO eso; no extender la regla.
- Tokens: este chat llego a ~300k por arreglar herramientas del cerebro en el mismo chat de la oferta. Arreglos de infraestructura grandes = trabajador o agente aparte con prompt angosto; el chat de la oferta solo orquesta.

## Razonamiento que funciono
- Buscar la causa raiz (por que el trabajador eligio la carpeta) en vez de solo mover archivos.
- Probar cada arreglo con un caso real (Biblia con id 2046 = exit 1; somn = TOMADA).
- Verificar en vivo como visitante de Rumania desde el celular antes de decir "listo".

Relacionadas: [[2026-11-29-una-oferta-un-solo-orquestador-candado]] [[feedback-headroom-no-se-usa]] [[2026-11-19-nombre-del-producto-es-el-que-dio-franco]] [[ingenieria-inversa-auditoria-cerebro-2026-11-29]]
