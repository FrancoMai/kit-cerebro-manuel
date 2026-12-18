---
name: creativos
description: Produce una TANDA de creativos para Meta de punta a punta — ángulos desde la investigación, guiones sobre los 5 patrones medidos de las ganadoras, las piezas (un formato por pieza: 70 % 9x16, 30 % 4x5), la auditoría de imagen obligatoria y la carga en pausado a la cuenta. Usar cuando el usuario diga /creativos, "armá los creativos de esta oferta", "necesito una tanda nueva", "hacé las versiones de historias", "generá los anuncios de X", "cambiá el ángulo de estos", o cuando una oferta ya tenga landing y falten las piezas para prenderla. Jamás inventa el ángulo: sale de la investigación o de los anuncios del competidor. Jamás prende nada.
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Skill
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py videos-creativos anuncios-meta --pieza skill-creativos` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


> Antes de producir, nombra las herramientas y tecnicas que usaria el mejor profesional de este rubro para esta pieza y usalas; no actues un personaje.
> Copy: 1) escribi la version base; 2) magnifica el argumento central x10; 3) escribi el contraargumento mas fuerte del cliente y respondelo en el texto; 4) segui el proceso de un copywriter profesional (investigacion de voz del cliente -> gancho -> prueba -> oferta), nunca 'mejoralo' a secas. Nombre y promesa de Franco siguen literales.


> VIGIA 15 MIN (Franco 2026-12-10, regla dura): todo trabajo que sube o cambia anuncios termina lanzando el agente `meta-vigia` en segundo plano: revisa cada 15 min hasta APROBADO/ACTIVE/programado; rechazado = 1 sola apelacion por anuncio, si vuelve a rechazar se cambia lo que dispara la politica hasta que pase. Red de seguridad: tarea Cerebro-Vigia-Rechazos (vigia-rechazos.py, cada 15 min, sin IA).

> **CAPA DE FRANCO 2026-10-29 (manda sobre el resto de este archivo, solo OFERTAS NUEVAS):** fuente [[decisiones-oferta-franco-2026-10-29]].
> - Tanda = 5: 3 de oferta (estructura SIEMPRE problema / solucion) + 2 de prospeccion; video primero (D11, D12). Estructuras vigentes en [[estructuras-de-anuncio-problema-solucion-y-prospeccion]] (cuerpo igual y 3 ganchos distintos en los de oferta; 2 historias distintas en prospeccion). Los 5 guiones madre de abajo y las demas estructuras NO se usan por ahora. No se renuevan solos (D13, D21). Cero testimonios (D10).


# Producir una tanda de creativos

> BRIEF compartido (analista-anuncios, 2026-11-10): antes de crear o lanzar anuncios leer `02-notas/aprendizajes-creativos-meta-ads.md` (reglas medidas por anuncio: firme / tendencia / hipotesis) y el de la oferta si existe. Lo firme se aplica; lo hipotesis se prueba a proposito.

El único eslabón de la cadena que no tenía proceso, y el que más plata mueve: una
landing buena con creativos flojos no vende, y al revés a veces sí.

**Esta skill no inventa nada.** El ángulo sale de la investigación o de los anuncios
que ya corren; los guiones salen de los 5 patrones medidos en 11 ganadoras; las
reglas de prompt salen de errores ya pagados. Si te falta la entrada, pedila —
no la rellenes con tu prior.

## De dónde sale cada cosa

| Necesitás | Está en |
|---|---|
| Los 5 guiones madre + las mecánicas de 11/11 | `~/fuentes/creativos/guiones-ganadores-reconstruidos.md` |
| Swipe por nicho (16 carpetas) | `~/fuentes/creativos/<nicho>/` |
| Ángulos que ya ocupa la competencia | `/espia-ofertas`, y `[[angulos-ocupados-se-leen-en-los-anuncios]]` |
| Voz literal del mercado | `/voz-cliente` → `~/cerebro/_staging/voz-cliente/<nicho>/` |
| La oferta, el mecanismo y los bonus | la salida de `/oferta-completa` |

Los 5 guiones madre, para no releer el archivo entero: **hobby que factura** ·
**contraste injusto** (el más fuerte de los cinco) · **creencia limitante** · **miedo al
error costoso** · **valor primero**.

Y lo que aparece en **11 de 11** ganadoras, o sea que no es opcional:
- CTA imperativo final que **nombra el producto**.
- Matar la objeción de habilidad, siempre ("sin experiencia / solo seguí el sistema").
- Se vende la **transformación y el método**; el precio vive en el titular o no aparece.
- Voz en 1ª persona testimonial o 2ª directa. **Nunca corporativa.**

## El orden

### 1 · Fijar el ángulo antes de escribir una línea
Un ángulo por conjunto. Nombralo en una frase y decí de dónde sale. Si el dueño del cerebro no
definió cuántos ángulos entran, **preguntale cuántos, no cuáles** — la elección de
qué se vende es suya (regla dura 11).

### 2 · Escribir los guiones
Uno por pieza, sobre uno de los 5 patrones. Cada guion lleva: gancho (primeros 3
segundos), desarrollo, y CTA imperativo con el nombre del producto. Mostráselos al
dueño del cerebro **antes** de generar imágenes: corregir texto es gratis, regenerar piezas no.

### 3 · Generar las piezas — las reglas que costaron caro
Para imágenes de producto y mockups, se usa APIMart (skill higgsfield-product-photoshoot archivada 2026-12-03)
(cotiza antes de gastar créditos). Para el resto:

- **Nunca digas lo que NO querés. Decí qué va EN SU LUGAR.** «Sin inglés» falló
  tres veces; «lomos lisos con relieve dorado» salió a la primera. Para una figura
  humana se pide la POSE, no la ausencia de algo.
- **Releé el bloque de texto quemado antes de mandarlo.** «GIGANTE» escrito para
  indicar tamaño salió dibujado en la imagen. Bajadas en **3 renglones cortos**.
- **Tres intentos sin moverse = cambiá el método, no el fraseo.** Si a la tercera
  reformulación el resultado no se movió, el prompt no es el camino: se monta en
  editor. La barra de CTA de historias es el caso conocido — no obedece porcentajes.

### 4 · Un solo formato por pieza (dueño 2026-11-11)
Cada pieza se genera UNA vez: 70 % en 9x16 y 30 % en 4x5. No se hace la versión del otro formato
(es pagar APIMart dos veces). Si el dueño pide explícitamente las dos versiones de una pieza, la
segunda se hace pasando la aprobada como referencia, que **arrastra los
defectos igual que los aciertos**. Por ejemplo: un título mal escrito en la tapa de la
versión feed se paga dos veces si se saltea esto. La pregunta es literal: *¿el
dueño del cerebro aprobó la de feed, o solo está terminada?* Si solo está terminada, frená.

### 5 · Auditar cada imagen ABRIÉNDOLA (regla dura 14, no se saltea)
El nombre del archivo miente en las dos direcciones. Un sufijo de idioma en el nombre
(por ejemplo `_EN`) no es evidencia de nada: en una operación real se vio una
tanda de tapas "traducidas" con más de la mitad rotas adentro.

Abrí cada pieza con `Read` y clasificá:
- **foto sin texto** → se reusa.
- **texto impreso** → se lee **como copy**. Listá lo que la imagen PROMETE
  (formato, cantidad, acceso, garantía) y cotejalo contra el producto real. Por
  ejemplo, un mockup que dice `VIDEO PASO A PASO` sobre un PDF sin un solo video.
- **marca de terceros** → no se publica hasta que el dueño del cerebro decida.

Una pieza heredada de otra versión de la oferta conserva las promesas de aquella
oferta: **se re-audita siempre**.

### 6 · Nombrar y guardar
```
~/Desktop/creativos-<oferta>/tanda-NN-<variante>/
    01-<slug-del-angulo>_9x16.jpg
    02-<slug-del-angulo>_9x16.jpg
    03-<slug-del-angulo>_4x5.jpg
