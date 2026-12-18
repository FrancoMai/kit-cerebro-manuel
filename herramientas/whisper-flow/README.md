# Whisper Flow local — edición macOS

Dictado por voz que corre **entero en tu Mac**. Nada sube a internet, no hay
cuenta, no hay API key, no hay suscripción. Mantenés apretadas dos teclas,
hablás, las soltás, y el texto aparece escrito donde esté el cursor — con
acentos, comas, puntos y párrafos.

Es un Whisper Flow pensado para Windows, portado a Apple Silicon. La lógica
de redacción, los filtros anti-música y la poda de bucles son las del original,
tal cual, con sus números medidos. Lo que cambió es la máquina de abajo.

---

## Por qué no alcanzaba con copiar la carpeta

El paquete original usa **faster-whisper**, que corre sobre CTranslate2. Medido
en una Mac con Apple Silicon:

```
ctranslate2.get_supported_compute_types('mps')    -> unsupported device
ctranslate2.get_supported_compute_types('metal')  -> unsupported device
ctranslate2.get_supported_compute_types('cpu')    -> {float32, int8, int8_float32}
```

O sea: **CTranslate2 no puede tocar la GPU de una Mac.** El motor que en una PC
con Windows usa la placa NVIDIA, acá corre en el procesador y nada más. Además
`keyboard`, `winsound` y las APIs de ventanas son de Windows.

Por eso esta versión cambia el motor por uno que sí usa la GPU (MLX, el
framework de Apple) y reemplaza la capa de sistema.

### Lo que se ganó, medido en una Mac con Apple Silicon

Un dictado normal de 4,8 segundos — el tiempo que esperás después de soltar
las teclas:

| motor | espera | |
|---|---|---|
| `parakeet` | **116 ms** | el que quedó puesto |
| `mlx-whisper` | 413 ms | si necesitás `vocabulario` |
| `faster-whisper` | **4.617 ms** | lo que venía de Windows |

Y no es sólo velocidad: sobre 6 audios con dos voces y la jerga del negocio,
parakeet se equivocó **menos** (WER 3,21% contra 4,59% de Whisper). Gana en
las dos cosas, así que quedó de titular.

Volvés a medirlo cuando quieras con `--banco archivo.wav`.

---

## Las teclas

| Tecla | Qué hace |
|---|---|
| **Mantener `Ctrl` + `Option` (las de la izquierda)** | dictás mientras las tenés apretadas; al soltar, se escribe |
| `Ctrl + Option + Espacio` | dictado largo: una vez enciende, otra apaga |
| `Ctrl + Option + S` | transcribe **lo que suena en la Mac** (necesita BlackHole) |
| `Ctrl + Option + V` | abre el **portapapeles** con todo lo dictado |
| `Ctrl + Option + C` | vuelve a copiar lo último |

Un pitido agudo = empezó a grabar. Uno grave = terminó y está transcribiendo.

**Por qué Ctrl+Option.** En Windows el gesto era `Ctrl`+`Win`. En un teclado
Mac, las dos teclas que están en **esa misma posición física** son `Ctrl` y
`Option`, así que el dedo hace exactamente lo mismo. Si preferís otra cosa,
`hotkey` en `config.json` acepta cualquier combo sostenido — incluso los
nombres de Windows: `"left ctrl+left windows"` se entiende como Ctrl+Cmd.

**Ningún atajo tuyo se rompe.** Hacen falta las dos teclas juntas, y si
mientras las tenés apretadas tocás una tercera, se da cuenta de que era un
atajo, tira la grabación y ni pita.

---

## Los dos permisos de macOS

Esto es lo único que no se puede automatizar: macOS los guarda en una base de
datos protegida por el sistema.

1. **Accesibilidad** — para leer el teclado global y pegar el texto.
   Ajustes del Sistema → Privacidad y seguridad → **Accesibilidad** → `+` →
   agregar **Whisper Flow** (está en `~/Applications`).
   Sin esto el programa arranca, no tira ningún error y **no reacciona a las
   teclas**.
2. **Micrófono** — la primera vez que dictes, macOS lo pregunta solo.

Para chequear si el permiso está puesto:

```
~/herramientas/whisper-flow/.venv/bin/python \
  ~/herramientas/whisper-flow/whisper_flow.py --permisos
```

---

## Arrancar y parar

```
~/herramientas/whisper-flow/iniciar.command     arranca con ventana a la vista
~/herramientas/whisper-flow/parar.command       lo corta, corra como corra
```

Para que arranque solo al prender la Mac:

```
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.whisperflow.plist
```

Y para desactivarlo:

```
launchctl bootout gui/$(id -u)/local.whisperflow
```

---

## Ajustes (`config.json`)

Se edita con cualquier editor y se reinicia el programa.

| Campo | Para qué |
|---|---|
| `motor` | `auto` (recomendado), `parakeet`, `mlx-whisper` o `faster-whisper` |
| `hotkey` | qué sostener para dictar |
| `duracion_minima` | cuánto hay que sostener para que cuente como dictado |
| `duracion_maxima` | tope del dictado largo en segundos (`1800` = 30 min). **Recorta, no avisa** |
| `modelo` | para los motores Whisper: `large-v3-turbo`, `large-v3`, `medium`, `small` |
| `idioma` | `es` fijo por velocidad. `auto` si cambiás de idioma seguido |
| `salida` | `pegar` / `portapapeles` / `escribir` |
| `pausa_parrafo` | segundos de silencio que abren párrafo nuevo |
| `quitar_muletillas` | `false` si querés todo tal cual lo dijiste |
| `vocabulario` | palabras raras — **sólo la usan los motores Whisper** |
| `microfono` | número del micro (mirá `--dispositivos`) |
| `sonido` | `false` para que no pite |

Las palabras que igual salgan mal se corrigen en `diccionario.txt`, con la
forma `como lo escucha => como se escribe`. Eso funciona con cualquier motor.

---

## Si algo no anda

```
python whisper_flow.py --permisos       ¿está el permiso de Accesibilidad?
python whisper_flow.py --probar         graba 5s y te dice qué escuchó
python whisper_flow.py --dispositivos   lista los micrófonos
python whisper_flow.py --banco a.wav    vuelve a medir los motores
```

Todo lo que pasa queda escrito en `whisper-flow.log`, en esta misma carpeta:
ahí dice si te escuchó, cuánto grabó, con qué nivel y qué entendió. Cada línea
trae el `RTF` (segundos de cómputo por segundo de audio).

Para que `Ctrl+Option+S` funcione hay que instalar un dispositivo de loopback:
[BlackHole](<URL>). macOS no trae nada parecido
a la "Mezcla estéreo" de Windows.
