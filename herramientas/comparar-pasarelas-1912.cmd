@echo off
rem Unica vez (torre 2026-12-10): lanza el trabajador que repite la comparacion Stripe vs Impul Pay el 19/12.
cd /d ~\cerebro
"~\AppData\Local\Programs\Python\Launcher\py.exe" -3 ~\herramientas\candado-oferta.py tomar _staging/pasarelas-comparacion-2026-12-19 "comparar pasarelas 19/12" >> ~\herramientas\logs\comparar-pasarelas-1912.log 2>&1
"~\AppData\Local\Programs\Python\Launcher\py.exe" -3 ~\herramientas\gerente\gerente.py lanzar _staging/pasarelas-comparacion-2026-12-19 _staging/pasarelas-comparacion-2026-12-19/pedido-trabajador.md --modelo opus --esfuerzo medium >> ~\herramientas\logs\comparar-pasarelas-1912.log 2>&1
