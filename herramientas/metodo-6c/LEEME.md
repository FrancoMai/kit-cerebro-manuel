# El método 6C

Con esto hacés VSL y anuncios con una **persona de IA que habla a cámara y pasa por real**: la foto base sale de
ChatGPT, la cara que habla de Omni (por ApiMart), y el montaje, el subtítulo y la revisión los hace Claude Code con
los scripts de esta carpeta. Funciona en **Mac y Windows**.

## Cómo se usa

Abrí Claude Code en tu cerebro y escribí `/metodo-6c`. Nada más.

- **La primera vez** Claude prepara la computadora solo (`preparar.py`): Python 3.12, las librerías, ffmpeg, node,
  Remotion y unos 2 GB de modelos. Tarda entre 5 y 20 minutos. En Windows puede aparecer un cartel pidiendo permiso
  para instalar: aceptalo.
- **Lo único que hacés vos:** poner tu clave de ApiMart en `~/herramientas/.env`, en la línea `APIMART_KEY=`
  (la sacás en apimart.ai → API keys, con saldo cargado). Nunca la pegues en el chat.
- **Las actualizaciones** llegan con `/actualizar`, como el resto del cerebro. Tus proyectos, los modelos y el Python
  del método no se tocan.

## Qué necesitás

- Claude Code (ya lo tenés con el cerebro).
- ChatGPT Plus, para hacer la foto base en chatgpt.com.
- ApiMart con saldo. Un VSL de un minuto cuesta unos USD 4 a 5 de generación; todo lo demás es gratis.
- Unos 5 GB libres.

## Qué hay en esta carpeta

- `preparar.py`: prepara la computadora (lo corre Claude).
- `6c.py`: corre cada script con el Python del método, igual en Mac y Windows.
- `scripts/`: generar, montar, medir y revisar.
- `plantillas/`: foto base, persona, voz, cola, idioma (es, pt, en) y un guion de ejemplo.
- `ejemplo/`: un proyecto completo en castellano.
- `revisor.md`: las instrucciones del revisor que aprueba o rechaza cada video.
- `remotion/`: el subtítulo de una palabra.
- `proyectos/`: tus videos, una carpeta por proyecto.
