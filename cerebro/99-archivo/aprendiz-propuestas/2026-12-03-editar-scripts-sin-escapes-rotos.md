# Propuesta aprendiz: editar scripts sin heredoc con escapes; verificar parseo y bytes

Accion: UPDATE (linea INDEX 129 "Estas por probar un hook o script con JSON o rutas de Windows"). Recurrencia: 2da vez de "escapes rotos al escribir codigo por shell" (1ra 2026-11-29). No es 3er strike; a la 3ra: compuerta mecanica (script que valide parseo tras editar).

## Senal de deteccion
Estas por insertar o reemplazar codigo en un .py/.ps1 con un heredoc de Python/Bash o un script de reemplazo que lleva rutas de Windows (`\r`, `\n`, `\t` en `\registro`, `\notas`, `\tareas`) o `'\n'` dentro del texto nuevo.

## Causa raiz
Se edito codigo con strings normales de Python dentro de un heredoc, donde `\r`/`\n` se interpretan como retorno de carro y salto real, y no se verifico el archivo resultante (parseo + bytes), asi que el script quedo roto en silencio.

## Leccion (ADD, 2026-12-03-editar-scripts-con-heredoc-rompe-escapes.md)
---
type: leccion
created: 2026-12-03
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
recurrencias: 2
---
# Editar scripts por heredoc rompe escapes en silencio

## Punto clave
Codigo nuevo en un script = herramienta Edit (o Write a un .py del scratchpad). Si igual va por script: rutas con '/', saltos con chr(10), nunca '\n' ni '\r' sueltos en strings normales. Despues verificar: ast.parse (.py) o parser de PowerShell (.ps1) y grep con cat -A buscando ^M.

## Que paso (2026-12-03)
'02-notas\registro' en un heredoc quedo '02-notas<CR>egistro' y rompio sin error el control de revisiones vencidas de analista-diario.ps1; '\n' en el texto de reemplazo se volvio salto real y rompio salud-tareas.py.

## Accion
1. Edit primero. 2. Si es script: '/', chr(10), raw strings. 3. Verificar: `py -3 -c "import ast,sys;ast.parse(open(sys.argv[1],encoding='utf-8').read())" <f>`; .ps1: `[System.Management.Automation.Language.Parser]::ParseFile(...)` sin errores; `cat -A <f> | grep '\^M'` vacio. 4. Correr el script real una vez.

## Linea de INDEX (reemplaza la linea 129, mismo lugar)
- **Estás por editar un script con rutas Windows o '\n'** → Edit o .py del scratchpad, no heredoc; rutas '/', chr(10); ast.parse/parser PS y cat -A sin ^M [[2026-12-03-editar-scripts-con-heredoc-rompe-escapes]]

## Linea de checklist (reglas-de-franco-para-agentes.md)
- 2026-12-03 | quien edita scripts | Codigo en scripts: Edit o .py del scratchpad; rutas '/', chr(10); despues ast.parse o parser PS y cat -A sin ^M. [[2026-12-03-editar-scripts-con-heredoc-rompe-escapes]]

## Moldes a cambiar
Busqueda: `propagar-regla.py buscar heredoc` y `"rutas de Windows"` = 0 moldes (ningun agente/skill/prompt manda editar por heredoc). Moldes a tocar:
- `~\cerebro\04-lecciones\INDEX.md`, linea 129: reemplazar por la linea de INDEX de arriba.
- `~\cerebro\02-notas\reglas-de-franco-para-agentes.md`, Checklist aprendido (al final): agregar la linea de checklist.
- `~\cerebro\CLAUDE.md` linea 89 (bloque "Windows: donde este cerebro diga python3..."): agregar al final " Codigo en scripts: Edit, rutas '/', chr(10); verificar parseo (ast.parse / parser PS) y cat -A sin ^M (2026-12-03)."
- Reparar (si no se hizo ya): `analista-diario.ps1` y `salud-tareas.py`; verificar con el paso 3 de la leccion.
Patron viejo para `propagar-regla.py viejo`: no hay.
