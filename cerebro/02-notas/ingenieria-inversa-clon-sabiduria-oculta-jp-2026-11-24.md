---
type: nota
created: 2026-11-24
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "medido en la sesion 2026-11-24 (logs de _staging/oferta-sabiduria-oculta-jp)"
---

# Ingenieria inversa: clon Sabiduria Oculta Italia -> Japon (2026-11-24)

## Punto clave
Cuando arranco, el clon salio en ~1 h 10 min (14:03 a 15:14) con 11 corridas `claude -p` y una sola vuelta de correccion: es el mejor clon hasta hoy.
Lo caro fue lo de alrededor. Primero, horas borrando y archivando tiendas por un medidor de espacio que solo arreglaba el soporte. Segundo, traducir con Claude un libro de 840k caracteres (~1-3M tokens).
Lo que funciono fue un orquestador `claude -p` con la tarea entera escrita en un archivo, trabajadores de prompt angosto y un chat principal liviano.

## Medido
- Tiempo del clon: 71 min desde la orden hasta ACTIVO. Tienda, cobro, 13 libros IA, 14 portadas, 4 videos JP, Meta 1-1-4, 2 auditores y cierre.
- Trabajadores: T traduccion, M medios, C cobro, S libros IA, I imagenes, MT Meta, L y L2 libro principal, AU auditores, F correcciones, AC activar. clon-auditor dio CORREGIR una vez (3 fallas), meta-auditor una.
- Libros I-II, por la cuota de Gemini:
  - 144 de 358 paginas con Gemini, despues 429.
  - El resto lo tradujo Claude: ~350k tokens de salida, mas el contexto que se relee.
  - El armado del PDF (montar_ja.py) quedo sin correr porque el trabajador termino antes; lo corrio el orquestador.
- Espacio de Impultienda: "Copiar una tienda: 0 MB libres" con "Tu uso actual" en 174 MB. Se perdieron horas quitando 29 PDF y archivando 4 tiendas; lo resolvio el soporte humano por WhatsApp.

## Errores y causa
1. **Espacio:** se insistio por la misma via (borrar) en vez de escalar al soporte al 2do intento igual. Regla: [[feedback-dos-intentos-iguales-cambiar-de-via]].
2. **Gemini:**
   - Paquetes de 50 frases dieron 367 pedidos.
   - Las claves de 1 sola cuenta comparten cupo, porque el limite es por proyecto (doc oficial ai.google.dev/gemini-api/docs/rate-limits).
   - Paquetes de 60k caracteres cortan por cupo por minuto (429).
   - `thinkingBudget: 0` da 400.
   - Arreglo: `~/herramientas/traducir-gemini.py` con paquetes de 20k, flash-lite y 11 claves de cuentas distintas.
3. **Trabajador de libro sin criterio de terminado:** termino sin el PDF. El prompt debe pedir "no termines sin el artefacto X verificado".
4. **Japones sin espacios:** `keep-all` y `balance` no evitan cortes feos. Hace falta `<wbr>` en los limites de frase y traducir los titulos superpuestos frase entera, no linea por linea.
5. **Mejoras IA al publicar:** Meta crea creativos nuevos y deja 4 huerfanos. Se borran en el mismo paso, antes del meta-auditor.
6. **Panel:**
   - El conector no deja borrar las versiones B viejas de postcompra ni renombrar el funnel o el hero oculto.
   - "Copiar pagos de otra tienda" pide leer la posicion del boton visible.
7. **Atribucion:** copiada del original (1d_view_7d_click_1d_ev), distinta del 7d_click de CLAUDE.md. Se deja como aviso.

## Mejoras para el proximo clon
- **Paso 0, libro del mercado:**
  - Si no lo da Franco, `traducir-gemini.py` en segundo plano en el MINUTO 1, en paralelo al resto.
  - Claude traduce solo como ultimo recurso ([[feedback-traducir-libros-gemini-primero]]).
  - Montaje con el `montar_ja.py` de esta carpeta: para idiomas CJK, fuente YuGoth y `insert_htmlbox`.
- **Antes de duplicar:** si el copiado da "0 MB" con uso real bajo, escribir al soporte por WhatsApp (wa.me/<ID>) y no borrar nada.
- **Orquestador por archivo:**
  - `worker-clon.txt` con los 9 pasos, lanzado con `claude -p` y conectores. El chat principal solo lanza y lee 5 lineas: este clon costo ~3 mensajes del chat principal.
  - Molde para reusar: `_staging/oferta-sabiduria-oculta-jp/worker-clon.txt`.
- **Prompts de trabajador con su artefacto de salida y su verificacion:** "no termines sin ..." (paso 3 de arriba).
- **Pasada previa al auditor:** script con grep del idioma origen, `<wbr>` en CJK, huerfanos de Meta y A/B creados. Asi el auditor aprueba en 1 vuelta.
- **Riesgo Meta del contenido de S/O:** el libro tiene pasajes conspirativos. En el texto de los anuncios no se cita nada del libro.
