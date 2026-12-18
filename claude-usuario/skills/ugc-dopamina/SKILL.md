---
name: ugc-dopamina
description: Produce videos UGC con persona de IA que habla (metodo 6C) + edicion dopaminica estilo winners (gancho viral, cortes con zoom, replica del producto real, mazos o packs animados, subtitulo con salto, timer, sello, CTA rojo con flechas, sonidos), acelerados x1,25, y los deja en Drive POR SUBIR. Usar cuando digan /ugc-dopamina, "haceme UGC", "videos con IA que hablen", "videos tipo winners", "6 videos para <idioma>", o pidan videos de la persona de IA con edicion. Gasta saldo de ApiMart (pedir OK salvo que Lautaro ya haya dado presupuesto). Jamas sube a Meta ni prende nada.
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Skill, Agent
---

# UGC dopamina: persona de IA + edicion de winners

Todo el codigo vive en `~/herramientas/metodo-6c/proyectos/_ugc-dopamina/` (lo de proyectos/ es tuyo: lo que
cambies ahi por oferta no lo pisa nadie). Antes de la primera tanda: `npm install` parado en esa carpeta.
Criterio (leer SIEMPRE antes): la nota de procedimiento `~/cerebro/02-notas/ugc-ia-dopaminico-procedimiento.md`,
la nota de marcas por pais de la oferta (marca LOCAL en todo creativo) y la carpeta WINNERS de la oferta en Drive
como referencia visual. Si falta el criterio de la oferta, se le pregunta a Franco: no se inventa.

## 0. Maquina (una Mac de 8 GB se apago dos veces por correr de mas)
- NUNCA mas de UNA generacion (vsl_cadena carga Whisper, ~1,6 GB) y UN montaje o render a la vez.
- Todo pesado va con `v3_seguro.sh` (gen / post): baja prioridad, freno por carga (<7), memoria libre (>=18 %) y
  temperatura. Montaje con `montar_rapido.py` (corta el subtitulo propio del metodo, que no se usa).
- Procesos largos con `nohup` + un Monitor que solo hace `tail -F` del log (si el Monitor vence, el proceso sigue).
- zsh: un patron de archivos sin coincidencias aborta el comando (usar listas explicitas o `(N)`).
- Los scripts de tanda leen la carpeta de `_staging/` de la variable `TANDA` (ej. `export TANDA=ugc-en-2110`);
  `v3_vigilar.sh` termina cuando lanzo `TOTAL` proyectos (por defecto 6).

## 1. Guiones (5 clips de 16-20 palabras; 2 tramos: [c1,c2,c3] [c4,c5])
- c1 = GANCHO viral dicho con el producto en la mano (prohibicion, reto, pregunta, "ladies stop scrolling").
- Citar contenido REAL del producto (consignas, capitulos, cartas): sale del PDF del producto (texto con pypdfium2).
- Sin escasez ni testimonios inventados; sin decir digital/fisico; sin precio en el video.
- Whisper: evitar palabras con dos grafias; si escribe mal la marca, el "dicho" lleva la grafia que Whisper oye
  y el "escrito" la real.
- CTA dicho + escrito: "Tap the button below" / "Clique sur le bouton en bas" / "Tippe unten auf den Button".
- Los guiones van en `G` de `v3_proyectos.py` (molde con un ejemplo vacio).

## 2. Personas y fotos
- `v3_proyectos.py` es el molde: ESCENARIOS (selfie, restaurante, podcast, pareja, auto, chimenea) con su camara,
  encuadre y manos; persona atractiva y magnetica pero real (poros, dientes marfil), vestida, sin escote ni lenceria.
- El producto en la mano = foto real del producto (subida a ApiMart como referencia, en `REF`).
- En el prompt: "head perfectly upright and level, both eyes at the same height, NO head tilt". Sin eso la "mirada
  picara" sale con 10-23 grados de inclinacion. Medir con `aceptar_caras.py`: aceptar hasta ~7 grados.
- Fotos con `~/herramientas/apimart_imagen.py` (~0,015 USD c/u). Mirar la hoja de todas antes de generar.

## 3. Generacion (~0,35 USD por clip; ~1,75-2,8 USD por video)
- `gancho_cadena.py <carpeta>`: vsl_cadena sin cambios + manos.txt/encuadre.txt del escenario + RECUPERA tareas ya
  pagadas (si se corto la luz, baja de ApiMart lo ya hecho en vez de pedirlo de nuevo).
- Si se cambia la base, mover `base_url.txt` (si no, sigue usando la foto vieja).
- Clip que falla el parecido: reintento con `"reanclar": true` (lo hace v3_seguro.sh).

## 4. Edicion (gratis)
- `planes3.py`: un plan por video (molde con un ejemplo). Insertos por palabra `(frase, "inicio")`: `cartaReal`
  (replica exacta del diseno del producto: color, filetes, icono, tipografia, numero, pie), `mazosReal` (los
  packs/mazos del producto), `imagen` (antes/despues, fotos del producto con la marca local), `timer` (mm:ss),
  `recordatorio`, banners, sello, CTA. Imagenes en `public/img/`; sonidos en `public/sfx/` (los regenera `sfx.py`).
- `armar3.py <plan>`: acelera x1,25 (ffmpeg setpts + atempo), escala tiempos, arma props y renderiza Remotion.
- Componentes en `src/Root.tsx`. Prueba de un cuadro: `npx remotion still src/index.ts Ugc salida/x.png --props=... --frame=N`.

## 5. Verificar y entregar
- Hoja de 14 cuadros por video (mirarla), transcripcion literal y -14 LUFS.
- Comprimir a <10 MB (`v3_comprimir.sh`: x264 2 pasadas, `-tune animation`) y subir a Drive POR SUBIR de la oferta,
  en una carpeta que arranca con la fecha de creacion "DD/MM <IDIOMA> UGC ..." (9x16 en subcarpeta aparte).
- Al terminar se pasa el link de la carpeta de Drive con la cantidad de videos: sin Drive no esta entregado.
- Al terminar: /orden.
