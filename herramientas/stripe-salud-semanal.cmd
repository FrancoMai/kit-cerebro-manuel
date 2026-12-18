@echo off
cd /d ~\cerebro
set CEREBRO_DUENO=0b77c324-46a3-4e48-a838-8b284b5ba04a
"~\AppData\Local\Programs\Python\Launcher\py.exe" -3 ~\herramientas\gerente\gerente.py lanzar _staging/stripe-salud _staging/stripe-salud/pedido-semanal.md --modelo opus --esfuerzo low >> ~\herramientas\logs\stripe-salud.log 2>&1
