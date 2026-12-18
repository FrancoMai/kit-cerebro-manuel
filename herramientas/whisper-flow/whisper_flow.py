#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Whisper Flow local — edicion macOS (Apple Silicon).

Port de un Whisper Flow para Windows a Mac. Mismo gesto, misma
redaccion, mismos filtros medidos: manten apretadas dos teclas, habla,
sueltalas, y el texto ya puntuado aparece donde este el cursor.
Sin nube, sin API, sin suscripcion.

QUE CAMBIO respecto del original de Windows, y por que:

  - EL MOTOR. faster-whisper (CTranslate2) NO tiene backend Metal: medido en
    esta maquina, ctranslate2.get_supported_compute_types('mps') responde
    "unsupported device". O sea que en una Mac corre en CPU y punto. Por eso
    aca el motor por defecto corre sobre MLX, que si usa la GPU.
  - LAS TECLAS. `keyboard` es de Windows (y en Unix exige root). Se usa pynput
    sobre los event taps de Quartz, que pide permiso de Accesibilidad.
  - EL PEGADO. Ctrl+V -> Cmd+V inyectado con CGEventPost.
  - LOS PITIDOS. winsound -> NSSound sobre un wav generado en memoria.
  - EL FOCO. GetForegroundWindow/AttachThreadInput -> NSWorkspace.

Modos:
    python whisper_flow.py                 arranca el escucha
    python whisper_flow.py --probar        graba 5s y transcribe (diagnostico)
    python whisper_flow.py --panel         abre el portapapeles (historial)
    python whisper_flow.py --dispositivos  lista entradas de audio
    python whisper_flow.py --permisos      revisa el permiso de Accesibilidad
    python whisper_flow.py --banco a.wav   mide los motores sobre un wav
