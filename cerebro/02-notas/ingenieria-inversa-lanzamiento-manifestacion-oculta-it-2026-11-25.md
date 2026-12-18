---
type: nota
created: 2026-11-26
tags:
  - productos-digitales
  - meta-ads
status: vigente
moc: moc-productos-digitales
source: "yo, sesion 2026-11-26 (ingenieria inversa pedida por Franco del lanzamiento Manifestazione nascosta IT)"
---

# Ingenieria inversa: lanzamiento Manifestazione nascosta IT (2026-11-25)

## Punto clave
Salio LANZADA en un dia (camp <ID>, 1-1-4, 15 USD, 4/4 aprobados). Costo ~5 M tokens de subagentes en 35 corridas. Casi la mitad se fue en REANUDAR agentes ya terminados con SendMessage (cada vuelta relee todo su contexto) y en piezas que se pidieron en partes. Con los arreglos de abajo: objetivo menos de 2,5 M y 1-2 vueltas por etapa.

## Donde se fue el costo (medido en el transcript)
| Etapa | Vueltas | Tokens aprox | Causa raiz | Arreglo aplicado |
|---|---|---|---|---|
| Videos x4 | 5 | ~1,36 M (4 reanudaciones de 270-450k) | voz "sea" por "sera" vista tarde; sello de carpeta roto al editar VIGENTES.json; correcciones por SendMessage | creador-creativos 4b: transcribir cada frase al generar, regenerar solo esa, sellar por archivo |
| Postcompra 4+4 | 2 | ~770k | downsell con tachado inflado (-75% sobre /0,25) y productos repetidos entre pasos | postcompra-constructor: tachado del downsell = precio del upsell rechazado, producto unico por paso, tabla de autochequeo |
| Landing + carrusel + cierre | 4 agentes | ~850k | carrusel y recorte de portada pedidos en agentes aparte; recorte con mancha y cortado abajo | lanzar-oferta: todo en el primer prompt del landing-constructor con chequeo de alfa y miniatura |
| Bumps | 1 correccion de Franco | ~110k (leccion rechazada) | el CLAUDE.md cargado en el chat estaba viejo (3 bumps); el del disco ya decia 5+4+4 | lanzar-oferta: los numeros se leen del disco al arrancar |
| Ebook | 2 + correccion de Franco | ~420k | p1 mockup 3D, p37 caja tapando, p60 circulos vacios; estilo "revista" | leccion [[2026-11-25-ebook-objeto-de-deseo-no-revista]] ya aplicada en constructor y auditor |
| Meta | 2 | ~500k | campana borrador con presupuesto CBO; faltaba registro-pruebas y META-VERIF | meta-armador 3b: campana sin presupuesto + registro en el mismo paso |

## Lo que salio bien (se repite)
- Modelar sobre lo nuestro (S/O) dio landing aprobada rapido: molde vivo + manifiesto.
- Sellos: lo aprobado no se reaudito.
- Pagos, pixel, CAPI y UTMIFLOW en un solo agente angosto: 1 vuelta.
- Vigia en segundo plano: cero rechazos, cero espera para Franco.

## Regla general
Corregir a un agente terminado = agente nuevo con la lista exacta de fallas, nunca SendMessage. Cada pieza va completa en el primer pedido. Los numeros de la oferta salen del disco, no de la memoria del chat.
