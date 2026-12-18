---
name: evaluar-landing
description: Audita una maqueta o landing contra el criterio destilado del dueño del cerebro ANTES de entregarla. Usar SIEMPRE antes de mostrarle una maqueta, y también cuando diga /evaluar-landing, "puntuá esta landing", "auditá esto", "está lista para publicar", o pase una landing propia o de alumno para revisar. Corre 14 compuertas (8 duras, incluidas imagenes por seccion y multidivisa), verificables por máquina con anatomia.py y el conector, y devuelve veredicto ENTREGABLE / NO ENTREGABLE con la lista de arreglos.
---
**PRIMER PASO OBLIGATORIO (PLAN-FICHAS, Franco 2026-12-11):** antes de cualquier otra cosa correr `py -3 ~/herramientas/ficha.py landing-tienda --pieza skill-evaluar-landing` y seguir esas reglas; si imprime FALTA FICHA o sale con error, NO se trabaja. Si algo de esta skill choca con la ficha, manda la ficha.


> **CAPA DE FRANCO 2026-10-29 (manda sobre el resto de este archivo, solo OFERTAS NUEVAS):** fuente [[decisiones-oferta-franco-2026-10-29]].
> - Regla nueva: anuncio = portada = landing (misma promesa) (D7).
> - Version rapida y baja en tokens (D9). Contador de 15 min en toda oferta nueva; CERO testimonios (D10).

# Evaluador de landings

Existe porque el que escribe la landing no puede juzgarla. Pasó en una
operación real: en pocos días se entregaron tres maquetas seguidas que el dueño
rechazó, y las tres veces el autor las había dado por buenas. Esta skill corre **después**
de escribir y **antes** de mostrar.

Regla de uso: si una compuerta dura falla, **no se entrega**. Se arregla o se
le dice al dueño qué falta y por qué, antes de pasarle el link.

## Primero, los datos objetivos

No opinar sobre lo que se puede medir. Sobre la maqueta ya publicada:

```
python3 ~/herramientas/anatomia.py <url-del-artifact> --escritorio
```

Y sobre la referencia que se está modelando, para comparar contra ella:

```
python3 ~/herramientas/anatomia.py <url-de-la-referencia>
```

Las compuertas 1, 2, 5, 6, 7 y 8 se resuelven con esos dos informes al lado.

## Las 14 compuertas

VIGENTE: estructura fija de landing (decisiones-landings-franco-2026-10-31); el rayo-X de referencia es opcional, no bloquea. Imagenes por APIMart solo producto principal; H1 = promesa = nombre.

**Regla 58 (Franco, 2026-11-14), dura, fuera de la numeracion:** exactamente 5 order bump pre-compra en el checkout + 4 upsells + 4 downsells (D52, 2026-11-25; contarlos con el conector). Otro numero = NO ENTREGABLE.

### Duras — si falla una, no se entrega

**1 · Tobogán.** Cero botones de compra arriba del bloque de oferta
([[landing-tobogan-sin-botones-arriba]]). En el informe de `anatomia.py`, mirar
`BOTONES` y el `en_pct` del primero: tiene que caer después del bloque de
oferta. Excepción declarada: si el dueño pidió el A/B contra la referencia, van
las dos versiones y se dice cuál es cuál.

**2 · Promesa = la de Franco (regla 2026-11-20, manda sobre lo de abajo).** El H1 es el
nombre literal que dio Franco y la promesa es la suya (sin promesa, = nombre); se compara
contra `brief-franco.md`. NO se exige ni se agrega número o plazo que Franco no dio.
Lo siguiente aplica solo a referencias ajenas: un número y una
ventana de tiempo en el H1. «Recuperá 10 horas por semana en 3 días» pasa.
«Un método que aguante una auditoría» no pasa. Las validadas del registro
siempre traen número.

**3 · Referencia validada, no investigación.** Preguntarse: ¿de dónde salió
esta estructura? Si la respuesta es «de la investigación de mercado» o «del
hueco que encontré en la Biblioteca de Anuncios», está mal. Tiene que salir de
un rayo-X de `_staging/landing-xray/`. La investigación produce hipótesis; el
registro produce validación. Ausencia de un ángulo en la Biblioteca **no es**
evidencia de que funcione.

