---
description: Guarda en el vault solo lo nuevo de esta sesión (idempotente, con guardián de git)
---

**UBICACION DEL VAULT: `~/cerebro`.** Esta sesion puede estar abierta en cualquier
carpeta. Antes de hacer nada, trabaja SIEMPRE contra `~/cerebro`: todos los `git`,
lecturas y escrituras van ahi (usa rutas absolutas o `git -C ~/cerebro`). Si el
vault no existe, DETENTE y avisa.

**CHEQUEO DE RUTA (regla 36).** Antes de escribir, toda ruta destino tiene que empezar
con `~\cerebro` (`~/cerebro`). Si alguna apunta a otro lado (la carpeta madre,
`2docerebro-lautaro-cuvalo`, etc.), DETENTE y avisá a Franco en una línea; solo se sigue si él
lo pidió explícitamente en ese mensaje.

Ejecuta el comando /orden descrito en CLAUDE.md:

1. **Guardar y sincronizar son dos cosas distintas: el guardado NO depende de la
   red.** Corré `git -C ~/cerebro remote`.
   - Si NO devuelve nada, el vault es **local** (lo normal en una instalación
     recién hecha): saltá el pull, no intentes ningún push, y seguí. **Que no
     haya remoto NO es motivo para detenerte: el vault se guarda igual, en
     commits locales.**
   - Si devuelve `origin`: `git -C ~/cerebro pull --ff-only`. Si falla, mirá POR QUÉ:
     - "Not possible to fast-forward" / "diverged" → DETENTE y avisá. Hay trabajo
       remoto que no está acá; nunca merge automático.
     - **Cualquier otra causa** (sin internet, "Repository not found", "could not
       read Username", token vencido) → **NO te detengas**: seguí y guardá local
       igual. El commit no necesita red. Avisá en UNA línea al cierre: "guardado
       local; no pude sincronizar: MOTIVO; el backup quedó atrasado".
2. Guardián barato: si `git status --porcelain` no muestra nada Y no hay contenido nuevo de esta sesión para guardar, aborta e informa "nada nuevo que guardar".
3. Antes de escribir cualquier nota: grep en 02-notas/, 03-mocs/ y 04-lecciones/ por términos similares. Decide ADD / UPDATE / SUPERSEDE (archivando la vieja a 99-archivo/ con "Reemplazada por [[x]] el FECHA") / NOOP. Nunca anexes a ciegas.
4. Guarda solo lo NUEVO de esta conversación (capturas, notas destiladas, avances de proyecto). Usa las plantillas de _plantillas/ y respeta el frontmatter obligatorio (type, created, tags, status, moc). Cero emojis/acentos/espacios en filenames y wikilinks.
**CANDADO-ORDEN (Franco 2026-12-11: muchos chats guardando a la vez sin pisarse).** La parte lenta va EN PARALELO sin candado: pensar que guardar, grep, y escribir notas/lecciones NUEVAS propias. Antes de tocar CUALQUIER archivo compartido (HOT.md, MOCs, INDEX.md, diario, registros, CLAUDE.md, MEMORY.md) y antes del commit: `py -3 ~/herramientas/orden-candado.py tomar` (espera su turno solo). Con el candado: RELEER cada compartido recien ahi (otro chat pudo cambiarlo), sumar lo tuyo encima (si otro chat ya guardo lo mismo = NOOP o UPDATE, nunca duplicar), stage-mio, commit. Despues, SIEMPRE (tambien si algo fallo): `py -3 ~/herramientas/orden-candado.py liberar`. Con candado tomado no se piensa: solo editar compartidos y commitear (segundos).

5. Actualiza los MOCs afectados (lista explícita de wikilinks, nunca queries) y HOT.md (≤40 líneas: sección Ahora / Decisiones recientes —máx 10, podar viejas— / Hilos abiertos).
6. UN solo commit semántico (mensaje tipo "orden: <qué se guardó>"). **Stageá SOLO las rutas que escribiste en esta sesión** (`git -C ~/cerebro add <ruta> <ruta>`): nunca `git commit -a`, `git add -A` ni `git add .`, y nunca `reset --soft` para rearmar un commit. **Archivo COMPARTIDO (ya existía y lo tocan varios chats: registro de pruebas, diario, HOT, MOCs, registros, INDEX): PROHIBIDO `git add`; va `py -3 ~/herramientas/stage-mio.py <ruta> <txt con SOLO las líneas que escribiste>` (el .txt en el scratchpad), que sube solo tus líneas y deja las ajenas sin subir (STAGE-MIO). `git add` (o `stage-mio.py <ruta> --todo`) solo para archivos que creaste vos en esta sesión. Si `git diff --cached` muestra una línea que no escribiste, `git restore --staged <ruta>` y repetir con stage-mio.** El árbol suele tener cambios de otros chats (CLAUDE.md, mapa-plataformas, notas sin seguimiento) que no son tuyos. Antes de commitear, `git diff --cached --stat` tiene que mostrar solo lo tuyo; después, `git status` debe dejar los ajenos igual que estaban. Contá `wc -l HOT.md` (≤40) ANTES del commit, no después. El push va **solo si hay remoto**; si no lo hay, el commit local ya es el guardado y se informa así, sin tratarlo como error. Si hubo push, **verificalo por artefacto y no por la salida del comando**: `git -C ~/cerebro rev-parse HEAD` y `git -C ~/cerebro rev-parse origin/main` tienen que dar el mismo hash.

**GUARDAR SIN ENGORDAR (Franco 2026-12-03, regla dura, ver CLAUDE.md 'Antes de escribir'):** cada cosa a SU lugar: procedimiento -> la skill o agente que lo ejecuta; caso, historia, IDs -> nota de 02-notas/ o la leccion; lo que debe pasar siempre -> hook o script, probado con caso real, nunca por obediencia; a CLAUDE.md solo el NUCLEO de una regla (1-3 lineas, con numero y "(Franco, fecha)") y el detalle en [[claude-md-detalle-2026-12-03]] o una nota enlazada; a MEMORY.md solo un enlace en la seccion de su tema (nunca repetir CLAUDE.md); al INDEX de lecciones una linea senal + nucleo + [[enlace]]. Si ya existe, UPDATE en el mismo lugar. Topes: CLAUDE.md 40 KB, MEMORY.md 15 KB, INDEX.md 40 KB: si un guardado los pasa, compactar ANTES de sumar (texto viejo textual a la nota de detalle, memory/archivo/ o 99-archivo/, nunca se borra).

Sigue las reglas duras de CLAUDE.md en todo momento. Si algo requiere confirmación humana (mover, fusionar, archivar fuera del flujo de inbox), pregunta antes de actuar.
