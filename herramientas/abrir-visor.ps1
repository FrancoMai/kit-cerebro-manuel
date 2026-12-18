# Abre el visor: mira y maneja el Chrome headless desde http://127.0.0.1:8765
# El navegador de trabajo corre en segundo plano (puerto 9333), sin ventana en pantalla

py -3 ~\herramientas\visor.py 9333 8765 | Out-Host
