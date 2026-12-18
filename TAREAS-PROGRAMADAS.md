| Tarea | Hora AR | Repite | Que ejecuta |
|---|---|---|---|
| Cerebro-Activar-Auditoria-1412 | 00:00 |  | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 ~\cerebro\_staging\auditoria-campanas-2026-12-13\activar-0000.py |
| Cerebro-Ampliacion-Idioma | 01:45 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\ampliacion-idioma.ps1 |
| Cerebro-Analista-Anuncios | 03:30 |  | powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File ~\herramientas\analista-diario.ps1 |
| Cerebro-Aprendiz-Semanal | 03:35 |  | C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File ~\herramientas\rutina-analisis.ps1 -Tipo aprendiz |
| Cerebro-Aprendizaje-Diario | 02:50 |  | powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File ~\herramientas\aprendizaje-diario.ps1 |
| Cerebro-Atencion-Diaria | 02:30,14:30 | , | powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "~\herramientas\atencion-diaria.ps1" |
| Cerebro-Auditor-Diario | 01:00 |  | powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -Command "py -3 ~\herramientas\auditor-cerebro.py" |
| Cerebro-Autoresolutor-Auditor | 02:40 |  | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 ~\herramientas\gerente\autoresolutor-auditor-haiku.py |
| Cerebro-Cambio-EE-1y5 | 00:00 |  | C:\Windows\System32\(tarea puntual de una oferta, ya vencida) |
| Cerebro-Cambio-EE-6789 | 00:00 |  | C:\Windows\System32\(tarea puntual de una oferta, ya vencida) |
| Cerebro-Cambio-Renov-IN-UA-GR | 00:00 |  | C:\Windows\System32\(tarea puntual de una oferta, ya vencida) |
| Cerebro-Cambio-SinBlur-SO | 00:00 |  | C:\Windows\System32\(tarea puntual de una oferta, ya vencida) |
| Cerebro-Cambio-Subs-UA | 00:00 |  | cmd.exe /c py -3 cambio_subs_00h.py --confirmar >> cambio-subs-00h-salida.txt 2>&1 |
| Cerebro-Cazador-Ofertas | 01:20 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\cazador-ofertas.ps1 |
| Cerebro-Chequeo-Gasto-Meta-1412 | 16:00 |  | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 "~\herramientas\chequeo-gasto-meta-1412.py" |
| Cerebro-Clarity-Diario | 03:40 |  | powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File ~\herramientas\clarity-diario.ps1 |
| Cerebro-Cola-Ofertas | 05:00 | PT20M | ~\AppData\Local\Programs\Python\Launcher\py.EXE -3 ~\herramientas\cola-ofertas.py correr |
| Cerebro-Comparar-Pasarelas-1912 | 03:50 |  | ~\herramientas\comparar-pasarelas-1912.cmd  |
| Cerebro-Congruencia-Diaria | 03:45 |  | C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\congruencia-nocturna.ps1 |
| Cerebro-Contracargos-Diario | 02:00 |  | powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "~\herramientas\contracargos-diario.ps1" |
| Cerebro-Contracargos-Semanal | 03:50 |  | powershell -NoProfile -WindowStyle Hidden -File ~\herramientas\contracargos-semanal.ps1 |
| Cerebro-Control-Cambio-SinBlur | 00:15 |  | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 ~\herramientas\control-cambio-anuncios.py ~\cerebro\_staging\oferta-renovacion-so-2026-12-09\sinblur\repl.json |
| Cerebro-Cuello-Botella | 03:35 |  | C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File ~\herramientas\rutina-analisis.ps1 -Tipo cuello |
| Cerebro-Escala-Presupuesto | 01:00 |  | powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File ~\herramientas\escala-vuelta.ps1 |
| Cerebro-Fichas-Continuar | 02:20 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\fichas-continuar.ps1 |
| Cerebro-Gerente-Vigilante | 20:39,MSFT_TaskLogonTrigger | PT5M, | ~\AppData\Local\Programs\Python\Python312\pythonw.exe "~\herramientas\gerente\vigilante.py" |
| Cerebro-Historico | 03:35 |  | C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File ~\herramientas\rutina-analisis.ps1 -Tipo historico |
| Cerebro-iCloud-Liberar | 03:55 |  | powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File ~\herramientas\icloud-liberar.ps1 |
| Cerebro-Idioma-HE-JA-SO-1312 | 02:20 |  | cmd /c py -3 ~\cerebro\_staging\idioma-he-ja-so-2026-12-13\armar.py > ~\cerebro\_staging\idioma-he-ja-so-2026-12-13\log.txt 2>&1 |
| Cerebro-Jardin-Semanal | 01:30 |  | powershell -NoProfile -WindowStyle Hidden -File ~\herramientas\jardin-semanal.ps1 |
| Cerebro-Markets-Auto | 02:15 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\markets-auto.ps1 |
| Cerebro-Markets-Auto-Tarde | 14:00 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\markets-auto.ps1 |
| Cerebro-MejorasIA-Idioma-0912 | 00:00 |  | cmd.exe /c "~\herramientas\mejoras-ia-0912.cmd" |
| Cerebro-MenteEstoica-Activar-1012 | 00:00 |  | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 ~\herramientas\activar-mente-estoica-1012.py |
| Cerebro-Migrar-CP2 | 03:00 |  | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 ~\herramientas\migrar-cp2.py |
| Cerebro-OfertaSalida-Prueba-1212 | 03:50 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\lanzar-trabajador.ps1 -Carpeta _staging/oferta-salida-prueba-so -Pedido _staging/oferta-salida-prueba-so/pedi |
| Cerebro-Pasarelas-Seguimiento | 03:20 |  | ~\herramientas\pasarelas-seguimiento.cmd  |
| Cerebro-Precios-Minimos-1212 | 01:30 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\precios-minimos-guardian.ps1 |
| Cerebro-Prueba-Reparador-Py | 04:16 |  | ~\AppData\Local\Programs\Python\Launcher\py.EXE -3 -c "print(1)" |
| Cerebro-Recordatorio-Login-Claude | 06:00 |  | ~\herramientas\recordatorio-login-claude.cmd  |
| Cerebro-Reintentos | 02:15 | PT15M | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 ~\herramientas\reintentar.py correr |
| Cerebro-Relanzamiento-Dia2 | 06:15 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\lanzar-trabajador.ps1 -Carpeta _staging/relanzamiento-gasto-cero-2026-12-10 -Pedido _staging/relanzamiento-ga |
| Cerebro-Relanzamiento-Vigia | 16:29 | PT15M | powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File ~\cerebro\_staging\relanzamiento-gasto-cero-2026-12-10\vigia.ps1 |
| Cerebro-Renovacion-Diaria | 01:50 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\renovacion-diaria.ps1 |
| Cerebro-Reporte-Diario-0600 | 06:00 |  | ~\AppData\Local\Programs\Python\Python312\pythonw.exe "~\herramientas\telegram-escucha.py" --reporte |
| Cerebro-Respaldo | 03:55 |  | ~\AppData\Local\Programs\Python\Python312\python.exe "~\herramientas\respaldo.py" |
| Cerebro-Retomar-LandingAud-DulcesGR-1312 | 10:00 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\lanzar-trabajador.ps1 -Carpeta _staging/oferta-dulces-navidad-vender-gr -Pedido _staging/oferta-dulces-navida |
| Cerebro-RO-Cambio-1312 | 00:00 |  | ~\AppData\Local\Programs\Python\Launcher\py.EXE -3 ~\herramientas\ro-cambio-1312.py --confirmar |
| Cerebro-Skill-Con-vs-Sin | 03:25 |  | C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File ~\herramientas\rutina-analisis.ps1 -Tipo skill-con-vs-sin |
| Cerebro-SO-IN-TW-RS-Activar-1112 | 00:00 |  | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 ~\herramientas\activar-so-in-tw-rs-1112.py |
| Cerebro-SO-SacarMD-IdiomaRumano-1312 | 00:00 |  | ~\AppData\Local\Programs\Python\Launcher\py.EXE -3 ~\cerebro\_staging\oferta-sabiduria-oculta-md\work\sacar_md.py |
| Cerebro-Stripe-Salud | 03:50 |  | ~\herramientas\stripe-salud-semanal.cmd  |
| Cerebro-Stripe-Salud-22dic | 03:50 |  | ~\herramientas\stripe-salud-22dic.cmd  |
| Cerebro-TablasJP-Activar-1112 | 00:00 |  | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 ~\herramientas\activar-tablas-jp-1112.py |
| Cerebro-Tablero-Mejora | 03:25 |  | ~\AppData\Local\Programs\Python\Launcher\py.exe -3 ~\herramientas\tablero-mejora.py |
| Cerebro-Telegram-Escucha | MSFT_TaskLogonTrigger |  | ~\AppData\Local\Programs\Python\Python312\pythonw.exe "~\herramientas\telegram-escucha.py" |
| Cerebro-Torre-Guardia | 20:23 | PT3M | "~\AppData\Local\Programs\Python\Python312\pythonw.exe" "~\herramientas\gerente\torre-servidor.py" |
| Cerebro-Upsells-AB | 03:00 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\upsells-ab-diario.ps1 |
| Cerebro-Vigia-Rechazos | 16:49 | PT15M | "~\AppData\Local\Programs\Python\Python312\python.exe" "~\herramientas\vigia-rechazos.py" |
| Cerebro-Vigilante | 04:00 |  | ~\AppData\Local\Programs\Python\Python312\python.exe ~\herramientas\salud-tareas.py --reparar |
| Cerebro-Whop-Semanal | 03:50 |  | powershell.exe -NoProfile -ExecutionPolicy Bypass -File ~\herramientas\whop-semanal.ps1 |
