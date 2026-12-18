"""Mide el color de la piel (mejillas y frente, dentro de la cara detectada) en LAB, a 1 cuadro por segundo."""
import os, subprocess, sys, tempfile
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vsl_cadena as vc

TMP = tempfile.mkdtemp(prefix="piel-")


def pixeles_piel(video, seg=55):
    subprocess.run([vc.FF, "-loglevel", "error", "-y", "-t", str(seg), "-i", video, "-vf", "fps=1,scale=540:960",
                    os.path.join(TMP, "piel%03d.png")])
    px = []
    for i in range(1, seg + 1):
        im = cv2.imread(os.path.join(TMP, f"piel{i:03d}.png"))
        if im is None:
            continue
        big = cv2.resize(im, (1080, 1920))
        c = vc.caja_cara(big)
        if not c:
            continue
        x, y, w, h = c
        for (fx, fy, fw, fh) in [(0.15, 0.45, 0.22, 0.2), (0.63, 0.45, 0.22, 0.2), (0.3, 0.08, 0.4, 0.15)]:  # mejillas y frente
            r = big[y + int(fy * h): y + int((fy + fh) * h), x + int(fx * w): x + int((fx + fw) * w)]
            px.append(r.reshape(-1, 3))
    return np.concatenate(px)


def stats(video, seg=55):
    lab = cv2.cvtColor(pixeles_piel(video, seg).reshape(-1, 1, 3), cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float64)
    return lab.mean(0), lab.std(0)


if __name__ == "__main__":
    for f in sys.argv[1:]:
        m, s = stats(f)
        print(f"{os.path.basename(f):28} piel L {m[0]:.1f}  a {m[1]:.1f}  b {m[2]:.1f}   (desvío {s.round(1)})")
