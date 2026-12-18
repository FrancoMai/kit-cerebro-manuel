"""Deja la foto base lista: 1080x1920 (vertical 9:16), recortada al centro sin deformar, como base.jpg del proyecto.

  6c.py foto_base.py <foto bajada de ChatGPT> <carpeta del proyecto>
"""
import os
import sys

import compat  # noqa: F401 — Windows: rutas con acentos
import cv2


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    im = cv2.imread(sys.argv[1])
    if im is None:
        sys.exit(f"No pude abrir la foto: {sys.argv[1]}")
    h, w = im.shape[:2]
    esc = max(1080 / w, 1920 / h)
    im = cv2.resize(im, (round(w * esc), round(h * esc)), interpolation=cv2.INTER_LANCZOS4)
    h, w = im.shape[:2]
    x, y = (w - 1080) // 2, (h - 1920) // 2
    os.makedirs(sys.argv[2], exist_ok=True)
    salida = os.path.join(sys.argv[2], "base.jpg")
    cv2.imwrite(salida, im[y:y + 1920, x:x + 1080], [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(f"[ok] {salida} (1080x1920)")


if __name__ == "__main__":
    main()
