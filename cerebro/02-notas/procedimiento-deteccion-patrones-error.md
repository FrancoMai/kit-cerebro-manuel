---
type: nota
created: 2026-11-05
tags: [cerebro-ia]
source: "yo, sesion 2026-11-05 (pedido de Franco: sistema autonomo de deteccion y prevencion de errores)"
status: activa
moc: "moc-cerebro-ia"
aliases: ["Deteccion de patrones de error", "Auditor de errores recurrentes"]
---

# Deteccion de patrones de error

## Punto clave

Si el mismo tipo de error aparece 3 veces, es un patron: se busca la causa raiz y se
escribe una regla o checklist en el procedimiento del area. No se crea un agente nuevo
por defecto. Un error recurrente sin regla escrita se considera no resuelto.

## Detalle

**Donde se ve el patron.** Cada error registrado va a `04-lecciones/` via /aprende y
se indexa en `04-lecciones/INDEX.md`. Una recurrencia nueva se suma al final de la vineta
que ya existe, con su `[[leccion]]`. Un patron = una vineta con 3 o mas recurrencias,
o 3 lecciones de la misma causa aunque la senal sea distinta.

**Cuando sucede (no hay contador automatico).** Claude lo hace en dos momentos:
1. Al escribir una leccion nueva (/aprende): antes de guardarla, buscar en INDEX.md y en
   04-lecciones/ la misma causa (grep por la palabra clave del error). Si ya hay 2 previas,
   esta es la 3a: se abre la causa raiz.
2. Al empezar a actuar en un area (ver CLAUDE.md, protocolo de lectura): si la senal de
   una vineta matchea lo que se va a hacer, se aplica el procedimiento antes de actuar.

**Que mecanismo elegir (orden fijo, el mas barato primero):**
1. **Checklist en la vineta del INDEX o en la nota del procedimiento del area.** Default.
   Cubre la mayoria de los casos: validar antes de entregar, verificar por artefacto.
2. **Paso o herramienta automatica** (script en ~/herramientas) si el control se puede
   hacer con codigo y se repite igual cada vez. Solo si la checklist no alcanza.
3. **Subagente auditor** solo si hace falta revisar un entregable grande con criterio que
   una checklist no captura, y solo si no existe ya un auditor que cumpla esa funcion.
   Nunca dos auditores que hacen lo mismo; nunca auditoria sobre todo el contexto:
   pasar solo el entregable y las reglas que aplican.

**Responsabilidades del control previo (checklist de entrega):**
- Reglas duras de CLAUDE.md que aplican a la tarea (plata, marca, precios, UTM, catalogo).
- Verificacion por artefacto (regla 9): el archivo, la pagina o la campana existen y dicen lo esperado.
- Correcciones anteriores aplicadas: grep en 04-lecciones/INDEX.md por la senal del area.
- Inconsistencias: cifras que no cuadran con su fuente; si no, decirlo.

**Analisis de causa raiz (plantilla minima, va dentro de la leccion):**
- Que paso (1 linea) / por que paso (causa, no sintoma) / que regla o checklist lo evita / donde vive.
- La regla se escribe en el procedimiento del area y la vineta del INDEX la apunta.

**Limites.** Este mecanismo no corre solo en segundo plano: depende de que Claude lea
INDEX.md al actuar (ya es obligatorio por CLAUDE.md). Los patrones de error se cuentan
manualmente al escribir lecciones; si se quiere un contador real, sera una herramienta
aparte que lea 04-lecciones/ (no hecha todavia).

## Aplicacion

- Al cerrar un patron: avisar a Franco en una linea (patron, causa, mecanismo, prevencion).
- Revisar el techo de 8 senales por area (INDEX.md): fusionar por tema antes de sumar la novena.
- Ver [[2026-10-23-hook-con-filtro-mal-escrito-no-corre-y-nadie-avisa]] (ejemplo de control que
  no se probo de verdad) y [[2026-10-31-impultienda-subida-firmada-antes-de-proponer-workarounds]].
