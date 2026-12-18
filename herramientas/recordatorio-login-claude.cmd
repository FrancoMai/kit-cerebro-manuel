@echo off
rem Recordatorio unico (Franco, torre 2026-12-10): el login de Claude vence 2027-01-02; sin el, bot, Telegram y respaldo dejan de correr.
"~\AppData\Local\Programs\Python\Launcher\py.exe" -3 ~\herramientas\telegram.py --urgente "Franco: tu login de Claude en la PC vence el 02/01/2027. Si vence, el bot, Telegram y el respaldo dejan de correr. Que hacer: abri Claude Code y escribi  ! claude setup-token  -> se abre el link de login, entras con tu cuenta y listo (dura 1 anio). Despues decime 'listo' en la torre y yo verifico." >> ~\herramientas\logs\recordatorio-login-claude.log 2>&1
