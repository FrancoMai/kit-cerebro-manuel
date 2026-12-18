#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["mlx-whisper"]
# ///
"""audio_a_texto.py — pasa a texto un audio (nota de voz de Telegram .ogg, .mp3,
.m4a, .wav o un video) en la Mac, sin nube.

    uv run ~/herramientas/audio_a_texto.py nota.ogg
    uv run ~/herramientas/audio_a_texto.py nota.ogg --idioma auto

POR QUE EXISTE
  Desde el 2026-10-18 el dueño le habla al cerebro por Telegram, y en el celu lo
  natural es mandar audios. El bot baja el audio (download_attachment) pero no lo
  entiende: hay que pasarlo a texto. Usa el mismo motor y modelo que el dictado
  local (whisper-flow: MLX sobre la GPU, whisper-large-v3-turbo, ya descargado en
  ~/.cache/huggingface) sin depender de su .venv: uv arma el entorno solo la
  primera vez y después lo reusa.

EL PROMPT INICIAL
  Whisper imita el estilo del prompt (medido en whisper-flow el 18/08/2026): una
  frase con tildes y puntos hace que la salida salga con tildes y puntos. Por eso
  va una frase rioplatense con la jerga del negocio, no una lista de palabras.
  Los umbrales son los de whisper-flow (anti-alucinación en silencios).

SALIDA
  El texto por stdout. Si no se entendió nada, sale 1 y lo dice por stderr.
"""
import argparse
import os
import sys

MODELO = "mlx-community/whisper-large-v3-turbo"
PROMPT = ("Fijate cómo vienen las campañas de Meta: el ROAS, el CPA y los "
          "creativos de la oferta. Avisame qué te parece y subilo a la cuenta.")


def main():
    ap = argparse.ArgumentParser(description="Audio a texto, local (MLX)")
    ap.add_argument("audio")
    ap.add_argument("--idioma", default="es",
                    help='"es" por defecto; "auto" detecta; o un código (fr, pt, en...)')
    a = ap.parse_args()
    if not os.path.isfile(a.audio):
        print(f"audio_a_texto.py: no existe {a.audio}", file=sys.stderr)
        return 1
    import mlx_whisper

    r = mlx_whisper.transcribe(
        a.audio,
        path_or_hf_repo=MODELO,
        language=None if a.idioma == "auto" else a.idioma,
        temperature=(0.0, 0.2, 0.4),
        condition_on_previous_text=False,
        compression_ratio_threshold=2.4,
        logprob_threshold=-1.1,
        no_speech_threshold=0.7,
        initial_prompt=PROMPT,
    )
    texto = " ".join((s.get("text") or "").strip()
                     for s in r.get("segments", [])).strip()
    if not texto:
        print("audio_a_texto.py: no se entendió nada en el audio", file=sys.stderr)
        return 1
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