"""
import argparse
import json
import os
import queue
import re
import subprocess
import sys
import threading
import time
import unicodedata

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_DEFAULT = os.path.join(BASE_DIR, "config.json")
DICCIONARIO = os.path.join(BASE_DIR, "diccionario.txt")
HISTORIAL = os.path.join(BASE_DIR, "historial.jsonl")
ARCHIVO_LOG = os.path.join(BASE_DIR, "whisper-flow.log")

SAMPLE_RATE = 16000
BLOQUE = 512          # muestras por bloque del microfono (32 ms)

CONFIG_BASE = {
    # --- teclas -------------------------------------------------------
    # Mantener apretadas = dictar. En Windows el gesto era Ctrl+Win; en una
    # Mac las dos teclas que estan en ESA misma posicion fisica son Ctrl y
    # Option, asi que el dedo hace exactamente lo mismo.
    # Se aceptan tambien los nombres de Windows: "left windows" -> Cmd.
    "hotkey": "left ctrl+left alt",
    "hotkey_toggle": "ctrl+alt+space",   # encender/apagar dictado largo
    "hotkey_sistema": "ctrl+alt+s",      # transcribir lo que suena en la Mac
    "hotkey_panel": "ctrl+alt+v",        # abrir el portapapeles/historial
    "hotkey_repetir": "ctrl+alt+c",      # volver a copiar lo ultimo dictado
    # --- motor --------------------------------------------------------
    # auto     = parakeet si esta, si no mlx-whisper, si no faster-whisper
    # parakeet = parakeet-tdt-0.6b-v3 en la GPU (el mas rapido, con
    #            puntuacion y mayusculas propias; no acepta vocabulario)
    # mlx-whisper   = Whisper en la GPU (acepta vocabulario/hotwords)
    # faster-whisper = solo CPU en Mac. Queda como ultimo recurso.
    "motor": "auto",
    "modelo": "large-v3-turbo",          # para los motores Whisper
    "modelo_parakeet": "mlx-community/parakeet-tdt-0.6b-v3",
    "idioma": "es",                      # es | en | pt... | auto
    "idioma_respaldo": "es",
    # Contexto que ve Whisper ANTES de escuchar. Escribirlo como una frase
    # bien puntuada y con tildes, NO como lista de palabras: Whisper imita el
    # estilo del prompt (medido 18/08/2026, ver MotorMLXWhisper.cargar).
    "prompt_inicial": "",
    # --- audio --------------------------------------------------------
    "microfono": None,                   # None = el de macOS; o un numero de --dispositivos
    "microfono_sistema": "auto",         # auto = busca BlackHole/Loopback
    "duracion_minima": 0.3,   # tambien es el seguro: un toque corto no dicta
    "duracion_maxima": 1800,  # NO avisa ni rechaza: RECORTA. 1800 = 30 min.
    "microfono_siempre_abierto": True,   # arranque instantaneo al apretar
    "preescucha": 0.35,                  # segundos previos que igual se guardan
    "retraso_pitido": 0,                 # 0 = suena apenas apretas
    # --- anti musica / anti ruido / anti alucinacion --------------------
    "solo_voz": True,
    "vad_umbral": 0.55,
    "umbral_silencio": 0.006,
    "umbral_no_habla": 0.7,
    "umbral_confianza": -1.1,
    "filtro_alucinaciones": True,
    "penalizacion_repeticion": 1.1,
    "repeticiones_dejar": 1,
    "repeticiones_tope": 15,
    "repeticiones_tope_frase": 5,
    "filtro_pasa_altos": True,
    "rms_voz_real": 0.02,
    # --- redaccion ----------------------------------------------------
    "pausa_parrafo": 1.6,
    "mayuscula_inicial": True,
    "punto_final_automatico": True,
    "quitar_muletillas": True,
    "muletillas": ["eh", "ehh", "em", "mmm", "mm", "uhm", "ajam"],
    "comandos_hablados": False,
    "vocabulario": [],                   # solo lo usan los motores Whisper
    # --- salida -------------------------------------------------------
    "salida": "pegar",                   # pegar | portapapeles | escribir
    "sonido": True,
    "volumen_pitido": 0.12,
    "guardar_historial": True,
    "historial_maximo": 300,
    "guardar_audio": False,
    "debug_maximo": 40,
    # Loguea cada tecla que ve el programa. Es LA herramienta cuando el
    # dictado "no reacciona": si aca no aparece nada, el problema es el
    # permiso de Accesibilidad, no el hotkey.
    "debug_teclas": False,
}

# Frases que Whisper inventa cuando escucha musica o silencio.
ALUCINACIONES = [
    "subtitulos realizados por la comunidad de amara.org",
    "subtitulado por la comunidad de amara.org",
    "subtitulos por la comunidad de amara.org",
    "mas informacion en www.alimmenta.com",
    "gracias por ver el video",
    "gracias por ver el vídeo",
    "suscribete al canal",
    "no olvides suscribirte",
    "dale like y suscribete",
    "thanks for watching",
    "thank you for watching",
    "please subscribe",
    "subscribe to my channel",
    "amara.org",
    "www.mooji.org",
    "sous-titres realises par",
    "untertitel von",
    "transcription by castingwords",
    "muchas gracias por ver el video",
]

# Etiquetas de sonido: Whisper las escupe SOLAS cuando oye musica o ruido
# ("[Musica]", "(Aplausos)"). Van aparte porque son palabras normales del
# idioma: si se buscaran como substring, dictar "la musica esta muy alta"
# se perderia entero. Solo matan al segmento si son TODO el segmento.
ETIQUETAS_SONIDO = [
    "musica", "aplausos", "risas", "suspiro", "llanto", "silencio",
    "hasta la proxima",
]

COMANDOS_VOZ = [
    (r"\bpunto y aparte\b", ".\n\n"),
    (r"\bpunto y seguido\b", ". "),
    (r"\bnueva l[ií]nea\b", "\n"),
    (r"\bsalto de l[ií]nea\b", "\n"),
    (r"\bnuevo p[aá]rrafo\b", "\n\n"),
    (r"\bpunto y coma\b", "; "),
    (r"\bdos puntos\b", ": "),
    (r"\bsigno de interrogaci[oó]n\b", "?"),
    (r"\bsigno de exclamaci[oó]n\b", "!"),
    (r"\bpunto final\b", "."),
    (r"\bcoma\b", ", "),
    (r"\bpunto\b", ". "),
]


# ---------------------------------------------------------------- utilidades
def log(msg):
    linea = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(linea, flush=True)
    try:
        with open(ARCHIVO_LOG, "a", encoding="utf-8") as f:
            f.write(linea + "\n")
    except Exception:  # noqa: BLE001
        pass


def normalizar(texto):
    t = unicodedata.normalize("NFKD", texto.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9áéíóúñ. ]", "", t).strip(" .")


def cargar_config(ruta):
    cfg = dict(CONFIG_BASE)
    if os.path.exists(ruta):
        with open(ruta, "r", encoding="utf-8-sig") as f:
            cfg.update(json.load(f))
    else:
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
        log(f"Config nueva creada en {ruta}")
    return cfg


def cargar_diccionario():
    """diccionario.txt: una regla por linea -> 'como lo oye => como se escribe'."""
    reglas = []
    if not os.path.exists(DICCIONARIO):
        return reglas
    with open(DICCIONARIO, "r", encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea or linea.startswith("#") or "=>" not in linea:
                continue
            mal, bien = linea.split("=>", 1)
            mal, bien = mal.strip(), bien.strip()
            if mal:
                reglas.append((re.compile(rf"\b{re.escape(mal)}\b", re.IGNORECASE), bien))
    return reglas


# ------------------------------------------------------------ capa macOS
def permiso_accesibilidad(pedir=False):
    """True si el proceso puede leer el teclado global e inyectar teclas.

    Sin esto pynput NO tira error: simplemente nunca recibe una tecla, y el
    programa parece colgado. Por eso se chequea antes de enganchar nada.
    """
    try:
        from ApplicationServices import (
            AXIsProcessTrusted, AXIsProcessTrustedWithOptions,
            kAXTrustedCheckOptionPrompt,
        )
    except Exception:  # noqa: BLE001
        return True
    if pedir:
        try:
            return bool(AXIsProcessTrustedWithOptions({kAXTrustedCheckOptionPrompt: True}))
        except Exception:  # noqa: BLE001
            pass
    return bool(AXIsProcessTrusted())


def app_al_frente():
    """La app que tenia el foco cuando empezaste a dictar (para volver a ella)."""
    try:
        from AppKit import NSWorkspace
        return NSWorkspace.sharedWorkspace().frontmostApplication()
    except Exception:  # noqa: BLE001
        return None


def traer_al_frente(app):
    if app is None:
        return False
    try:
        from AppKit import NSWorkspace
        actual = NSWorkspace.sharedWorkspace().frontmostApplication()
        if actual and actual.processIdentifier() == app.processIdentifier():
            return True
        app.activateWithOptions_(1 << 1)   # NSApplicationActivateIgnoringOtherApps
        for _ in range(6):
            time.sleep(0.05)
            actual = NSWorkspace.sharedWorkspace().frontmostApplication()
            if actual and actual.processIdentifier() == app.processIdentifier():
                return True
    except Exception:  # noqa: BLE001
        pass
    return False


VK_V = 9          # tecla "v" en el teclado virtual de macOS
MASCARA_CMD = 1 << 20   # kCGEventFlagMaskCommand


def pegar_con_cmd_v():
    """Inyecta Cmd+V. Necesita el mismo permiso de Accesibilidad."""
    from Quartz import (
        CGEventCreateKeyboardEvent, CGEventPost, CGEventSetFlags, kCGHIDEventTap,
    )
    abajo = CGEventCreateKeyboardEvent(None, VK_V, True)
    arriba = CGEventCreateKeyboardEvent(None, VK_V, False)
    # Se fijan los flags a EXACTAMENTE Cmd: si el usuario todavia tiene el
    # dedo en Ctrl/Option, sin esto saldria Ctrl+Cmd+V y no pegaria nada.
    CGEventSetFlags(abajo, MASCARA_CMD)
    CGEventSetFlags(arriba, MASCARA_CMD)
    CGEventPost(kCGHIDEventTap, abajo)
    time.sleep(0.02)
    CGEventPost(kCGHIDEventTap, arriba)


def portapapeles_copiar(texto):
    from AppKit import NSPasteboard, NSPasteboardTypeString
    pb = NSPasteboard.generalPasteboard()
    pb.clearContents()
    pb.setString_forType_(texto, NSPasteboardTypeString)


def portapapeles_leer():
    try:
        from AppKit import NSPasteboard, NSPasteboardTypeString
        return NSPasteboard.generalPasteboard().stringForType_(NSPasteboardTypeString)
    except Exception:  # noqa: BLE001
        return None


def escribir_tecleando(texto):
    """Modo 'escribir': teclea el texto sin tocar el portapapeles."""
    from Quartz import CGEventCreateKeyboardEvent, CGEventKeyboardSetUnicodeString, CGEventPost, kCGHIDEventTap
    for trozo in [texto[i:i + 20] for i in range(0, len(texto), 20)]:
        ev = CGEventCreateKeyboardEvent(None, 0, True)
        CGEventKeyboardSetUnicodeString(ev, len(trozo), trozo)
        CGEventPost(kCGHIDEventTap, ev)
        time.sleep(0.006)


_TONOS = {}
VOLUMEN_PITIDO = 0.12


def _tono_wav(freq, dur_ms, volumen):
    """Arma un WAV en memoria: seno corto con fundido, para que no chasquee."""
    import math
    import struct

    sr = 22050
    n = int(sr * dur_ms / 1000)
    fundido = max(1, n // 6)
    marco = bytearray()
    for i in range(n):
        env = 1.0
        if i < fundido:
            env = i / fundido
        elif i > n - fundido:
            env = (n - i) / fundido
        v = int(32767 * volumen * env * math.sin(2 * math.pi * freq * i / sr))
        marco += struct.pack("<h", v)
    datos = bytes(marco)
    cab = (b"RIFF" + struct.pack("<I", 36 + len(datos)) + b"WAVEfmt " +
           struct.pack("<IHHIIHH", 16, 1, 1, sr, sr * 2, 2, 16) +
           b"data" + struct.pack("<I", len(datos)))
    return cab + datos


def beep(freq, dur):
    """Pitido por NSSound. El wav se genera una sola vez y queda cacheado."""
    if VOLUMEN_PITIDO <= 0:
        return
    clave = (freq, dur, VOLUMEN_PITIDO)
    try:
        if clave not in _TONOS:
            import tempfile
            from AppKit import NSSound

            carpeta = os.path.join(tempfile.gettempdir(), "whisper-flow-tonos")
            os.makedirs(carpeta, exist_ok=True)
            ruta = os.path.join(carpeta, f"{freq}-{dur}-{int(VOLUMEN_PITIDO * 100)}.wav")
            if not os.path.exists(ruta):
                with open(ruta, "wb") as f:
                    f.write(_tono_wav(freq, dur, VOLUMEN_PITIDO))
            _TONOS[clave] = NSSound.alloc().initWithContentsOfFile_byReference_(ruta, True)
        son = _TONOS[clave]
        if son is not None:
            son.stop()
            son.play()
    except Exception:  # noqa: BLE001
        pass


# ------------------------------------------------------- teclas (pynput)
#
# TRAMPA, el equivalente Mac de la que ya costo una sesion en Windows.
# Alla el problema eran los scan codes con el bit de tecla extendida
# (`variantes_scan`). Aca el problema es otro: con Option apretado, macOS
# cambia el CARACTER que entrega la tecla (Option+S = "ß", Option+C = "ç").
# Si el hotkey se compara por caracter, "ctrl+alt+s" no dispara NUNCA.
# Por eso todo se compara por VIRTUAL KEYCODE, que no depende ni del
# modificador apretado ni de la distribucion del teclado.
VK_MAC = {
    "a": 0, "s": 1, "d": 2, "f": 3, "h": 4, "g": 5, "z": 6, "x": 7, "c": 8,
    "v": 9, "b": 11, "q": 12, "w": 13, "e": 14, "r": 15, "y": 16, "t": 17,
    "1": 18, "2": 19, "3": 20, "4": 21, "6": 22, "5": 23, "=": 24, "9": 25,
    "7": 26, "-": 27, "8": 28, "0": 29, "]": 30, "o": 31, "u": 32, "[": 33,
    "i": 34, "p": 35, "l": 37, "j": 38, "'": 39, "k": 40, ";": 41, "\\": 42,
    ",": 43, "/": 44, "n": 45, "m": 46, ".": 47, "`": 50,
    "enter": 36, "return": 36, "tab": 48, "space": 49, "backspace": 51,
    "esc": 53, "escape": 53,
    "f1": 122, "f2": 120, "f3": 99, "f4": 118, "f5": 96, "f6": 97, "f7": 98,
    "f8": 100, "f9": 101, "f10": 109, "f11": 103, "f12": 111,
}

# Modificadores por lado. macOS distingue izquierda y derecha por keycode.
VK_MODIFICADORES = {
    "left ctrl": {59}, "right ctrl": {62}, "ctrl": {59, 62},
    "left alt": {58}, "right alt": {61}, "alt": {58, 61},
    "left option": {58}, "right option": {61}, "option": {58, 61},
    "left cmd": {55}, "right cmd": {54}, "cmd": {54, 55},
    "left command": {55}, "right command": {54}, "command": {54, 55},
    "left shift": {56}, "right shift": {60}, "shift": {56, 60},
    # compatibilidad con la config de Windows: la tecla Windows es Cmd
    "left windows": {55}, "right windows": {54}, "windows": {54, 55},
    "win": {54, 55}, "left win": {55}, "right win": {54},
}


def vk_de_evento(key):
    """Saca el keycode de un evento de pynput, venga como venga."""
    vk = getattr(key, "vk", None)
    if vk is not None:
        return vk
    valor = getattr(key, "value", None)
    return getattr(valor, "vk", None) if valor is not None else None


def grupos_de_hotkey(spec):
    """'ctrl+alt+s' -> [ {59,62}, {58,61}, {1} ]. Cada set es una tecla."""
    grupos = []
    for parte in [p.strip().lower() for p in str(spec).split("+") if p.strip()]:
        if parte in VK_MODIFICADORES:
            grupos.append(set(VK_MODIFICADORES[parte]))
        elif parte in VK_MAC:
            grupos.append({VK_MAC[parte]})
        else:
            log(f"AVISO: no reconozco la tecla '{parte}' del hotkey '{spec}'.")
    return grupos


# ------------------------------------------------------------ audio helpers
def pasa_altos_rapido(audio, corte=85.0, sr=SAMPLE_RATE):
    """Se come el retumbe y los bajos de la musica: resta la media movil."""
    import numpy as np

    ventana = max(3, int(sr / corte))
    if len(audio) <= ventana:
        return audio
    nucleo = np.ones(ventana, dtype="float32") / ventana
    grave = np.convolve(audio, nucleo, mode="same").astype("float32")
    return (audio - grave).astype("float32")


def buscar_loopback():
    """En Mac no existe 'Mezcla estereo': hace falta un dispositivo virtual."""
    import sounddevice as sd

    claves = ("blackhole", "loopback", "soundflower", "aggregate", "multi-output",
              "existential audio", "vb-cable")
    for i, d in enumerate(sd.query_devices()):
        if d["max_input_channels"] > 0 and any(k in d["name"].lower() for k in claves):
            return i, d["name"]
    return None, None


def es_repetitivo(texto):
    """'No, no, no, no, no.' — lo que escupe Whisper cuando solo hay ruido."""
    palabras = [p.strip(" ,.!?¿¡…\"'-").lower() for p in texto.split()]
    palabras = [p for p in palabras if p]
    if len(palabras) < 3:
        return False
    distintas = set(palabras)
    if len(distintas) == 1:
        return True
    return len(distintas) <= 2 and len(palabras) >= 5


def colapsar_repeticiones(texto, tope=15, tope_frase=5, dejar=1):
    """Corta los bucles del decodificador sin tocar el habla real.

    Los topes salen de medir los 300 dictados del historial de Windows, no de
    la intuicion: repitiendo de verdad una persona llega a 9; los bucles
    reales fueron x56, x108 y x111. Entre 9 y 56 hay hueco de sobra: el corte
    va en 15 para palabras sueltas y en 5 para frases.

    De un bucle NO se deja recuerdo: si muere al final del texto se tira
    entero; adentro de una frase se deja UNA copia para no partir la oracion.
    """
    palabras = texto.split()
    if len(palabras) <= dejar:
        return texto, 0

    podadas = 0
    for n in range(1, 7):
        tope_n = tope if n == 1 else tope_frase
        salida = []
        i = 0
        while i < len(palabras):
            if i + n > len(palabras):
                salida.extend(palabras[i:])
                break
            claves = [normalizar(p) for p in palabras[i:i + n]]
            if not any(claves):
                salida.extend(palabras[i:i + n])
                i += n
                continue
            veces, j = 1, i + n
            while j + n <= len(palabras) and [normalizar(p) for p in palabras[j:j + n]] == claves:
                veces += 1
                j += n
            if veces > tope_n:
                dejar_aqui = 0 if j >= len(palabras) else dejar
                salida.extend(palabras[i:i + n * dejar_aqui])
                podadas += veces - dejar_aqui
                i = j
            else:
                salida.extend(palabras[i:i + n])
                i += n
        palabras = salida
    return " ".join(palabras), podadas


def guardar_en_historial(texto, idioma, fuente, maximo):
    fila = {
        "fecha": time.strftime("%Y-%m-%d %H:%M:%S"),
        "idioma": idioma, "fuente": fuente, "texto": texto,
    }
    filas = leer_historial()
    filas.append(fila)
    filas = filas[-int(maximo):]
    with open(HISTORIAL, "w", encoding="utf-8") as f:
        for r in filas:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def leer_historial():
    filas = []
    if os.path.exists(HISTORIAL):
        with open(HISTORIAL, "r", encoding="utf-8-sig") as f:
            for linea in f:
                linea = linea.strip()
                if linea:
                    try:
                        filas.append(json.loads(linea))
                    except json.JSONDecodeError:
                        pass
    return filas


def podar_debug(carpeta, maximo):
    if maximo <= 0:
        return
    try:
        wavs = [os.path.join(carpeta, n) for n in os.listdir(carpeta) if n.endswith(".wav")]
        if len(wavs) <= maximo:
            return
        wavs.sort(key=os.path.getmtime)
        for viejo in wavs[:len(wavs) - maximo]:
            try:
                os.remove(viejo)
            except OSError:
                pass
    except Exception:  # noqa: BLE001
        pass


# ------------------------------------------------------------------ motores
#
# Todos devuelven lo mismo: [(inicio, fin, texto), ...] con tiempos en
# segundos, que es lo que `redactar()` necesita para abrir parrafos.
class MotorBase:
    nombre = "base"
    acepta_vocabulario = False

    def __init__(self, cfg):
        self.cfg = cfg

    def cargar(self):
        raise NotImplementedError

    def transcribir(self, audio, idioma):
        raise NotImplementedError


class MotorParakeet(MotorBase):
    """parakeet-tdt-0.6b-v3 sobre MLX: la GPU de la Mac.

    Es un transductor, no un decodificador autorregresivo como Whisper: no
    entra en bucles repitiendo una palabra ni inventa "Subtitulos por Amara".
    Trae puntuacion y mayusculas propias. A cambio no acepta hotwords, asi
    que `vocabulario` no lo toca -las palabras raras se arreglan igual en
    diccionario.txt-, y el idioma lo detecta solo (cubre 25, con el espanol
    entre los mejores: 3,4% WER en CoVoST segun la ficha de NVIDIA).
    """
    nombre = "parakeet"

    def cargar(self):
        from parakeet_mlx import from_pretrained
        self.modelo = from_pretrained(self.cfg.get(
            "modelo_parakeet", "mlx-community/parakeet-tdt-0.6b-v3"))
        self.preproc = getattr(self.modelo, "preprocessor_config", None)
        if self.preproc is None:
            raise RuntimeError("El modelo de Parakeet no expone preprocessor_config.")
        sr = getattr(self.preproc, "sample_rate", SAMPLE_RATE)
        if int(sr) != SAMPLE_RATE:
            raise RuntimeError(f"Parakeet espera {sr} Hz y grabamos a {SAMPLE_RATE}.")
        return self

    def transcribir(self, audio, idioma):  # noqa: ARG002
        import mlx.core as mx
        from parakeet_mlx.audio import get_logmel

        # float32 OBLIGATORIO, y no es un detalle de estilo.
        # get_logmel hace `mx.view(stft, original_dtype)` para separar parte
        # real e imaginaria del STFT. Con float32 (4 bytes) cada complejo de 8
        # bytes se ve como 2 numeros -> 257*2=514, que despues se recombinan en
        # los 257 bins que espera el banco de filtros (128,257). Con bfloat16
        # (2 bytes) se ve como 4 -> quedan 514 bins y el matmul explota con
        # "(128,257) must match (514,2946)". Costo un rato encontrarlo.
        mel = get_logmel(mx.array(audio, dtype=mx.float32), self.preproc)
        salidas = self.modelo.generate(mel)
        if not salidas:
            return []
        r = salidas[0]
        frases = getattr(r, "sentences", None)
        if frases:
            return [(float(s.start), float(s.end), s.text.strip())
                    for s in frases if s.text.strip()]
        texto = (getattr(r, "text", "") or "").strip()
        return [(0.0, len(audio) / SAMPLE_RATE, texto)] if texto else []


class MotorMLXWhisper(MotorBase):
    """Whisper sobre MLX: tambien GPU, y este si acepta `vocabulario`."""
    nombre = "mlx-whisper"
    acepta_vocabulario = True

    MODELOS = {
        "large-v3-turbo": "mlx-community/whisper-large-v3-turbo",
        "large-v3": "mlx-community/whisper-large-v3-mlx",
        "medium": "mlx-community/whisper-medium-mlx",
        "small": "mlx-community/whisper-small-mlx",
        "tiny": "mlx-community/whisper-tiny",
    }

    def cargar(self):
        import mlx_whisper
        import numpy as np

        self.mlx_whisper = mlx_whisper
        pedido = self.cfg.get("modelo", "large-v3-turbo")
        self.repo = self.MODELOS.get(pedido, pedido)
        # El initial_prompt no es una lista de hotwords: Whisper IMITA SU
        # ESTILO. Con una lista pelada de palabras sin tildes ni puntos, la
        # transcripcion sale sin tildes ni puntos. Medido el 18/08/2026 sobre
        # el mismo audio, cambiando solo el prompt:
        #   lista  -> "como viene ... Fijate ... Avisame que te parece"
        #   frase  -> "cómo viene ... Fíjate ... Avísame qué te parece"
        # La jerga en ingles queda igual de bien en los dos casos. Por eso
        # `prompt_inicial` (una frase escrita como se quiere que escriba) manda
        # sobre `vocabulario`, que queda para faster-whisper y por
        # compatibilidad con la config original de Windows.
        self.prompt = (self.cfg.get("prompt_inicial") or "").strip() or None
        if not self.prompt:
            self.prompt = ", ".join(self.cfg.get("vocabulario") or []) or None
        # calentar: la primera pasada compila los kernels de Metal
        self.mlx_whisper.transcribe(np.zeros(SAMPLE_RATE // 2, dtype="float32"),
                                    path_or_hf_repo=self.repo, language="es")
        return self

    def transcribir(self, audio, idioma):
        r = self.mlx_whisper.transcribe(
            audio,
            path_or_hf_repo=self.repo,
            language=None if idioma in (None, "auto") else idioma,
            temperature=(0.0, 0.2, 0.4),
            condition_on_previous_text=False,
            compression_ratio_threshold=2.4,
            logprob_threshold=float(self.cfg.get("umbral_confianza", -1.1)),
            no_speech_threshold=float(self.cfg.get("umbral_no_habla", 0.7)),
            initial_prompt=self.prompt,
        )
        salida = []
        for s in r.get("segments", []):
            texto = (s.get("text") or "").strip()
            if not texto:
                continue
            if s.get("no_speech_prob", 0) > float(self.cfg.get("umbral_no_habla", 0.7)):
                continue
            if s.get("avg_logprob", 0) < float(self.cfg.get("umbral_confianza", -1.1)):
                continue
            salida.append((float(s.get("start", 0)), float(s.get("end", 0)), texto))
        return salida


class MotorFasterWhisper(MotorBase):
    """El motor original de Windows. En Mac corre en CPU: queda de reserva."""
    nombre = "faster-whisper"
    acepta_vocabulario = True

    def cargar(self):
        from faster_whisper import WhisperModel
        self.modelo = WhisperModel(self.cfg.get("modelo", "large-v3-turbo"),
                                   device="cpu", compute_type="int8")
        self.hotwords = ", ".join(self.cfg.get("vocabulario") or []) or None
        return self

    def transcribir(self, audio, idioma):
        vad = {
            "threshold": float(self.cfg.get("vad_umbral", 0.55)),
            "min_speech_duration_ms": 200,
            "min_silence_duration_ms": 350,
            "speech_pad_ms": 200,
        }
        segs, _info = self.modelo.transcribe(
            audio,
            language=None if idioma in (None, "auto") else idioma,
            beam_size=1,
            temperature=[0.0, 0.2, 0.4],
            vad_filter=bool(self.cfg.get("solo_voz", True)),
            vad_parameters=vad,
            condition_on_previous_text=False,
            repetition_penalty=float(self.cfg.get("penalizacion_repeticion", 1.1)),
            no_speech_threshold=float(self.cfg.get("umbral_no_habla", 0.7)),
            log_prob_threshold=float(self.cfg.get("umbral_confianza", -1.1)),
            compression_ratio_threshold=2.4,
            hotwords=self.hotwords,
        )
        salida = []
        for s in segs:
            texto = s.text.strip()
            if not texto:
                continue
            if getattr(s, "no_speech_prob", 0) > float(self.cfg.get("umbral_no_habla", 0.7)):
                continue
            if getattr(s, "avg_logprob", 0) < float(self.cfg.get("umbral_confianza", -1.1)):
                continue
            salida.append((s.start, s.end, texto))
        return salida


MOTORES = {m.nombre: m for m in (MotorParakeet, MotorMLXWhisper, MotorFasterWhisper)}
ORDEN_AUTO = ["parakeet", "mlx-whisper", "faster-whisper"]


# ------------------------------------------------------------------- motor
class WhisperFlow:
    def __init__(self, cfg):
        self.cfg = cfg
        self.reglas = cargar_diccionario()
        self.grabando = False
        self.fuente = "microfono"
        self.bloques = []
        self.stream = None
        self.cola = queue.Queue()
        self.inicio = 0.0
        self.lock = threading.Lock()
        self.motor = None
        self.ultimo_texto = ""
        self.ultimo_rms = 0.0
        self.dev_sistema = None
        self.modo = "hold"
        self.combo = False
        self.pegando = False
        self.modelo_listo = threading.Event()
        self.error_carga = None
        self.vk_hotkey = set()
        self.app_destino = None
        import collections

        pre = float(cfg.get("preescucha", 0.35))
        self.anillo = collections.deque(maxlen=max(1, int(pre * SAMPLE_RATE / BLOQUE)))
        self.stream_continuo = None
        self.usando_continuo = False

    # -- modelo -----------------------------------------------------------
    def cargar_modelo(self):
        pedido = self.cfg.get("motor", "auto")
        candidatos = ORDEN_AUTO if pedido == "auto" else [pedido]
        ultimo_error = None
        for nombre in candidatos:
            clase = MOTORES.get(nombre)
            if clase is None:
                log(f"Motor desconocido: {nombre}")
                continue
            try:
                etiqueta = (self.cfg.get("modelo_parakeet") if nombre == "parakeet"
                            else self.cfg.get("modelo"))
                log(f"Cargando motor '{nombre}' ({etiqueta})...")
                t0 = time.time()
                self.motor = clase(self.cfg).cargar()
                log(f"Modelo listo en {time.time() - t0:.1f}s ({nombre}).")
                if self.cfg.get("vocabulario") and not clase.acepta_vocabulario:
                    log("AVISO: este motor no usa 'vocabulario'. Las palabras "
                        "propias se corrigen en diccionario.txt.")
                return
            except Exception as e:  # noqa: BLE001
                ultimo_error = e
                log(f"No se pudo usar {nombre}: {str(e).splitlines()[0][:140]}")
        raise SystemExit(f"ERROR: no se pudo cargar ningun motor. {ultimo_error}")

    # -- grabacion --------------------------------------------------------
    def _callback(self, indata, frames, time_info, status):  # noqa: ARG002
        self.bloques.append(indata.copy())

    def _callback_continuo(self, indata, frames, time_info, status):  # noqa: ARG002
        dato = indata.copy()
        if self.grabando and self.fuente == "microfono":
            self.bloques.append(dato)
        else:
            self.anillo.append(dato)

    def abrir_microfono_continuo(self):
        """Microfono abierto siempre: apretar el hotkey no espera nada, y de
        paso se guardan los milisegundos ANTERIORES para no comerse la
        primera silaba. Abrirlo al vuelo mete un chasquido y Whisper alucina
        con eso."""
        if not self.cfg.get("microfono_siempre_abierto", True):
            return False
        import sounddevice as sd

        try:
            self.stream_continuo = sd.InputStream(
                samplerate=SAMPLE_RATE, channels=1, dtype="float32",
                device=self.cfg.get("microfono"), blocksize=BLOQUE,
                callback=self._callback_continuo,
            )
            self.stream_continuo.start()
            pre = self.anillo.maxlen * BLOQUE / SAMPLE_RATE
            log(f"Microfono abierto y escuchando ({pre * 1000:.0f} ms de preescucha).")
            return True
        except Exception as e:  # noqa: BLE001
            log(f"No pude dejar el microfono abierto ({e}). Se abrira al dictar.")
            self.stream_continuo = None
            return False

    def _dispositivo_sistema(self):
        if self.dev_sistema is not None:
            return self.dev_sistema
        conf = self.cfg.get("microfono_sistema", "auto")
        if conf != "auto" and conf is not None:
            self.dev_sistema = conf
            return conf
        idx, nombre = buscar_loopback()
        if idx is None:
            log("Para capturar el audio de la Mac hace falta un dispositivo "
                "virtual (BlackHole). No encontre ninguno.")
            return None
        log(f"Audio del sistema: [{idx}] {nombre}")
        self.dev_sistema = idx
        return idx

    def empezar(self, fuente="microfono", modo="hold"):
        with self.lock:
            if self.grabando:
                return
            continuo_sano = self.stream_continuo is not None
            if continuo_sano:
                try:
                    continuo_sano = bool(self.stream_continuo.active)
                except Exception:  # noqa: BLE001
                    continuo_sano = False
                if not continuo_sano:
                    log("El microfono permanente se cayo; lo abro al vuelo.")
                    self.stream_continuo = None

            if fuente == "microfono" and continuo_sano:
                self.bloques = list(self.anillo)
                self.usando_continuo = True
            else:
                import sounddevice as sd

                if fuente == "sistema":
                    dev = self._dispositivo_sistema()
                    if dev is None:
                        return
                else:
                    dev = self.cfg.get("microfono")
                self.bloques = []
                try:
                    self.stream = sd.InputStream(
                        samplerate=SAMPLE_RATE, channels=1, dtype="float32",
                        device=dev, callback=self._callback,
                    )
                    self.stream.start()
                except Exception as e:  # noqa: BLE001
                    log(f"ERROR abriendo la entrada de audio: {e}")
                    return
                self.usando_continuo = False

            self.fuente = fuente
            self.modo = modo
            self.combo = False
            self.inicio = time.time()
            self.app_destino = app_al_frente()
            self.grabando = True

        if not self.cfg.get("sonido", True):
            return

        def avisar():
            if self.grabando and not self.combo:
                beep(880 if fuente == "microfono" else 1046, 70)
                # La marca [largo] no es cosmetica: el guardian la lee para
                # saber que un dictado de 20 min es legitimo y no un cuelgue.
                marca = " [largo]" if modo == "toggle" else ""
                log(("Grabando el audio de la Mac..." if fuente == "sistema"
                     else "Grabando... (habla)") + marca)

        espera = float(self.cfg.get("retraso_pitido", 0))
        if modo != "hold" or espera <= 0:
            avisar()
        else:
            threading.Timer(espera, avisar).start()

    def _soltar_stream(self):
        if self.usando_continuo:
            self.usando_continuo = False
            return
        try:
            self.stream.stop()
            self.stream.close()
        except Exception:  # noqa: BLE001
            pass
        self.stream = None

    def cancelar(self, motivo=""):
        with self.lock:
            if not self.grabando:
                return
            self.grabando = False
            self._soltar_stream()
            self.bloques = []
        if motivo:
            log(motivo)
        elif self.cfg.get("debug_teclas", False):
            log("    (grabacion cancelada)")

    def parar(self):
        with self.lock:
            if not self.grabando:
                return None
            self.grabando = False
            self._soltar_stream()
            dur = time.time() - self.inicio
            bloques, self.bloques = self.bloques, []
        if self.cfg.get("sonido", True):
            beep(620, 60)
        if not bloques:
            log("No se capturo audio.")
            return None
        if dur < float(self.cfg.get("duracion_minima", 0.3)):
            log(f"Muy corto ({dur:.2f}s), lo ignoro.")
            return None

        import numpy as np

        audio = np.concatenate(bloques, axis=0).flatten().astype("float32")
        tope = int(float(self.cfg.get("duracion_maxima", 1800)) * SAMPLE_RATE)
        if len(audio) > tope:
            audio = audio[:tope]
            log("Audio recortado al maximo configurado.")

        pico = float(np.abs(audio).max()) if len(audio) else 0.0
        rms = float(np.sqrt(np.mean(audio ** 2))) if len(audio) else 0.0
        self.ultimo_rms = rms
        log(f"Nivel del microfono: pico {pico:.4f} | rms {rms:.4f}")

        if self.cfg.get("guardar_audio"):
            try:
                import wave

                carpeta = os.path.join(BASE_DIR, "debug")
                os.makedirs(carpeta, exist_ok=True)
                ruta = os.path.join(carpeta, time.strftime("%Y%m%d-%H%M%S") + ".wav")
                with wave.open(ruta, "wb") as w:
                    w.setnchannels(1)
                    w.setsampwidth(2)
                    w.setframerate(SAMPLE_RATE)
                    w.writeframes((np.clip(audio, -1, 1) * 32767).astype("int16").tobytes())
                log(f"Audio crudo guardado: {ruta}")
                podar_debug(carpeta, int(self.cfg.get("debug_maximo", 40)))
            except Exception as e:  # noqa: BLE001
                log(f"No pude guardar el audio: {e}")

        if pico < float(self.cfg.get("umbral_silencio", 0.006)):
            log(f"Solo silencio (pico {pico:.4f}). No transcribo.")
            return None

        if self.cfg.get("filtro_pasa_altos", True):
            audio = pasa_altos_rapido(audio)
        pico = float(np.abs(audio).max())
        if 0 < pico < 0.5:
            audio = (audio * (0.5 / pico)).astype("float32")

        log(f"Capturados {len(audio) / SAMPLE_RATE:.1f}s. Transcribiendo...")
        return audio

    # -- transcripcion ----------------------------------------------------
    def transcribir(self, audio):
        t0 = time.time()
        idioma = self.cfg.get("idioma", "es")
        crudos = self.motor.transcribir(audio, idioma)

        limpios = []
        for inicio, fin, texto in crudos:
            if self.cfg.get("filtro_alucinaciones", True):
                plano = normalizar(texto)
                if any(a in plano for a in ALUCINACIONES) or len(plano) < 2:
                    log(f"Descarto ruido/alucinacion: {texto[:50]}")
                    continue
                if plano in ETIQUETAS_SONIDO:
                    log(f"Descarto etiqueta de sonido: {texto[:50]}")
                    continue
            limpios.append((inicio, fin, texto))
        modelo_seg = time.time() - t0

        texto = self.redactar(limpios)
        # La repeticion sola no alcanza para descartar: alguien puede decir
        # "hola hola hola" de verdad. Solo se tira si ADEMAS el audio venia
        # flojo, que es cuando el modelo inventa.
        if self.cfg.get("filtro_alucinaciones", True) and es_repetitivo(texto):
            if self.ultimo_rms < float(self.cfg.get("rms_voz_real", 0.02)):
                log(f"Descarto por repeticion con audio flojo (ruido): {texto[:60]}")
                texto = ""
            else:
                log("Repetitivo pero el audio es voz clara: lo dejo pasar.")

        # RTF = segundos de computo por segundo de audio. Debajo de ~5s no
        # dice nada (manda el costo fijo de arranque).
        dur = max(len(audio) / SAMPLE_RATE, 0.01)
        rtf = modelo_seg / dur
        aviso = "  <-- la maquina estaba ocupada" if dur >= 5 and rtf > 0.10 else ""
        log(f"[{self.motor.nombre} {idioma}] {modelo_seg:.2f}s RTF {rtf:.3f}{aviso} "
            f"-> {texto[:90]}{'...' if len(texto) > 90 else ''}")
        return texto, idioma

    # -- redaccion profesional -------------------------------------------
    def redactar(self, segmentos):
        if not segmentos:
            return ""
        pausa = float(self.cfg.get("pausa_parrafo", 1.6))
        partes = []
        anterior_fin = None
        for inicio, fin, texto in segmentos:
            if anterior_fin is not None and (inicio - anterior_fin) >= pausa:
                partes.append("\n\n")
            elif partes:
                partes.append(" ")
            partes.append(texto)
            anterior_fin = fin
        t = "".join(partes)

        if self.cfg.get("filtro_alucinaciones", True):
            t, podadas = colapsar_repeticiones(
                t,
                tope=int(self.cfg.get("repeticiones_tope", 15)),
                tope_frase=int(self.cfg.get("repeticiones_tope_frase", 5)),
                dejar=int(self.cfg.get("repeticiones_dejar", 1)),
            )
            if podadas:
                log(f"El modelo se trabo repitiendo: pode {podadas} repeticiones.")

        if self.cfg.get("comandos_hablados"):
            for patron, reemplazo in COMANDOS_VOZ:
                t = re.sub(patron, reemplazo, t, flags=re.IGNORECASE)

        if self.cfg.get("quitar_muletillas", True):
            muletillas = self.cfg.get("muletillas") or []
            if muletillas:
                alternativas = "|".join(re.escape(m) for m in muletillas)
                t = re.sub(rf"(?<![\w]) ?\b({alternativas})\b[,.]?", "", t, flags=re.IGNORECASE)

        for patron, bien in self.reglas:
            t = patron.sub(bien, t)

        t = re.sub(r"[ \t]+", " ", t)
        t = re.sub(r" +([,.;:!?])", r"\1", t)
        t = re.sub(r"([,.;:!?])(?=[^\s\d,.;:!?])", r"\1 ", t)
        t = re.sub(r"([¿¡]) +", r"\1", t)
        t = re.sub(r" *\n *", "\n", t)
        t = re.sub(r"\n{3,}", "\n\n", t)
        t = t.strip()
        t = re.sub(r"[,;:]+$", "", t).strip()

        if self.cfg.get("mayuscula_inicial", True) and t:
            def subir(m):
                return m.group(1) + m.group(2).upper()

            t = re.sub(r"([.!?¿¡]\s+|\n+)([a-záéíóúñ])", subir, t)
            t = t[0].upper() + t[1:]

        if self.cfg.get("punto_final_automatico", True) and t and t[-1] not in ".!?:…\"')":
            t += "."
        return t

    # -- salida -----------------------------------------------------------
    def entregar(self, texto):
        if not texto:
            log("Nada que escribir.")
            return
        self.ultimo_texto = texto
        modo = self.cfg.get("salida", "pegar")

        if modo == "escribir":
            self.pegando = True
            try:
                escribir_tecleando(texto)
            finally:
                self.pegando = False
            log("Tecleado.")
            return

        anterior = portapapeles_leer()
        portapapeles_copiar(texto)

        if modo == "portapapeles":
            log("Copiado al portapapeles (Cmd+V donde quieras).")
            return

        # Si algo robo el foco mientras dictabas, volvemos a tu app. Si no se
        # puede, NO pegamos en la ventana equivocada: queda en el portapapeles.
        destino = self.app_destino
        if destino is not None:
            actual = app_al_frente()
            distinta = (actual is None or
                        actual.processIdentifier() != destino.processIdentifier())
            if distinta and not traer_al_frente(destino):
                log("El foco cambio y no pude volver. Lo dejo en el portapapeles "
                    "(Cmd+V, o el atajo del historial).")
                beep(520, 90)
                return

        self.pegando = True
        try:
            time.sleep(0.07)
            pegar_con_cmd_v()
        except Exception as e:  # noqa: BLE001
            log(f"No pude pegar ({e}). Queda en el portapapeles.")
        finally:
            time.sleep(0.12)
            self.pegando = False
        log("Pegado.")

        def restaurar():
            time.sleep(1.5)
            if anterior is not None:
                try:
                    if portapapeles_leer() == texto:
                        portapapeles_copiar(anterior)
                except Exception:  # noqa: BLE001
                    pass

        threading.Thread(target=restaurar, daemon=True).start()

    # -- ciclo ------------------------------------------------------------
    def procesar(self):
        fuente = self.fuente
        audio = self.parar()
        if audio is None:
            return
        try:
            texto, idioma = self.transcribir(audio)
            if not texto:
                log("Solo ruido o musica: no salio texto.")
                return
            if self.cfg.get("guardar_historial", True):
                guardar_en_historial(texto, idioma, fuente,
                                     self.cfg.get("historial_maximo", 300))
            self.entregar(texto)
        except Exception as e:  # noqa: BLE001
            log(f"ERROR transcribiendo: {e}")

    def trabajador(self):
        """El hilo que transcribe. Carga el modelo EL MISMO, a proposito.

        TRAMPA CARA: MLX ata sus streams al hilo que los crea. Si el modelo se
        carga en el hilo principal y se transcribe en este, el arranque se ve
        perfecto -"Modelo listo", atajos listados, todo verde- y recien al
        PRIMER dictado explota con:

            ERROR transcribiendo: There is no Stream(cpu, 1) in current thread

        Cargando aca, todo el trabajo de MLX (pesos, mel e inferencia) vive en
        un unico hilo y el problema no existe. No mover esto al hilo principal.
        """
        try:
            self.cargar_modelo()
        except BaseException as e:  # noqa: BLE001
            self.error_carga = e
        finally:
            self.modelo_listo.set()
        if self.error_carga is not None:
            return
        while True:
            self.cola.get()
            try:
                self.procesar()
            finally:
                self.cola.task_done()

    def abrir_panel(self):
        subprocess.Popen([sys.executable, os.path.abspath(__file__), "--panel"])

    def repetir_ultimo(self):
        filas = leer_historial()
        texto = self.ultimo_texto or (filas[-1]["texto"] if filas else "")
        if not texto:
            log("El historial esta vacio.")
            return
        portapapeles_copiar(texto)
        beep(1200, 50)
        log("Ultimo dictado copiado de nuevo al portapapeles.")

    # -- el unico vigilante del teclado -----------------------------------
    def correr(self):
        from pynput import keyboard as kb

        if not permiso_accesibilidad(pedir=True):
            log("=" * 62)
            log("  FALTA EL PERMISO DE ACCESIBILIDAD.")
            log("  macOS no deja leer el teclado global sin el, y no se puede")
            log("  conceder por consola: lo tenes que tildar vos, una sola vez.")
            log("")
            log("  Ajustes del Sistema > Privacidad y seguridad > Accesibilidad")
            log("  y prende el interruptor de 'Whisper Flow'. Si no aparece en")
            log("  la lista, tocá '+' y elegí:")
            log("      ~/Applications/Whisper Flow.app")
            log("")
            log("  Sin esto el programa arranca, transcribe si le das un wav,")
            log("  y NO reacciona a las teclas. Es el sintoma tipico.")
            log("=" * 62)

        # el trabajador carga el modelo (ver la nota en trabajador()) y avisa
        threading.Thread(target=self.trabajador, daemon=True).start()
        self.modelo_listo.wait()
        if self.error_carga is not None:
            raise SystemExit(f"ERROR: no se pudo cargar ningun motor. {self.error_carga}")
        self.abrir_microfono_continuo()

        cfg = self.cfg
        grupos = grupos_de_hotkey(cfg["hotkey"])
        if not grupos:
            raise SystemExit(f"ERROR: hotkey invalido: {cfg['hotkey']!r}")
        self.vk_hotkey = set().union(*grupos)
        log(f"  hotkey '{cfg['hotkey']}' -> keycodes {sorted(self.vk_hotkey)}")

        discretos = []
        for clave, accion in (("hotkey_toggle", lambda: self.alternar("microfono")),
                              ("hotkey_sistema", lambda: self.alternar("sistema")),
                              ("hotkey_panel", self._con_cancelar(self.abrir_panel)),
                              ("hotkey_repetir", self._con_cancelar(self.repetir_ultimo))):
            spec = cfg.get(clave)
            if not spec:
                continue
            g = grupos_de_hotkey(spec)
            if g:
                discretos.append({"nombre": clave, "grupos": g, "fn": accion,
                                  "armado": True,
                                  "vks": set().union(*g)})

        apretadas = set()

        def combo_completo(gs):
            return all(apretadas & g for g in gs)

        def cerrar_hold():
            if self.combo:
                self.cancelar()      # era un atajo del teclado: ni pio
                return
            if time.time() - self.inicio < float(cfg.get("duracion_minima", 0.3)):
                self.cancelar()      # toque suelto, no dictado
                return
            self.cola.put(1)

        trazar = bool(cfg.get("debug_teclas", False))

        def al_bajar(key):
            if self.pegando:
                return
            vk = vk_de_evento(key)
            if vk is None:
                return
            apretadas.add(vk)
            if trazar:
                log(f"    tecla DOWN {vk} | apretadas={sorted(apretadas)} "
                    f"| grabando={self.grabando} combo={self.combo}")

            # atajos discretos (dictado largo, sistema, panel, recopiar)
            for d in discretos:
                if combo_completo(d["grupos"]):
                    if d["armado"]:
                        d["armado"] = False
                        try:
                            d["fn"]()
                        except Exception as e:  # noqa: BLE001
                            log(f"ERROR en {d['nombre']}: {e}")
                    return

            if not self.grabando:
                # `vk in self.vk_hotkey` no sobra: sin eso, si el combo ya
                # estaba apretado y se cancelo por tocar una tercera tecla,
                # la CUARTA tecla volvia a arrancar una grabacion sola. Se
                # ve en la traza como un "Grabando" que nadie pidio. Solo
                # arranca la tecla que cierra el combo, no una cualquiera.
                if vk in self.vk_hotkey and combo_completo(grupos):
                    self.empezar(modo="hold")
            elif self.modo == "hold" and vk not in self.vk_hotkey:
                # se apreto una tercera tecla: era un atajo tuyo, no dictado
                self.combo = True

        def al_subir(key):
            if self.pegando:
                return
            vk = vk_de_evento(key)
            if vk is None:
                return
            apretadas.discard(vk)
            if trazar:
                log(f"    tecla UP   {vk} | apretadas={sorted(apretadas)} "
                    f"| grabando={self.grabando} combo={self.combo}")
            for d in discretos:
                if not d["armado"] and vk in d["vks"]:
                    d["armado"] = True
            if self.grabando and self.modo == "hold" and vk in self.vk_hotkey:
                cerrar_hold()

        print()
        log("=" * 62)
        log(f"  WHISPER FLOW LOCAL (macOS) — motor: {self.motor.nombre}")
        log(f"  MANTENER [{cfg['hotkey'].upper()}]      dictar y soltar")
        for clave, que in (("hotkey_toggle", "dictado largo on/off"),
                           ("hotkey_sistema", "transcribir lo que suena en la Mac"),
                           ("hotkey_panel", "abrir el portapapeles (historial)"),
                           ("hotkey_repetir", "recopiar lo ultimo")):
            if cfg.get(clave):
                log(f"  [{cfg[clave].upper()}]    {que}")
        log("  Ctrl+C aca para salir.")
        log("=" * 62)
        print()

        with kb.Listener(on_press=al_bajar, on_release=al_subir) as escucha:
            escucha.join()

    def _con_cancelar(self, fn):
        def envuelta():
            if self.grabando and self.modo == "hold":
                self.cancelar()
            fn()
        return envuelta

    def alternar(self, fuente="microfono"):
        # el toggle empieza con Ctrl, asi que puede haber una grabacion "hold"
        # recien nacida: se descarta antes de arrancar la de verdad.
        if self.grabando and self.modo == "hold":
            self.cancelar()
            self.empezar(fuente, modo="toggle")
            return
        if self.grabando:
            self.cola.put(1)
        else:
            self.empezar(fuente, modo="toggle")


# ------------------------------------------------------- panel portapapeles
def abrir_panel():
    import tkinter as tk
    from tkinter import ttk

    filas = list(reversed(leer_historial()))

    root = tk.Tk()
    root.title("Whisper Flow — Portapapeles")
    root.geometry("560x620")
    root.attributes("-topmost", True)
    root.configure(bg="#16151a")
    fuente = "SF Pro Text"

    tk.Label(root, text="Click = copiar   ·   Doble click = copiar y cerrar   ·   Esc = cerrar",
             bg="#16151a", fg="#8b8798", font=(fuente, 11), pady=8).pack(fill="x")
    estado = tk.Label(root, text=f"{len(filas)} dictados guardados", bg="#16151a",
                      fg="#c9c5d4", font=(fuente, 11, "bold"))
    estado.pack(fill="x", pady=(0, 6))

    cont = tk.Frame(root, bg="#16151a")
    cont.pack(fill="both", expand=True, padx=10, pady=(0, 10))
    canvas = tk.Canvas(cont, bg="#16151a", highlightthickness=0)
    scroll = ttk.Scrollbar(cont, orient="vertical", command=canvas.yview)
    interior = tk.Frame(canvas, bg="#16151a")
    interior.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=interior, anchor="nw", width=515)
    canvas.configure(yscrollcommand=scroll.set)
    canvas.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")
    canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-e.delta), "units"))

    def copiar(texto, cerrar=False):
        root.clipboard_clear()
        root.clipboard_append(texto)
        root.update()
        estado.config(text="Copiado ✓")
        if cerrar:
            root.after(150, root.destroy)

    if not filas:
        tk.Label(interior, text="Todavia no dictaste nada.", bg="#16151a",
                 fg="#6f6b7d", font=(fuente, 12)).pack(pady=20)

    for fila in filas[:80]:
        tarjeta = tk.Frame(interior, bg="#211f28", padx=12, pady=10)
        tarjeta.pack(fill="x", pady=4)
        meta = tk.Label(
            tarjeta,
            text=f"{fila.get('fecha', '')}   ·   {fila.get('idioma', '')}   ·   {fila.get('fuente', '')}",
            bg="#211f28", fg="#7f7b8f", font=(fuente, 10), anchor="w")
        meta.pack(fill="x")
        cuerpo = tk.Label(tarjeta, text=fila.get("texto", ""), bg="#211f28",
                          fg="#eae7f2", font=(fuente, 12), anchor="w",
                          justify="left", wraplength=470)
        cuerpo.pack(fill="x", pady=(4, 0))
        for w in (tarjeta, meta, cuerpo):
            w.bind("<Button-1>", lambda _e, t=fila.get("texto", ""): copiar(t))
            w.bind("<Double-Button-1>", lambda _e, t=fila.get("texto", ""): copiar(t, True))
            w.configure(cursor="pointinghand")

    root.bind("<Escape>", lambda _e: root.destroy())
    root.mainloop()


# ------------------------------------------------------------------ modos
def listar_dispositivos():
    import sounddevice as sd

    print("\n--- ENTRADAS DE AUDIO ---")
    for i, d in enumerate(sd.query_devices()):
        if d["max_input_channels"] > 0:
            print(f"{i:3d}  {d['name']}  (canales: {d['max_input_channels']})")
    print(f"\nPor defecto: {sd.default.device}")
    idx, nombre = buscar_loopback()
    if idx is not None:
        print(f"Audio del sistema detectado: {idx} — {nombre}")
    else:
        print("\nSin dispositivo de loopback: para transcribir lo que suena en\n"
              "la Mac hace falta instalar BlackHole (existential.audio/blackhole).")


def probar(cfg, segundos=5):
    import numpy as np
    import sounddevice as sd

    wf = WhisperFlow(cfg)
    wf.cargar_modelo()
    log(f"Grabando {segundos}s de prueba... HABLA AHORA.")
    beep(880, 70)
    audio = sd.rec(int(segundos * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1,
                   dtype="float32", device=cfg.get("microfono"))
    sd.wait()
    beep(620, 60)
    audio = audio.flatten().astype("float32")
    pico = float(np.abs(audio).max())
    log(f"Nivel de senal (pico): {pico:.4f}")
    if pico < float(cfg.get("umbral_silencio", 0.006)):
        log("El microfono no esta entrando. Revisa Ajustes > Privacidad > Microfono.")
    wf.ultimo_rms = float(np.sqrt(np.mean(audio ** 2)))
    if cfg.get("filtro_pasa_altos", True):
        audio = pasa_altos_rapido(audio)
    texto, idioma = wf.transcribir(audio)
    print(f"\n----- TEXTO ({idioma}) -----")
    print(texto or "(vacio)")
    print("----------------------------")


def banco(cfg, ruta_wav):
    """Mide los motores disponibles sobre un wav, en esta maquina."""
    import numpy as np
    import soundfile as sf

    audio, sr = sf.read(ruta_wav, dtype="float32")
    if audio.ndim > 1:
        audio = audio.mean(axis=1)
    if sr != SAMPLE_RATE:
        raise SystemExit(f"El wav tiene que ser de {SAMPLE_RATE} Hz (este es {sr}).")
    audio = audio.astype("float32")
    dur = len(audio) / SAMPLE_RATE
    print(f"\nAudio: {ruta_wav} | {dur:.2f}s\n")

    filas = []
    for nombre in ORDEN_AUTO:
        print(f"--- {nombre} " + "-" * (52 - len(nombre)))
        try:
            c = dict(cfg)
            c["motor"] = nombre
            wf = WhisperFlow(c)
            t0 = time.time()
            wf.motor = MOTORES[nombre](c).cargar()
            carga = time.time() - t0
            tiempos = []
            texto = ""
            for i in range(3):
                t0 = time.time()
                texto, _ = wf.transcribir(audio)
                tiempos.append(time.time() - t0)
            estables = tiempos[1:]
            medio = sum(estables) / len(estables)
            filas.append((nombre, carga, medio, medio / dur, texto))
            print(f"  carga {carga:.1f}s | estable {medio:.2f}s | RTF {medio / dur:.4f}"
                  f" | {dur / medio:.0f}x tiempo real")
        except Exception as e:  # noqa: BLE001
            print(f"  FALLO: {type(e).__name__}: {str(e)[:160]}")
        print()

    print("=" * 66)
    print(f"{'MOTOR':<20}{'CARGA':>9}{'SEG':>9}{'RTF':>9}{'x TIEMPO REAL':>16}")
    print("=" * 66)
    for nombre, carga, medio, rtf, _t in sorted(filas, key=lambda f: f[2]):
        print(f"{nombre:<20}{carga:>8.1f}s{medio:>8.2f}s{rtf:>9.4f}{dur / medio:>14.0f}x")
    print("=" * 66)
    for nombre, _c, _m, _r, texto in filas:
        print(f"\n[{nombre}]\n{texto}")


def main():
    ap = argparse.ArgumentParser(description="Whisper Flow local (macOS)")
    ap.add_argument("--config", default=CONFIG_DEFAULT)
    ap.add_argument("--probar", action="store_true", help="graba 5s y transcribe")
    ap.add_argument("--panel", action="store_true", help="abre el portapapeles/historial")
    ap.add_argument("--dispositivos", action="store_true", help="lista entradas de audio")
    ap.add_argument("--permisos", action="store_true", help="revisa el permiso de Accesibilidad")
    ap.add_argument("--banco", metavar="WAV", help="mide los motores sobre un wav de 16 kHz")
    ap.add_argument("--motor", help="pisa el motor de la config")
    ap.add_argument("--modelo", help="pisa el modelo de la config")
    ap.add_argument("--idioma", help="pisa el idioma de la config")
    args = ap.parse_args()

    if args.panel:
        abrir_panel()
        return
    if args.dispositivos:
        listar_dispositivos()
        return
    if args.permisos:
        ok = permiso_accesibilidad(pedir=True)
        print(f"Permiso de Accesibilidad: {'CONCEDIDO' if ok else 'FALTA'}")
        if not ok:
            print("Ajustes del Sistema > Privacidad y seguridad > Accesibilidad\n"
                  "y tilda la app desde la que corre esto.")
        return

    cfg = cargar_config(args.config)
    global VOLUMEN_PITIDO
    VOLUMEN_PITIDO = float(cfg.get("volumen_pitido", 0.12))
    if args.motor:
        cfg["motor"] = args.motor
    if args.modelo:
        cfg["modelo"] = args.modelo
    if args.idioma:
        cfg["idioma"] = args.idioma

    if args.banco:
        banco(cfg, args.banco)
        return
    if args.probar:
        probar(cfg)
        return

    try:
        WhisperFlow(cfg).correr()
    except KeyboardInterrupt:
        print()
        log("Chau.")


if __name__ == "__main__":
    main()
