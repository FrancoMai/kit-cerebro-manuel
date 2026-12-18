---
type: leccion
created: 2026-12-10
tags: [productos-digitales, ofertas]
status: validada
moc: pendiente
source: "Franco, sesion 2026-12-10"
---
# Landing con 1 bono en vez de 3

## Punto clave
Toda oferta nueva o modelada lleva EXACTAMENTE 3 bonos (metodo Luca, manda sobre D8). Antes la regla solo vivia en una nota de Luca; los moldes decian "2 a 4 como maximo" y el chequeo solo pedia "1 imagen por bono", sin fijar cuantos. Ahora el chequeo da ROJO si no son 3.

## Que paso
Mente Estoica JP salio con 1 bono (la ficha fijo "bono_incluido" unico y nadie lo contrasto). Barrido de las landings en _staging: Alma Gemela RO 2 (se borro el 3ro de relleno), Carpeta Emergencia CZ 5, Velas Comestibles RO 4; el resto 3.

## Causa raiz
1. La regla "3 bonos" estaba solo en [[metodo-luca-llamadas-2026-11-13]] (linea de la landing), nunca bajada a los moldes.
2. D8 decia "de 2 a 4 bonos como maximo": oferta-investigador y pricing elegian cualquier numero; modelar copiaba la cantidad del competidor.
3. chequeo-lanzamiento.py y landing-auditor contaban imagenes = n bonos, cualquier n: 1 bono con 1 imagen pasaba VERDE.

## Regla
3 bonos exactos; chequeo-lanzamiento.py compuertas da ROJO con otro numero; linea "3 BONOS EXACTOS" en landing-constructor, landing-auditor, congruencia-auditor, oferta-investigador, modelo-espia, skills pricing, oferta-completa, lanzar-oferta, modelar-oferta, ficha vigente, checklist; D8 actualizado. Clones copian el original.

## Error extra (2026-12-10)
Al crear bonos nuevos en JP se cargo el valor en yenes (2480) en un producto en USD: el checkout mostro ￥399.570. El valor de un bono se carga SIEMPRE en la moneda base del producto (USD) y se verifica en el checkout ?country=XX antes de dar por listo.
- Tienda clasica de Impultienda: los bonos (ebooks) no se ocultan ni desactivan; sacar uno = respaldar PDF+portada+datos en _staging y Eliminar en el panel. Por eso se arma con 3 desde el inicio.

## Error que queda como esta (Franco 2026-12-11)
Velas RO y Carpeta CZ: la imagen del bloque 3 muestra 4 y 5 bonos y las portadas dicen "BONUS 4/5"; titulos de anuncios JP y Alma sin -75%/emoji. Franco: guardar el error y NO tocarlo. Regla nueva en los auditores: el 3 se ve igual en imagen de oferta, numeracion de portadas y anuncios.

## Ingenieria inversa del arreglo (2026-12-10/11)
- Bien: barrer TODAS las landings antes de arreglar una; causa raiz en moldes + candado en script (chequeo da ROJO), no solo en notas; respaldo antes de Eliminar; verificar en checkout real por pais.
- Lo que costo tiempo y tokens: (1) cargar valores en moneda local sin mirar la base USD (rehacer 3 tiendas); (2) suponer que un bono se podia desactivar (en clasica solo Eliminar); (3) el Collage de Impultienda mete etiquetas en ingles: revisar texto del PDF antes de dar listo; (4) un agente de 2,7 M de pasos para 4 tiendas: mejor 1 agente por tienda con prompt angosto, en paralelo; (5) Playwright compartido piso la pestana de otro chat: usar turnos.py.
- Proxima vez, orden optimo: grep de la regla en moldes -> script que cuente en todas las tiendas -> arreglo por tienda (base USD, 3 bonos, imagen bloque 3, portadas 1-3, PDF sin ingles) -> checkout ?country=XX -> anuncios solo con OK.