```
Dos dígitos siempre, kebab-case, el sufijo dice el formato de la pieza. El orden
alfabético es contrato: así se cargan y así se leen las métricas después.

Escribí al lado un `guiones.md` con el guion de cada pieza y su ángulo. Sin eso,
en dos semanas nadie sabe qué probó cada anuncio y la tanda no enseña nada.

### 7 · Cargar a la cuenta EN PAUSADO
Con `/meta-ads`. Todo nace pausado y **prender es decisión del dueño del
cerebro en el Administrador**. Antes de cargar, decile en una línea qué campaña, qué conjunto y
cuántos anuncios vas a crear.

Acordate del límite del conector: los uploads piden **URL pública**, no leen del
disco. El puente está documentado en `/meta-ads`.

## Antes de decir que la tanda está lista

- [ ] Cada pieza tiene guion escrito y ángulo nombrado.
- [ ] Cada imagen fue **abierta y leída**, no solo listada por nombre.
- [ ] Lo que promete el texto impreso existe en el producto.
- [ ] Cada pieza en UN formato: ~70 % 9x16, ~30 % 4x5.
- [ ] `guiones.md` escrito al lado de los archivos.
- [ ] Cargados en pausado, o dicho explícitamente que faltan cargar y por qué.

Lo que no construiste **se declara**; no se pierde en silencio.

## Entrega a Meta (2026-11-18)
Armar anuncios = [[payload-dorado-anuncio-meta]] (orden fijo, un paso, lista unica de 15 items sobre lo PUBLICADO; hora = zona de la cuenta, no AR; falla = reenviar creativo completo). Correr chequeo-lanzamiento.py antes de activar. Si esto choca con la linea de abajo, manda la nota.
