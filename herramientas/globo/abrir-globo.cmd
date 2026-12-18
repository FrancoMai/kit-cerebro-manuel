@echo off
rem Abre EL GLOBO: arranca el servidor si no corre y abre la pagina. Solo lee.
set "GLOBO_META_TOKEN=%META_TOKEN%"
netstat -ano | findstr /R /C:"127.0.0.1:8765 .*LISTENING" >nul
if errorlevel 1 start "" /min pythonw "%~dp0globo.py" servir --puerto 8765
timeout /t 4 /nobreak >nul
start "" http://127.0.0.1:8765
