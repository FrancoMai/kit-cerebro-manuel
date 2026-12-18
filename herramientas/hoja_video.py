import sys, subprocess
from PIL import Image as I
v, out = sys.argv[1], sys.argv[2]
ts = [0.2, 2.0, 4.0, 6.0, 7.8]
ims = []
for t in ts:
    f = f"qa/_f{abs(hash(v))}_{t}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", v, "-frames:v", "1", f])
    ims.append(I.open(f))
w, h = ims[0].size; s = 400 / w
ims = [i.resize((400, int(h * s))) for i in ims]
o = I.new("RGB", (400 * len(ims), ims[0].height))
for k, i in enumerate(ims): o.paste(i, (k * 400, 0))
o.save(out, quality=85)
