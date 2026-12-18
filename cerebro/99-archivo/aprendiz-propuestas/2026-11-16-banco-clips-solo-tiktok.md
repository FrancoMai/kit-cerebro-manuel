# Propuesta aprendiz 2026-11-16: banco de clips solo TikTok

Accion: ADD (leccion nueva). Recurrencia: 2 (la leccion 2026-11-05 trata la busqueda en Pixabay, otra causa; esta es la eleccion de banco). No es 3 strikes: no hace falta agente nuevo.

## Senal de deteccion
Un agente de creativos o video busca B-roll o clips en Pixabay o Pexels, o arma un anuncio sin regla de banco, o replica una oferta en otro mercado con angulos nuevos.

## Causa raiz
No habia regla de banco unico ni de replica literal vs oferta nueva, asi que el agente eligio la fuente que tenia a mano.

## Leccion propuesta (archivo: 04-lecciones/2026-11-16-banco-clips-solo-tiktok.md)

```
---
type: leccion
created: 2026-11-16
tags: [meta-ads, ofertas]
status: activa
recurrencias: 1
validada: 2026-11-16
moc: moc-meta-ads
source: "yo, sesion 2026-11-16 (correccion de Franco al fallo de creador-creativos)"
---

# Banco de clips: solo TikTok, nunca Pixabay ni Pexels

## Punto clave
- Todo B-roll, clip o imagen base de un anuncio sale de TikTok (cualquier pais, ordenado por mas likes, fuente y likes anotados en el guion). Pixabay y Pexels no se usan en ningun caso.
- Si TikTok no da el clip, se busca otro clip de TikTok. Nunca se cambia de banco.
- Replica en otro mercado = clon literal (solo se traduce). Oferta nueva = creativos distintos, con angulos distintos.

## Senal
Un agente arma creativos y busca material en Pixabay, Pexels u otro banco, o copia una pieza a otro mercado con cambios de contenido.

## Accion
Antes de buscar material visual, leer las reglas 62 y 63 de CLAUDE.md. Buscar solo en TikTok, anotar fuente y likes. Lo que se muestra del producto sale de la oferta.
```

## Linea de INDEX (ADD)
- **Estas por buscar B-roll, clips o imagen base de un anuncio, o por replicar una oferta en otro mercado** → solo TikTok (cualquier pais, mas likes, fuente anotada); Pixabay y Pexels prohibidos; replica = clon literal; oferta nueva = angulos distintos (reglas 62-63). [[2026-11-16-banco-clips-solo-tiktok]]

## Linea de checklist (agente creador-creativos y skill anuncios-video)
- 2026-11-16 | creador-creativos, anuncios-video | Busca B-roll solo en TikTok (fuente y likes en el guion); Pixabay y Pexels fuera. Replica = clon literal; oferta nueva = angulos distintos. [[2026-11-16-banco-clips-solo-tiktok]]

## Parches pendientes (no aplicados)
- Agente creador-creativos: ya aplicado (linea 71, regla 63). Sin cambios.
- Skill anuncios-video, references/caso-nuggets-pl.md, linea 9: "Clips de Pexels con licencia" -> reemplazar por "Clips de TikTok ordenados por likes (regla 63)".
- Skill anuncios-video, scripts/bajar_clips.py, linea 1-3 (docstring Pexels): ya abortan; borrar la referencia a Pexels queda para cuando Franco decida retirar el archivo (regla 2).
- Skill editor-video-ia, SKILL.md, linea 104 (Pixabay Music) y Openverse (SFX): son audio, no imagen ni video. La regla 63 habla de imagenes y videos. Pregunta para Franco: confirmar si el audio tambien sale de TikTok o queda como esta.

## Observacion para Franco
La regla 63 cubre video e imagen. El audio de Pixabay Music y los SFX de Openverse quedan fuera de la regla: confirmar antes de tocar editor-video-ia.
