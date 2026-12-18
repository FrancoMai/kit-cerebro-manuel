@echo off
cd /d ~\cerebro
rem Dueno fijo del candado (reparador 2026-12-11): la tarea no tiene sesion; sin esto fallaba "NO ES TU CANDADO".
set CEREBRO_DUENO=0b77c324-46a3-4e48-a838-8b284b5ba04a
"~\AppData\Local\Programs\Python\Launcher\py.exe" -3 ~\herramientas\gerente\gerente.py lanzar _staging/pasarelas-auditoria-2026-12-10 _staging/pasarelas-auditoria-2026-12-10/pedido-seguimiento.md --modelo opus --esfuerzo low >> ~\herramientas\logs\pasarelas-seguimiento.log 2>&1
