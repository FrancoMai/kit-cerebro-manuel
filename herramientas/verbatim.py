#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verbatim.py — verifica que una cita exista TAL CUAL en su pagina fuente.

La regla que ejecuta: una frase solo es cita si aparece textual en el contenido
crudo de la URL fuente. Lo que no pasa por aca es un recuerdo o una parafrasis,
no una cita ([[2026-07-27-cerebro-ia-el-proxy-miente]], recurrencia 8).

Uso:
  verbatim.py check <URL> "frase textual"     una cita contra su fuente
  verbatim.py corpus <archivo.md>             todas las citas de un corpus

Formato de corpus que parsea (una cita = blockquote + linea de fuente):
  > la frase tal cual salio de la pagina
  — <URL> · 2024-03 · es

Veredicto por cita:
  [ok]    la frase esta textual en la fuente
  [error] la fuente abrio pero la frase NO esta -> parafrasis o fuente equivocada
  [skip]  la fuente no se pudo abrir (HTTP error / timeout) -> no verificable

Normalizacion MINIMA antes de comparar (documentada a proposito):
  - comillas tipograficas -> rectas, guiones largos -> '-', puntos suspensivos
    unicode -> '...', espacios raros (nbsp etc.) -> espacio comun
  - todo espacio en blanco colapsado a uno
  - NADA mas: ni acentos, ni mayusculas, ni ortografia. Verbatim es verbatim.
  - '...' dentro de la cita = corte declarado: se exige cada fragmento textual.