**4 · Nada inventado que sea verificable.** Prohibido: testimonios con
credenciales verificables del oficio (números de registro profesional o similares); estadísticas con fuente nombrada
que no se puedan citar; precios de mercado como ancla externa sin comprobar.
Van como hueco marcado en ámbar, no como contenido.

**5 · Mockup como imagen, jamás CSS imitando una foto.** Regla de la casa, y
tiene razón: cupones, sellos y mockups son imagen diseñada. Una caja
3D hecha con `transform: rotateY()` no pasa. Se genera con APIMart
(solo producto principal; tope 1 USD, prompts auditados antes).

**6 · Paleta y tipografía medidas, no estimadas.** Salen de `anatomia.py`
sobre la referencia, no de la intuición. Si el informe dice `#f59e0b` y
`Bebas Neue`, eso va — no «un dorado parecido» ni «una condensada pesada».

**13 · IMAGENES POR SECCION (Franco, 2026-11-09, toda landing).** Contar `img`
en la landing PUBLICADA y pegar los conteos: 1 por cada beneficio; 1 bloque de
imagen entre dolores y beneficios; la MISMA portada del hero dentro de la
presentacion (precio y reloj); 1 por cada bono. Falta una = NO ENTREGABLE.
El pie legal vacio es a proposito: no se marca. Nuggets PL es ejemplo de
calidad (conteo y ubicacion), no plantilla de colores ni tipografia.

**14 · MULTIDIVISA (Franco, 2026-11-09, toda tienda de Impultienda).** Multidivisa ACTIVA en la tienda (multidivisa_lista true) y landing solo con {{price}}/{{currency}}: el visitante ve la moneda de su pais por conversion automatica, SIN necesidad de Markets (Franco, 2026-11-09: S/O Italia con IP de Italia muestra euros y esta bien). Markets solo se usa para precio fijo redondo. Se verifica con IP del pais, nunca por ver_markets solo. Sin la prueba con IP: SIN VERIFICAR y la tienda no se da por lista. Desde Argentina se ve USD base: normal. Precios solo con OK de Franco (regla 24).

### Blandas — se reportan, no bloquean

**7 · Aspectos de imagen igual que la referencia.** Si la referencia usa 47 de
55 imágenes en 1:1 a 1254px, las nuestras van 1:1 a 1254px. El informe de
`anatomia.py` da la distribución de aspectos de las dos.

**8 · Ancla creíble.** Entre 2x y 10x. El 79% OFF de la landing original es
menos creíble que el 3.3x de ia-inmo. Y tiene que ser comprobable si es
externa.

**9 · Prueba social numérica.** Presente en 12 de 14 ganadoras. Si todavía no
hay número real, va el hueco marcado — nunca un número inventado.

**10 · Bonos nichados.** Cada bono ataca una microtarea distinta del flujo del
avatar, y están traducidos al nicho. ia-inmo dejó los suyos genéricos: esa es
la mejora que nos corresponde, no el error a copiar.

**11 · Garantía que cubre la entrega completa.** Si algo se entrega el día 8,
la garantía no puede ser de 7 días. Ese fue el hallazgo más caro de
una auditoría real.

**12 · Vocabulario de la casa.** Se dice **bonus** — es el término de la casa.
NO se dice «ñapa» ni «regalos apilados»: es jerga de otras tiendas y la casa la
rechazó explícitamente. Voseo en ES/LATAM. Nada de
palabras de categorías restringidas en nombres, dominios ni titulares.

## Veredicto

Devolver así, sin adornos:

```
VEREDICTO: ENTREGABLE / NO ENTREGABLE
Duras:   8/8 (1-6, 13, 14) · o cuáles fallaron
Blandas: N/6 · o cuáles fallaron
ARREGLAR ANTES DE ENTREGAR
  1. ...
LO QUE FALTA DEL DUEÑO (huecos en ámbar)
  1. ...
```

Si el veredicto es NO ENTREGABLE, arreglar y volver a correr. Solo se le pasa
el link al dueño cuando las seis duras están verdes, o cuando la que falla es
una decisión suya declarada.

## Lo que esta skill NO hace

No opina sobre gusto. No propone rediseños. No reescribe copy. Puntúa contra
criterio escrito y devuelve una lista de arreglos. Para reescribir está
[[maqueta-landing]]; para el copy, `copychief`.
