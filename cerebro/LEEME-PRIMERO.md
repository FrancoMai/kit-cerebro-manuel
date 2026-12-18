# LEEME-PRIMERO — para Claude

> **PROHIBIDO CAMBIAR ESTE REPO.** Solo Lautaro publica aca. Ningun cerebro ni persona hace commit,
> push, rama, PR ni edita archivos en esta carpeta del kit: se usa SOLO para bajar (`git pull`, via
> /actualizar) e instalar. Tus notas y tus /orden van a TU carpeta ~/cerebro, nunca aca. Si queres una
> mejora, pedisela a Lautaro.

Sos Claude Code y acabas de recibir este paquete. Es la ARQUITECTURA de un segundo
cerebro para vender productos digitales low-ticket, preparada por Lautaro Cuvalo con su operacion
real para su equipo y sus amigos. Lee esto entero antes de tocar nada.

## Que es y que no es
- Es: un vault de markdown vacio con su constitucion (CLAUDE.md), plantillas,
  9 comandos, 30 skills de negocio, las herramientas que esas skills usan y los
  guardianes que evitan errores caros (secretos pegados en el chat, gastos sin
  confirmar, afirmaciones sin verificar).
- No es: el conocimiento de nadie. No viaja una sola nota, leccion, dato, cuenta,
  dominio ni alumno de la academia. El contenido lo pone el dueno, trabajando.

## De donde viene este paquete
El dueno lo CLONO desde GitHub (repo privado 2docerebro-lautaro-cuvalo de Lautaro, con
invitacion; hasta el 2026-10-21 se llamaba cerebro-nahue y GitHub redirige el nombre viejo). Las mejoras que
publique Lautaro se traen con /actualizar.

## Que trae ademas del sistema vacio
- Notas y lecciones de Meta Ads, creativos y operacion, ya destiladas y genericas (sin
  datos de ninguna oferta de Lautaro).
- La skill escala-madrugada y su herramienta escala_madrugada.py (bot de presupuesto
  por franja horaria; vivo SOLO con autorizacion escrita del dueno del negocio).
- El Chrome de trabajo: herramientas/chrome-trabajo/LEEME.md.
- Desde 2026-10-21: todas las skills del sistema de Lautaro (investigar, ofertar, landings,
  cobro por mercado, UGC dopamina, etc.), los comandos /minar y /landing-xray, los
  protocolos de Meta (armado, testeo, aprendizaje, registro de pruebas), las reglas
  19 a 24 de CLAUDE.md y los guardianes hook-armado-meta, hook-criterio-creativos y
  hook-responder-en-espanol. Ninguna oferta de Lautaro viaja en esto: los moldes vienen
  vacios y se completan con la oferta en la que se trabaje.

- Desde 2026-11-20: comando /biblioteca (biblioteca de anuncios: que anuncio vende, por oferta y pais,
  publicada como artifact) y skills bot-de-escala, jurado, montar-impultienda, postcompra,
  filtros-perfeccion y comprar-dominio, mas creativos actualizada. Herramientas nuevas:
  herramientas/biblioteca/, herramientas/escala/ (bots de escala de referencia + escala-config.ejemplo.json)
  y herramientas/jurado/ (jurado de clientes ideales). Todo sin datos de ninguna oferta.

## El orden (no se saltea ningun paso; cada uno tiene su criterio de terminado)
1. Requisitos: Python 3 y git. En Windows NO uses `python3`: suele ser un acceso
   directo de la Microsoft Store que no ejecuta nada; ahi el comando es `py -3`.
   Si falta alguno, guia al dueno
   para instalarlo y espera a que te avise.
     Mac:      xcode-select --install   (trae los dos)
     Windows:  winget install -e --id Python.Python.3.12
               winget install -e --id Git.Git
               (despues hay que cerrar y volver a abrir VS Code)
   TERMINADO: `python3 --version` (Windows: `py -3 --version`) y `git --version` responden.
2. Instalar: parado en esta carpeta, `python3 instalar.py` (Windows: `py -3 instalar.py`).
   Lee el veredicto. [error] = no sigas, resolve lo que lista. [ok] u [ok con avisos] = segui.
   TERMINADO: existe la carpeta cerebro en el HOME del dueno con CLAUDE.md adentro.
3. Git con nombre: si `git config --global user.name` esta vacio, pedile al dueno su
   nombre y mail y configuralos. Sin eso /orden no puede guardar.
4. Pedile al dueno que CIERRE este chat y abra VS Code en la carpeta cerebro
   (Archivo -> Abrir carpeta). Las reglas y los guardianes se cargan al abrir la
   sesion, nunca en caliente. El resto se hace en el chat nuevo.

## En el chat nuevo (el mensaje 2 del instructivo lo dispara)
5. Probar que GUARDA antes que cualquier otra cosa: el dueno cuenta algo real,
   /orden, y `git -C ~/cerebro log -1` muestra un commit nuevo. Si no aparece:
   `python3 ~/herramientas/diagnostico-cerebro.py` (Windows: `py -3 ...`) y resolve lo que liste.
6. Entrevista de objetivos: si el ## Perfil de CLAUDE.md dice (pendiente), conducila vos
   siguiendo ~/cerebro/ENTREVISTA-OBJETIVOS.md hasta completar perfil, proyectos y metas.
   Si el perfil ya esta completo (por ejemplo el de Nahue), confirma con el dueno que siga
   siendo correcto y segui.
7. Traer el contexto que ya existe: el dueno le pide a la app de Claude (o a ChatGPT)
   todo lo que sabe de el y te lo pega. Guardalo crudo en 00-inbox/ y destilalo en
   notas con source: "exportado de la app, FECHA".
8. Obsidian: el dueno abre la carpeta cerebro como boveda (Abrir carpeta como boveda,
   NUNCA "crear nueva boveda").

## Si te pegan un link de claude.ai
Es una pagina privada de otra cuenta: no la vas a poder abrir y no es un problema a
resolver. No la reintentes, no uses curl ni WebFetch contra ella. Todo lo que esa
pagina tiene esta en esta carpeta.
