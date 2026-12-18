# Propuesta 2026-11-18: archivar ofertas a Drive sin medir ni verificar

Accion: ADD (leccion nueva). Relacionada, no igual: INDEX linea 27 (verificar en vivo "publicado") y linea 28 (rclone para archivo grande). Ninguna cubre archivar/descartar ofertas.

## Senal de deteccion
Franco pide archivar, subir a Drive, limpiar o descartar ofertas "desactivadas", o el agente va a decidir que oferta esta activa/descartada leyendo HOT.md o notas.

## Causa raiz (una frase)
Se tomo una nota (HOT.md) como estado real de las campanas y se prometio un archivado sin medir cupo de Drive ni peso real ni mapear nombre comercial a carpeta.

## Leccion propuesta (archivo 04-lecciones/2026-11-18-archivar-ofertas-verificar-meta-y-medir-drive.md)

```
---
type: leccion
created: 2026-11-18
tags: [productos-digitales, meta-ads, cerebro-ia]
status: activo
moc: moc-productos-digitales
---
# Antes de archivar o borrar ofertas: estado en Meta, nombre-carpeta y cupo de Drive

## Punto clave
HOT.md y las notas no son el estado de una campana: la verdad es Meta. Un archivado a Drive se promete solo despues de medir cupo y peso reales.

## Que paso
Franco pidio archivar ofertas descartadas a Drive. Se excluyeron 3 por leer HOT.md (las listaba activas) sin consultar Meta; estaban PAUSED. Tampoco se mapeo el nombre de la tienda ("Kuchnia") a su carpeta de staging (oferta-higado-graso-pl). Se prometio archivado automatico sin medir: Drive tenia 15 GiB con 2 GiB libres y las ofertas pesaban ~51 GB mas ~100 GB de node_modules/exe de Remotion copiados dentro de cada una. No entraba.

## Accion
1. Estado de cada oferta: ads_get_ad_entities en Meta (cuenta francia), no HOT.md. Si Franco nombra ofertas, creele y verifica igual.
2. Mapea nombre comercial (tienda, pagina, campana) a carpeta de staging antes de hablar de ofertas.
3. Antes de prometer: `rclone about gdrive:` (cupo libre) y peso real con exclusion de node_modules, .exe y renders intermedios. Si no entra, decilo con los numeros y propone que subir (entregables finales) o ampliar cupo.
4. Subi con rclone (leccion 2026-11-04); no muevas ni borres en la PC sin confirmacion (regla 2).
```

## Linea de INDEX (area productos-digitales)
- **Estas por archivar, subir a Drive o dar por descartadas ofertas** -> estado de campana en Meta (no HOT.md), mapea nombre de tienda a carpeta, y mide cupo (`rclone about`) y peso real (sin node_modules/exe) antes de prometer. [[2026-11-18-archivar-ofertas-verificar-meta-y-medir-drive]]

## Linea de checklist (<=220 caracteres)
2026-11-18 | orquestador, skills de archivado | Antes de archivar o descartar ofertas: estado en Meta (no en notas), nombre comercial a carpeta, y cupo de Drive y peso real medidos. [[2026-11-18-archivar-ofertas-verificar-meta-y-medir-drive]]

## Parche a agente/skill
Ninguno (no hay agente de archivado). Recurrencia: 1ra vez de esta causa exacta; parentesco con "no decir publicado sin verificar" (2026-10-23) = tema "nota como proxy" (regla 9). Si aparece una 3ra vez en la familia, checklist dentro del orquestador, no agente nuevo.

## Fila registro-pruebas-meta-ads
No aplica (no es prueba de Meta).

---

## Correccion 2 (Franco, 2026-11-18): clasificar el peso antes de decir cuanto archivar

Senal: Claude dijo que las 3 ofertas pesaban ~51 GB "a subir" a Drive; Franco pregunto si todo eso debia subirse.
Causa raiz: se presento el peso total (solo sin node_modules y .exe) como la tarea de archivado, sin separar valioso de regenerable. Medido: 48 GB de video en 3517 mp4 = finales usados (<1 GB por oferta) + clips fuente de TikTok (~29 GB) + intermedios/pruebas/iteraciones (~7 GB); mas ~100 GB de node_modules de Remotion copiados por proyecto (regenerables).
Quien fallo: Claude.

### Lo que cambia en la leccion (UPDATE de la propuesta, sin leccion nueva)
Accion 3, reemplazar por: "Antes de decir cuanto hay que archivar, clasifica el peso en 4 grupos: (1) valioso = entregables finales usados (ebook, landing, videos finales, portadas); (2) fuente = clips de TikTok, que se pueden volver a bajar (subir solo si Franco lo pide); (3) intermedio = pruebas e iteraciones, no se suben; (4) regenerable = node_modules, que nunca se duplica por proyecto (una sola instalacion compartida de Remotion). Archiva solo el grupo 1, informa los pesos por grupo y compara con `rclone about gdrive:`."
Punto clave: agregar "El peso total no es lo que hay que archivar: solo lo valioso."

### Linea de INDEX (reemplaza la anterior)
- **Estas por archivar, subir a Drive o dar por descartadas ofertas** -> estado en Meta (no HOT.md), mapea tienda a carpeta, y clasifica el peso (valioso / fuente / intermedio / regenerable) y mide cupo (`rclone about`): sube solo los entregables finales. [[2026-11-18-archivar-ofertas-verificar-meta-y-medir-drive]]

### Linea de checklist (<=220 caracteres, reemplaza la anterior)
2026-11-18 | orquestador, skills de archivado | Antes de archivar: estado en Meta, y peso clasificado (final / fuente / intermedio / regenerable) con cupo de Drive; subir solo finales, sin node_modules duplicado. [[2026-11-18-archivar-ofertas-verificar-meta-y-medir-drive]]

### Parche a agente/skill
Ninguno. Regla de proyectos de video (Remotion): una sola instalacion compartida de node_modules, no una por proyecto; proponer a Franco como mejora, no mover nada sin su OK (regla 2).

### Accion y recurrencia
UPDATE de la misma propuesta (no ADD nuevo). Recurrencia: 2da correccion del mismo episodio de archivado (1ra: estado en Meta y cupo; 2da: peso sin clasificar), misma familia "dar un numero sin medir lo que significa" (regla 9). Si hay una 3ra: checklist dentro del orquestador.

APRENDIZAJE: antes de decir cuanto hay que archivar, clasificar el peso en valioso / regenerable / intermedio; archivar solo lo valioso y no duplicar node_modules por proyecto.
