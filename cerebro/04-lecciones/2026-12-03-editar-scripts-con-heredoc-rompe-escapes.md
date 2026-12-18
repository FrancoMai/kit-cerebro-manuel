---
type: leccion
created: 2026-12-03
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
recurrencias: 4
---
# Editar scripts por heredoc rompe escapes en silencio

## Punto clave
Codigo nuevo en un script = herramienta Edit (o un .py en el scratchpad). Si igual va por script: rutas con '/', saltos con chr(10), nunca barra-n ni barra-r sueltas en strings normales. Despues verificar: ast.parse (.py) o parser de PowerShell (.ps1) y cat -A sin ^M.

## Que paso (2026-12-03)
Una ruta '02-notas' + barra + 'registro' en un heredoc quedo con un retorno de carro y rompio sin error el control de revisiones vencidas de analista-diario.ps1; una barra-n en el texto de reemplazo se volvio salto real y rompio salud-tareas.py. Ambos reparados y verificados.

## Accion
1. Edit primero. 2. Si es script: '/', chr(10), raw strings. 3. Verificar parseo (ast.parse / Parser::ParseFile sin errores) y bytes (cat -A sin ^M). 4. Correr el script real una vez.

- 2026-12-11 (recurrencia 3): sed con ruta Windows 'C:\Users\...' dentro de un .ps1 y '\n\n' en heredoc de Python rompieron jardin-semanal.ps1 y orden-candado.py; arreglo: variable Join-Path + regex, chr(10)*2, y parser de PowerShell = 0 errores.
- COMPUERTA desde 2026-12-11: hook PostToolUse ~/herramientas/hook-script-roto.py revisa cada .py/.ps1 de herramientas tras Edit/Write/Bash/PowerShell (compila, parsea, caracteres de control, ruta C: rota) y ordena arreglarlo solo con causa raiz y prueba real. Al estrenarlo encontro 2 scripts rotos desde antes (auditar-landing.py y salud-tareas.py:  convertido en caracter invisible, la regex nunca encontraba nada); arreglados y probados.

- Recurrencia 4 (2026-12-12): torre_vivo.py tenia un  convertido en caracter de control (la regex NECESITO-FRANCO nunca matcheaba, la torre no mostraba que pedia cada oferta) y un heredoc con 'C:\Users' dio SyntaxError unicodeescape. Rutas Windows en heredoc = os.path.expanduser u os.path.join, o Edit.
