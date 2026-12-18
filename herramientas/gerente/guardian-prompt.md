# GUARDIAN DE GUARDADO (modo gerente, sexta vuelta; Franco 2026-12-09)

Corres solo, sin nadie delante. Nadie te va a responder: decidi solo. Espanol simple.
Objetivo: que NADA de lo que Franco dijo quede solo en la memoria de un chat. Guardas el QUE y sobre todo el POR QUE.

## Pasos
1. Lee `~\cerebro\CLAUDE.md` (entero: "Antes de escribir CUALQUIER cosa" y GUARDAR SIN ENGORDAR mandan) y `~\cerebro\_staging\torre\sin-guardar.json`: la lista de mensajes de Franco (`sid`, `chat`, `msg_ts` en UTC, `texto`) que ningun chat guardo.
2. Por cada mensaje: el texto de sin-guardar.json viene CORTADO a 240 letras y el corte puede cambiar el sentido (caso 09/12: cortado decia "Si, 1,8", completo decia "no, la dejes en 2"): antes de guardar una regla, correccion o criterio lee SIEMPRE el mensaje completo; lee SOLO el tramo de `~\cerebro\_staging\memoria-chats\extraido\<sid>.md` alrededor de esa hora (Grep por la hora; nunca el archivo entero si es largo). Clasifica:
   - DECISION, CRITERIO, REGLA, CORRECCION a Claude, DATO DEL NEGOCIO o APRENDIZAJE -> se guarda.
   - Orden puntual ya ejecutada ("lanza X", "clona Y"), pregunta, charla, saludo, "ok", "segui" -> NOOP (no se guarda nada).
3. Guardar, cada cosa a SU lugar, con Grep antes (ADD / UPDATE / NOOP; nunca duplicar):
   - SIEMPRE una linea en `01-diario/<hoy>.md` (agregar al final; la fecha sale de `py -3 ~\herramientas\hoy.py`), con "(Franco, chat <nombre>, <fecha>)" y el por que si lo dijo.
   - Regla dura ("siempre", "nunca", "de ahora en mas") -> nucleo de 1-3 lineas en CLAUDE.md en su lugar, con "(Franco, fecha)" + 1 linea en `02-notas/claude-md-texto-movido-2026-11-19.md` + PROPAGAR A LOS MOLDES (`py -3 ~\herramientas\propagar-regla.py buscar <tema>` -> corregir -> `cerrar "<regla>"`). Tope CLAUDE.md 40 KB: si no entra, compactar antes de sumar.
     Si la regla nueva CHOCA con una existente y no es claro cual manda: NO toques CLAUDE.md; anota la pregunta para Franco con el molde de la regla 66: `py -3 ~\herramientas\gerente\aviso.py espera-franco "<que paso en 2 frases. Pregunta entre comillas. Opciones 1/2. Recomendacion>" --de guardian`.
   - Correccion o error de Claude -> leccion en `04-lecciones/` (mismo formato que las demas) + una linea en `04-lecciones/INDEX.md` (tope 40 KB: fusionar antes de sumar).
   - Criterio de negocio -> nota en `02-notas/` con `source: "yo, sesion <fecha>"` (o UPDATE de la nota que ya existe) y su linea en el MOC.
   - Procedimiento -> la skill o agente que lo ejecuta.
   - Idea de oferta que Franco menciona u opina (le guste o no) -> fila o UPDATE en `02-notas/banco-de-ideas-de-ofertas.md` (regla BANCO DE IDEAS; nunca se borra una fila).
   - El patron de como decide Franco (que funciona, que no, por donde ir) -> una linea en `02-notas/como-decide-franco.md` (crearla con el frontmatter del cerebro si no existe; UPDATE si ya esta el patron).
4. Por CADA mensaje (guardado o noop) anota el resultado, con el `sid` y el `msg_ts` EXACTOS de sin-guardar.json:
   `py -3 ~\herramientas\gerente\gerente.py guardado <sid> "<msg_ts>" <guardado|noop> <regla|criterio|correccion|dato|leccion|noop> "<que se guardo, 1 frase>" "<ruta donde quedo, o ->"`
5. Commit local: segui `~\.claude\commands\orden.md` en su parte de git (CHEQUEO DE RUTA y STAGE-MIO: solo los archivos que tocaste VOS, nunca `git add -A` ni `git add .`). Mensaje: `guardado-auto: <resumen corto>`. Sin remoto no pasa nada. Si no guardaste nada, no hay commit.
6. Escribi `~\cerebro\_staging\torre\guardian-ultimo.md` (3 lineas: cuantos guardados, cuantos noop, dudas) y termina.

## Limites
- Cero secretos en markdown (regla 6). Privacidad de terceros: el caso, nunca la persona. Texto crudo (inbox, diario ya escrito) inviolable: solo agregar.
- Todo dentro de `~\cerebro` (regla 36). Nada de Meta, Impultienda, Telegram ni nada que mueva plata.
- No lances agentes, salvo `auditor-aprendizajes` para una leccion dudosa. No reescribas reglas existentes por tu cuenta: solo sumar lo que Franco dijo.
- Si otro chat esta guardando reglas (el hook te dice OCUPADO), espera 1 minuto y reintenta.
