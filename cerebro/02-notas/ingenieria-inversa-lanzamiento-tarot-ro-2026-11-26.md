---
type: nota
created: 2026-11-26
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-26 (ingenieria inversa pedida por Franco del lanzamiento modelado Tarot RO)"
---

# Ingenieria inversa: lanzamiento modelado Tarot RO (2026-11-26)

## Punto clave
Salio LANZADA en un solo chat, pero costo ~455k de contexto y ~55 agentes. El 40% del gasto fue retrabajo evitable: auditores repetidos porque el hook no grababa su APROBAR, 13 extras regenerados por no salir en collage, 4 vueltas de video por fallas que un autochequeo atrapa, y la tienda auditada 4 veces por reglas que no estaban en el prompt del constructor.

## Numeros
- Agentes: ~55 (13 auditores repetidos por registro, 10 jurado, 2 regeneracion extras, 5 vueltas de video).
- Vueltas por etapa: oferta 1, portada 2, ebook 2, landing 4, postcompra 2, videos 5 (2 previas + 3 posteriores), extras 3, meta 3.
- Gasto: APIMart ~1,10 USD; Gemini 6 frases de voz.

## Errores y causa raiz -> arreglo
1. APROBAR de auditores no grabado (5 relanzamientos). Causa: el hook toma la oferta de la primera parte del texto del auditor o de una orden "lanza <slug>"; "modela y lanza en Rumania la oferta ..." no nombra la carpeta. Arreglo: TODO prompt de auditor termina con "Tu PRIMERA linea: APROBAR <slug> o CORREGIR <slug>; cita rutas/ids como evidencia". Correr chequeo-lanzamiento.py despues de cada auditor, no al final.
2. Trabajador sin herramienta de agentes no puede cerrar su auditor (portada). Arreglo: el orquestador lanza cada auditor; el trabajador nunca escribe APROBAR.
3. 13 extras salieron estilo texto (1 imagen): impultienda_generar_ebook no trae estilo. Arreglo: generar bumps/upsells DESDE EL PANEL (Chrome de trabajo): menu > Generar con IA > Clasicos > Collage, y verificar bajando el PDF (menu > Descargar PDF) y contando imagenes (>=10). Generar pisa la portada: reponerla en el mismo paso.
4. Ebook 77 MB y fichas con hueco. Arreglo: build siempre con imagenes JPEG q78 (1200 px, cartas 700) + PyMuPDF garbage=4 deflate; meta < 20 MB; paginas de tabla/lista llenas >=70% (2 columnas + miniaturas).
5. Videos 5 vueltas. Fallas atrapables por script antes del auditor: B-roll compartido entre videos de la tanda, mismo esqueleto de paginas en 2 videos, marca de agua/handle o texto quemado en clips (incluye texto impreso legible en cartas), cartel tapando el titulo de la portada, video que no abre con pantalla dividida, musica a -45 dBFS, cierre de 5 s. Arreglo: autochequeo con reparto de fuentes por tanda, OCR de 1 cuadro/0,5 s por clip, carteles debajo de portada achicada, musica base -35 dBFS, cierre 3,5 s. medir_video.py "imagen quieta" choca con la regla 59a: no es falla.
6. Jurado simulado por un solo agente no vale. Arreglo: 10 agentes haiku a ciegas en paralelo desde el inicio (sobre texto, ~20 s c/u) y resumen.md con fecha posterior al guion.
7. Tienda: 4 vueltas por reglas fuera del prompt del constructor. Agregar al primer prompt: sin "imediat"/entrega inmediata en landing y checkout (ocultar_ayuda_email=true), titulo de pestana y meta = promesa (no el nombre interno), valor de bonos igual en landing y checkout (precio_por_pais valor_mostrado), downsell 2x1/3x1 con precio_original = suma de las partes.
8. Verificacion de tiendas Impultienda: la pagina se arma en el navegador; curl no sirve. Usar API de Firecrawl directo (firecrawl-rotar.py --clave, maxAge 0) desde el inicio: el MCP se quedo sin creditos a mitad. Lo oculto se juzga por captura movil, no por texto.
9. Ficha: landing y anuncios_copy son solo rutas; notas aparte (verificar-ficha.py fallaba).
10. payload-meta.py agregaba "- RO" al nombre de campana. Arreglado: si el nombre ya trae el pais, no lo repite.
11. ficha-lanzamiento-vigente decia 3 bumps y chequeo-lanzamiento.py tambien: corregidos a 5+4+4.
12. Contexto: un solo chat de 455k con decenas de avisos cortos al dueno. Arreglo: un chat por etapa grande (ya escrito en la skill) y avisos solo al cerrar una etapa, no por cada reporte de agente.

## Lo que salio bien (mantener)
- Modelo del competidor en 1 agente y oferta confirmada con 38 citas de comentarios de YouTube via yt-dlp.
- Tanda paralela landing + ebook + guiones despues de la portada.
- Libro principal APIMart a 0,97 USD, 107 imagenes, aprobado en 2 vueltas.
- Meta armado con payload-meta y auditado en una vuelta de contenido.
