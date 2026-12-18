---
type: nota
created: 2026-11-30
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-30 (pedido y correccion de Franco)"
---
# Ingenieria inversa: variaciones POV de S/O en campanas ganadoras

## Punto clave
Variar un ganador = mismos videos, cambiar SOLO el texto del POV con un angulo nuevo, en campana NUEVA del mercado, 15 USD, para manana. Lo que fallo: 3 de 4 campanas salieron ABO por duplicar originales ABO (regla CBO no cubria duplicar; ya cubierta). Lo mas caro en tokens: leer borradores enteros de Meta y armar a mano lo que hoy ya es receta.

## El pedido y el razonamiento
- Franco: variaciones de anuncios S/O en campanas "ganadoras" (5+ ventas, 3+ dias, ROAS bajando). Mismos 4 videos, cambiar solo el texto despues de "POV:", conservar formato y la leyenda de abajo, angulo nuevo alineado a lo que vendio, campana nueva igual a la ganadora, programado para manana, sin preguntar.
- Eleccion de mercados (con la tabla de mercados): India, Hungria, Grecia, Chequia. Afuera Italia y NL+BE por CPM alto. Razon: mismo gasto compra mas pruebas donde el CPM es bajo.
- Angulo: cada texto nuevo ataca un deseo distinto pero del mismo avatar que compro (secreto oculto, cambio visible, atraer en vez de perseguir, paz recuperada). Uno por video, ninguno repetido.

## Como se hizo (receta reutilizable)
1. medir.py: encuentra la caja negra del POV en cada video (posicion y tamano) -> cajas.json.
2. textos.json: los 4 textos en cada idioma (EN/HU/EL/CS).
3. render.py: tapa la caja vieja con una caja negra redondeada nueva (PIL + ffmpeg overlay, arialbd 54, 2 lineas balanceadas) -> 16 mp4.
4. Meta: duplicar campana del mercado (copia profunda), reemplazar el creativo en cada anuncio del borrador, programar inicio 00:00 hora Argentina de manana (ZONA HORARIA 2026-12-01), publicar.
5. meta-vigia en segundo plano hasta 16/16 activos.
Carpeta de trabajo: _staging/variaciones-pov-so/.
HERRAMIENTA FIJA (2026-11-30, probada): `py -3 ~/herramientas/cambiar-pov.py <plan.json> --prueba` (1 video, mirar -control.jpg) y despues sin --prueba para el lote. Saltea videos sin caja ("SIN CAJA") y deja -mini.jpg para la portada del anuncio. Reemplaza los pasos 1-3.

## Errores y causa raiz
| Error | Causa | Arreglo |
|---|---|---|
| HU/GR/CZ con presupuesto en el conjunto (ABO) | ads_duplicate_entity copia el tipo de presupuesto del original; la regla CBO solo decia "creada"; nadie leyo cada campana | Regla, skill meta-ads y meta-auditor cubren duplicar; leccion 2026-11-27 actualizada |
| Video 1 no tenia POV y quedo con uno | Se aplico el overlay a los 4 por igual | Antes de tapar, mirar 1 cuadro de cada video; si no hay caja, avisar o poner en el mismo lugar que los otros |
| Miniatura del anuncio = la vieja | Se cambio el video pero no la imagen de portada | Generar miniatura del cuadro 1 del video nuevo y subirla con el creativo |
| Campana origen de HU tenia 3 anuncios de otro chat | Se duplico sin mirar que tenia adentro | Antes de duplicar, listar los anuncios del origen y quedarse solo con los propios |
| Lectura de borradores demasiado grande | ads_get_ad_entities devolvio todo el borrador | Pedir solo campos necesarios o filtrar con Python el archivo guardado (no leerlo entero) |
| 502 en un anuncio | Falla momentanea de Meta | Reintentar una vez; si vuelve, otra via |

## Mejoras para la proxima (calidad, velocidad, tokens)
- Antes de publicar, UNA lectura de control por campana: daily_budget en campana, conjunto sin budget, inicio, estado, anuncios = esperados. Un solo script, no lecturas sueltas.
- Hacer de medir.py + render.py una herramienta fija (~/herramientas) con entrada: lista de videos + textos. Ahorra rearmarla cada vez.
- Duplicar solo si el original ya es CBO; si es ABO, pasar a CBO en el borrador antes de tocar anuncios.
- Miniatura nueva siempre junto al video nuevo.
- Revisar 1 cuadro por video antes de renderizar los 16 (generar 1, mirar, recien el lote).

## Relacionado
[[reglas-armado-campanas-meta]] · [[2026-11-27-duplicar-campana-meta-presupuesto-y-publicar-hijos]] · [[tabla-rendimiento-por-mercado]] · [[ingenieria-inversa-rechazos-hungria-difuminar-autor-2026-11-30]]
