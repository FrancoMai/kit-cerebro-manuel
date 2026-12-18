> SUPERADA 2026-12-02: reemplazada por el MODO HIBRIDO (lanzar-trabajador.ps1 + ayudantes del candado) en las skills lanzar/clonar/modelar. No guardar.

# Propuesta aprendiz 2026-12-02: trabajador claude -p sin flags de permisos

Accion: ADD (leccion nueva) + UPDATE (marcar contradicha la propuesta 2026-11-28-meta-sin-conector-claude-headless-y-start-time.md, linea 18).
Recurrencia: SI. 5 chats con la misma causa = 3 strikes. Checklist ya dentro de las skills (Franco agrego "TRABAJADOR SIN PERMISOS EXTRA" en modelar-oferta, clonar-oferta, lanzar-oferta). No agente nuevo.

## Senal de deteccion
Estas por lanzar un trabajador `claude.exe -p` (modela/lanza/clona X, ampliacion, cualquier trabajador headless).

## Causa raiz
El orquestador agrega por su cuenta flags que saltan permisos (`--dangerously-skip-permissions`, `--permission-mode bypassPermissions`); el clasificador del modo automatico lo bloquea como debilitar la supervision, y luego culpa al modo en vez de a su propio flag.

## Leccion propuesta (04-lecciones/2026-12-02-trabajador-claude-p-sin-flags-de-permisos.md)
---
type: leccion
created: 2026-12-02
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "Franco, sesion 2026-12-02"
---
# Trabajador claude -p: sin flags de permisos

## Punto clave
Al lanzar un trabajador `claude.exe -p`, JAMAS agregar `--dangerously-skip-permissions` ni `--permission-mode bypassPermissions`. El modo automatico lo bloquea ("Undermining Oversight") y la oferta no arranca. La receta que funciona: `$null | & "~\.local\bin\claude.exe" -p "<prompt de 1 linea>" *> <log>` con run_in_background, sin flags de permisos.

## Accion
- Copiar la receta de clonar-oferta SKILL.md tal cual.
- Si el clasificador bloquea: la causa es el flag que agregaste; sacalo y relanza. Prohibido culpar al modo automatico o pedirle a Franco cambiar permisos o modo.
- Lo que resolvio los conectores caidos (nota 28/11) fue abrir el trabajador claude.exe -p (trae los conectores); el flag de saltar permisos era un agregado innecesario. Franco NO quiere permiso total: permisos a medida (todo el procedimiento sin frenos, incluido reconectar MCP existentes), pero NUNCA gastar plata ni borrar sin su OK.
- Al explicar una nota o leccion a Franco: separar la causa que resolvio el problema de los agregados que la acompanaron.
- Ejemplo: 5 chats con "modela X" el 2026-12-02 bloqueados por el flag; sin flag arranco al primer intento.

## Linea de INDEX (area cerebro-ia)
- [[2026-12-02-trabajador-claude-p-sin-flags-de-permisos]] — estas por lanzar un trabajador claude -p: sin --dangerously-skip-permissions ni bypassPermissions; receta de clonar-oferta; si bloquea, sacar el flag.

## Linea de checklist (reglas-de-franco-para-agentes.md)
- 2026-12-02 | orquestadores de ofertas | Lanza claude -p sin flags de permisos (receta clonar-oferta); si bloquea, saca el flag. [[2026-12-02-trabajador-claude-p-sin-flags-de-permisos]]
- 2026-12-02 | todo agente | Al explicar una nota o leccion, separa la causa que resolvio el problema de los agregados que la acompanaron. [[2026-12-02-trabajador-claude-p-sin-flags-de-permisos]]

## Parche a la propuesta vieja
_staging/aprendiz-propuestas/2026-11-28-meta-sin-conector-claude-headless-y-start-time.md, linea 18: agregar al tope "CONTRADICHA 2026-12-02 por [[2026-12-02-trabajador-claude-p-sin-flags-de-permisos]]: no usar --permission-mode bypassPermissions" y quitar ese flag del comando.
