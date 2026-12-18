---
type: nota
created: 2026-11-19
tags: [productos-digitales, ofertas]
source: "yo, sesion 2026-11-19"
status: activa
moc: "moc-productos-digitales"
aliases: ["Clonar oferta a otro mercado"]
---

# Procedimiento: clonar una oferta a otro mercado

## Punto clave
"Clona / duplica / replica X en <pais>" corre la skill `clonar-oferta` (regla 70), nunca `lanzar-oferta`. El original manda: el clon copia exacto lo que tiene y solo se traduce (idioma local, precio copiado del original vivo, Franco 2026-11-28, voz y subtitulos). Clona = orden de activar si los auditores aprueban; 15 USD/dia; TESTEOS GLOBAL (S/O: ESCALA GLOBAL S/O) (Franco 2026-12-18).

## Decisiones de Franco (2026-11-19)
- Si el original tiene 5 bumps y 4 anuncios, el clon lleva 5 y 4: reglas 58, 59 (b, c) y la ficha 1-1-3 son solo de ofertas nuevas.
- "Clona" ya es la orden de activar (regla 14); basta APROBAR de clon-auditor y meta-auditor.
- Presupuesto del clon: 15 USD/dia.

## Pasos y agentes
> Boton de Impultienda prohibido mientras cobre tokens (Franco 14/12).
1. cobro-por-mercado (regla 16). 2. clon-extractor (manifiesto del original). 3. clon-traductor, luego clon-tienda y clon-videos en paralelo. 4. clon-auditor (diff pieza por pieza; lo devuelto se corrige en el mismo turno, regla 67). 5. meta-armador (misma estructura que el original). 6. meta-auditor + chequeo-lanzamiento. 7. Activar. 8. Diario, registro de pruebas, aprendiz.

## Por que existe
En el clon de Portugal se uso el proceso de oferta nueva: salio con 5 bumps y 4 anuncios contra la regla 58 y la ficha, imagenes de landing equivocadas, limites de postcompra y portadas sin copiar. Ver [[2026-11-19-clonar-no-es-lanzar-el-original-manda]].

## Pendiente tecnico
El hook `hook-garantias-agentes.py` y `chequeo-lanzamiento.py` aun piden landing/congruencia/video-auditor; extender para que `clon-auditor` APROBAR los reemplace en clones (cambio pedido a Franco, ver diario 2026-11-19).

## Aclaracion de Franco (2026-11-19)
Clonar = copiar y pegar la ULTIMA version viva de todo lo publicado y traducir TODO al idioma del mercado (libro, anuncios, landing, imagenes, videos). Nada puede quedar en otro idioma. Anuncios exactamente iguales, solo con el texto traducido.

## Decisiones de Franco (2026-11-19, ronda de pulido)
- Candados: hook-garantias-agentes.py y chequeo-lanzamiento.py aceptan el APROBAR de clon-auditor (7 dias) en lugar de landing/congruencia/video/ficha de oferta nueva; meta-auditor sigue obligatorio. Hecho.
- Frase no permitida en el pais nuevo: se copia igual y se avisa en una linea; nunca se cambia sola.
- Clones viejos (Portugal, Paises Bajos): solo revisar con clon-auditor y avisar; no corregir sin OK.