Exit: 0 todo [ok] · 1 hay [error] (o corpus sin citas) · 2 solo [ok]+[skip]
"""

import html
import json
import re
import sys
import unicodedata
import urllib.request
import gzip
import io

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36")
TIMEOUT = 25
MIN_FRAG = 12  # un fragmento mas corto casi no prueba nada; se avisa

_cache = {}

TRANS = str.maketrans({
    "‘": "'", "’": "'", "‚": "'", "‛": "'",
    "“": '"', "”": '"', "„": '"', "«": '"', "»": '"',
    "–": "-", "—": "-", "−": "-",
    " ": " ", " ": " ", " ": " ", " ": " ", " ": " ",
    "​": "", "﻿": "",
})


def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = s.translate(TRANS)
    s = s.replace("…", "...")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def fetch(url):
    if url in _cache:
        return _cache[url]
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
        "Accept-Language": "es-ES,es;q=0.9,en;q=0.5",
        "Accept-Encoding": "gzip, identity",
    })
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            raw = r.read()
            if r.headers.get("Content-Encoding", "") == "gzip" or raw[:2] == b"\x1f\x8b":
                try:
                    raw = gzip.GzipFile(fileobj=io.BytesIO(raw)).read()
                except OSError:
                    pass
            ctype = r.headers.get("Content-Type", "")
    except Exception as e:
        _cache[url] = (None, f"{type(e).__name__}: {e}")
        return _cache[url]

    m = re.search(r"charset=([\w\-]+)", ctype)
    encodings = [m.group(1)] if m else []
    if not encodings:
        mm = re.search(rb'charset=["\']?([\w\-]+)', raw[:4096])
        if mm:
            encodings.append(mm.group(1).decode("ascii", "ignore"))
    encodings += ["utf-8", "cp1252", "latin-1"]
    text = None
    for enc in encodings:
        try:
            text = raw.decode(enc)
            break
        except (UnicodeDecodeError, LookupError):
            continue
    if text is None:
        text = raw.decode("utf-8", "replace")

    haystacks = []
    # 1) HTML -> texto plano
    t = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", text)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    t = html.unescape(t)
    haystacks.append(norm(t))
    # 1b) JSON embebido en <script> (Goodreads/Next.js/Nuxt guardan ahi las
    # resenas): sin esto, una cita real daria [error] falso
    for body in re.findall(r"(?is)<script[^>]*>(.*?)</script>", text):
        b = body.strip()
        if b[:1] in "[{" and len(b) > 200:
            try:
                data = json.loads(b)
            except (json.JSONDecodeError, RecursionError):
                continue
            parts = []

            def walk(x):
                if isinstance(x, str):
                    parts.append(x)
                elif isinstance(x, dict):
                    for v in x.values():
                        walk(v)
                elif isinstance(x, list):
                    for v in x:
                        walk(v)
            walk(data)
            blob = html.unescape(" ".join(parts))
            blob = re.sub(r"(?s)<[^>]+>", " ", blob)
            haystacks.append(norm(blob))
    # 2) si es JSON (reddit .json, APIs): juntar todas las strings
    stripped = text.lstrip()
    if stripped[:1] in "[{":
        try:
            data = json.loads(stripped)
            parts = []

            def walk(x):
                if isinstance(x, str):
                    parts.append(x)
                elif isinstance(x, dict):
                    for v in x.values():
                        walk(v)
                elif isinstance(x, list):
                    for v in x:
                        walk(v)
            walk(data)
            blob = html.unescape(" ".join(parts))
            blob = re.sub(r"(?s)<[^>]+>", " ", blob)  # bodies con html adentro
            haystacks.append(norm(blob))
        except (json.JSONDecodeError, RecursionError):
            pass
    _cache[url] = (haystacks, None)
    return _cache[url]


def strip_outer_quotes(q):
    q = q.strip()
    pairs = [('"', '"'), ("'", "'"), ("«", "»"),
             ("“", "”"), ("‘", "’"), ("*", "*"), ("_", "_")]
    changed = True
    while changed and len(q) > 2:
        changed = False
        for a, b in pairs:
            if q.startswith(a) and q.endswith(b):
                q = q[len(a):-len(b)].strip()
                changed = True
    return q


def check_quote(url, quote):
    """-> (veredicto, detalle)"""
    q = norm(strip_outer_quotes(quote))
    if not q:
        return "error", "cita vacia"
    haystacks, err = fetch(url)
    if haystacks is None:
        return "skip", f"fuente inaccesible ({err})"
    frags = [f.strip() for f in q.split("...") if f.strip()]
    if not frags:
        return "error", "cita sin contenido tras normalizar"
    warn = ""
    if any(len(f) < MIN_FRAG for f in frags):
        warn = f" (aviso: fragmento <{MIN_FRAG} chars, prueba debil)"
    for h in haystacks:
        if all(f in h for f in frags):
            return "ok", ("textual en la fuente" + warn)
    missing = [f for f in frags if not any(f in h for h in haystacks)]
    return "error", "NO esta en la fuente: " + " / ".join(
        repr(f[:60] + ("..." if len(f) > 60 else "")) for f in missing)


URL_RE = re.compile(r"https?://[^\s)\]>·]+")


def parse_corpus(path):
    """-> [(lineno, quote, url|None)]"""
    out = []
    with open(path, encoding="utf-8") as fh:
        lines = fh.readlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("> "):
            start = i
            q_parts = [line.lstrip()[2:].rstrip()]
            i += 1
            while i < len(lines) and lines[i].lstrip().startswith("> "):
                q_parts.append(lines[i].lstrip()[2:].rstrip())
                i += 1
            url = None
            j = i
            while j < len(lines) and j < i + 3:
                s = lines[j].strip()
                if s.startswith(("—", "--", "- fuente", "fuente:")):
                    m = URL_RE.search(s)
                    if m:
                        url = m.group(0).rstrip(".,;")
                    break
                if s and not s.startswith(">"):
                    break
                j += 1
            out.append((start + 1, " ".join(q_parts).strip(), url))
        else:
            i += 1
    return out


def main(argv):
    if len(argv) >= 3 and argv[1] == "check":
        if len(argv) < 4:
            print(__doc__)
            return 1
        v, d = check_quote(argv[2], argv[3])
        print(f"[{v}] {d}")
        return 0 if v == "ok" else (1 if v == "error" else 2)

    if len(argv) >= 3 and argv[1] == "corpus":
        items = parse_corpus(argv[2])
        if not items:
            print("[error] el corpus no tiene citas parseables "
                  "(formato: '> frase' + linea '— URL'). "
                  "Cero citas es un fallo, no un exito.")
            return 1
        counts = {"ok": 0, "error": 0, "skip": 0}
        for lineno, quote, url in items:
            if not url:
                v, d = "error", "cita SIN URL de fuente"
            else:
                v, d = check_quote(url, quote)
            counts[v] += 1
            short = quote[:70] + ("..." if len(quote) > 70 else "")
            print(f"[{v}] L{lineno}: «{short}» — {d}")
        total = len(items)
        print(f"\nVEREDICTO: {counts['ok']}/{total} [ok] · "
              f"{counts['error']} [error] · {counts['skip']} [skip]")
        if counts["error"]:
            print("[error] hay citas que NO estan en su fuente: "
                  "son parafrasis o fuente mal anotada. No se entrega asi.")
            return 1
        if counts["skip"]:
            print("[skip] hay fuentes inaccesibles: esas citas no son [V]. "
                  "Degradalas o conseguí otra fuente.")
            return 2
        print("[ok] todas las citas verificadas contra su fuente.")
        return 0

    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
