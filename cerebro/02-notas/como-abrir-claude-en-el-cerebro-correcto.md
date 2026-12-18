---
type: nota
created: 2026-10-23
tags: [cerebro-ia]
source: "Conversacion con Franco 2026-10-23 (auditoria de carpetas del cerebro y del kit de Lautaro)"
status: activa
moc: "[[moc-cerebro-ia]]"
aliases: ["Abrir Claude en cerebro", "Cerebro correcto"]
---

# Como abrir Claude siempre en el cerebro correcto

## Punto clave
- Abrí Claude siempre desde `~\cerebro` (File > Open Folder). Si se abre en la carpeta madre, no carga el CLAUDE.md del cerebro.
- `2docerebro-lautaro-cuvalo` es solo lectura: se toca solo con /actualizar.

## Los tres lugares (no confundir)
- `~\cerebro` = EL cerebro de Franco. Unica boveda de Obsidian. Aca se guarda TODO (regla 36).
- `~\2docerebro-lautaro-cuvalo` = el kit de Lautaro (copia de GitHub). SOLO LECTURA. Se toca solo con /actualizar.
- `~` = carpeta madre de Windows. Tiene de todo; no se guardan notas ahi.

## Paso a paso en VS Code (una sola vez)
1. File > Open Folder...
2. Elegir `~\cerebro` > Seleccionar carpeta > "Yes, I trust".
3. Arriba del Explorer tiene que decir CEREBRO (no FRANC).
4. Abrir el chat de Claude (icono de la estrella) estando ahi. VS Code recuerda la carpeta al reabrir.
- Atajo desde Windows: clic derecho en la carpeta cerebro > Abrir con Code.

## Por que importa
Claude Code carga el CLAUDE.md de la carpeta donde se abre el chat y de las carpetas madre, no de las hijas. Un chat abierto en la carpeta madre NO carga el CLAUDE.md de cerebro. Lo que si corre en cualquier carpeta: el aviso de recordatorios (lee HOT.md). La memoria de Claude es por carpeta: respaldo en [[memoria-de-claude-sobre-franco]].

## /actualizar
Solo trae mejoras que Lautaro PUBLIQUE en GitHub (git pull a la carpeta del kit + instalar.py). No ve su cerebro en vivo. Si Lautaro pasa archivos por otro medio, se guardan a mano en cerebro.

## Auditoria 2026-10-23
- Kit de Lautaro vs cerebro: a Franco no le faltaba nada importante (92 archivos vs 72). Se copiaron JARDIN.md y la leccion `2026-10-12-recomendar-instalar-con-pasos-completos`.
- Un informe quedo mal guardado en el kit (DOSSIER-patrones-pdf): copiado a `_staging/espionaje/patrones-pdf/`. El original sigue en el kit (no se borra sin OK).
- `pl-launch` (447 MB, archivos de trabajo de Polonia), `herramientas` y `fuentes` quedan afuera A PROPOSITO (pesados / infraestructura); la nota de Polonia los nombra.
- Sin tocar, pendiente de OK de Franco: `Rave.dat` y `status.html` en la carpeta madre (restos), `Documents/finanzas-dashboard`.

## Mapa de la carpeta madre ~ (analisis 2026-10-24)
El instalador del kit (instalar.py) reparte A PROPOSITO en 4 lugares; los guardianes de ~/.claude/settings.json apuntan por ruta absoluta a ~/herramientas, asi que NO se junta todo en cerebro.
- SIRVEN al cerebro: `cerebro` (notas, unico lugar de conocimiento), `herramientas` (scripts y guardianes; 9.498 de sus archivos son el Chrome de trabajo), `fuentes` (material crudo, nunca entra al cerebro), `.claude` (skills, comandos, settings), `.claude-mem` + `claude-mem` (memoria automatica entre chats), `.headroom` (compresor de contexto).
- Kit: `2docerebro-lautaro-cuvalo` (solo lectura; solo /actualizar).
- Del proyecto Polonia: `pl-launch` (447 MB, archivos de trabajo; la nota de 05-proyectos lo nombra).
- Programas de terceros, ocultos, no se tocan: `.bun .cache .config .copilot .local .lyra-cli .omniroute .serena .vscode .vscode-shared`.
- Respaldos viejos (sept): `claude_backup`, `headroom_backup` (claude_backup trae un .credentials.json: sensible; decidir con Franco).
- Personal, fuera del cerebro: `Downloads` (libros originales: NUNCA tocar), `OneDrive`, `Apple` (copias del iPhone), `Documents` (finanzas-dashboard), `Music`, `Splice`, `Videos`, `Claude` (Artifacts).
