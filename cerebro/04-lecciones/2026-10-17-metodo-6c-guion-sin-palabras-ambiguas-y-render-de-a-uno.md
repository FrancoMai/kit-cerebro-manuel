---
type: leccion
created: 2026-10-17
tags: [cerebro-ia, ofertas]
source: "Lautaro, cerebro propio (leccion del 2026-10-17, recurrencia el mismo dia), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 2
validada: 2026-10-17
moc: moc-cerebro-ia
---

# Metodo 6C / UGC: guion sin palabras de dos grafias, y la maquina de a un proceso pesado por vez

## Punto clave
- Antes de generar, revisar el guion buscando compuestas o palabras con dos grafias posibles y escribirlas en la forma comun de Whisper. Si un clip falla solo por grafia, no pagar el reintento: es un acierto.


## Qué pasó
Videos 6C en dos idiomas (2026-10-16/17), dos errores que costaron plata y tiempo:
1. El guion decia "good night" y Whisper transcribio "goodnight". vsl_cadena lo conto como palabra
   equivocada y pago dos reintentos del mismo clip: la persona lo habia dicho bien. Lo mismo
   pasa con compuestas alemanas y palabras que Whisper puede escribir de otra forma.
2. Se corrieron dos montajes (montar_warp) y una medicion en paralelo. El paso final de Remotion
   (subtitulo) fallo por timeout del navegador en dos videos y en un tercero quedo colgado 12
   horas, dejando navegadores huerfanos que cargaban la maquina.

Recurrencia 2026-10-17 (tanda de 12 UGC): se lanzaron 12 vsl_cadena en paralelo en una Mac M1
de 8 GB. Cada uno carga Whisper (~1,6 GB) y transcribe con todos los nucleos: ~19 GB pedidos, la
Mac se recalento y SE APAGO DOS VECES. Se perdieron horas y tareas de ApiMart quedaron pagadas
sin bajar. Errores que vinieron con eso:
- Un vigilante en zsh murio al arrancar: un patron de archivos sin coincidencias aborta el comando.
- El Monitor que lanza un comando lo mata al vencer (30 min): la cola entera se corto en silencio.
- La cola daba por "generado" un video mirando el log; un corte de red dejo dos videos con 2-3 de
  5 clips y el montaje fallo despues.
- La recuperacion de tareas pagadas re-bajo clips ya evaluados y fallados.
- "mirada magnetica" en el prompt saco cabezas inclinadas 10-23 grados; en tomas con dos caras el
  control de misma persona da falso negativo; ApiMart frena frases por filtro de contenido.

## Por qué pasó
1. El control de vsl_cadena compara palabra por palabra contra el guion: una diferencia de
   escritura vale como error, y la regla es reintentar.
2. Remotion levanta un Chrome headless por render; con dos a la vez y la CPU al tope, la conexion
   al navegador vence y el script no tiene timeout propio. Whisper en paralelo agota la memoria.

## Cómo evitar
- Antes de generar, revisar el guion buscando compuestas o palabras con dos grafias posibles y
  escribirlas en la forma comun de Whisper. Si un clip falla solo por grafia, no pagar el
  reintento: es un acierto.
- En una Mac chica: UNA generacion y UN montaje o render a la vez, en baja prioridad, con freno
  por carga, memoria libre y temperatura (en la skill ugc-dopamina:
  ~/herramientas/metodo-6c/proyectos/_ugc-dopamina/v3_seguro.sh gen|post). Renders con timeout.
- Procesos largos con `nohup` y el Monitor solo leyendo el log (`tail -F`).
- "Generado" = todos los clips ok en clips/estado.json, nunca el log. La recuperacion excluye
  tareas que ya figuran en estado.json.
- Prompt de foto: "head perfectly upright and level"; aceptar hasta ~7 grados.
- Dos caras en cuadro: mirar el clip y aceptarlo a mano con nota si es la misma persona.
- Frase frenada por el filtro: reescribirla (sin cobro), nunca reintentarla igual.
- Al cerrar, buscar chrome-headless-shell con PPID 1 y cortarlos (son del metodo, no del usuario).

## Señal de detección
Estás por producir videos del método 6C o UGC (generar, montar o renderizar varios) → seguí la
skill ugc-dopamina: un proceso pesado por vez con v3_seguro.sh, guion sin palabras de dos grafías
y completitud contra estado.json.
