"""Difumina SOLO autor/titulo de un libro en un video (rechazo Meta 'figura publica o marca').
Uso: py -3 ocr-difuminar-video.py <entrada.mp4> <salida.mp4> [PALABRA ...]
OCR rapidocr por cuadro; caja unida de los textos que matchean, sostenida 6 cuadros, GaussianBlur 18.
Despues re-chequea 1 de cada 3 cuadros e imprime 'OCR restante: N' (debe ser 0) y deja <salida>-t6.jpg (miniatura)."""
import sys,cv2,subprocess,os
from rapidocr_onnxruntime import RapidOCR
src,dst=sys.argv[1],sys.argv[2]
KW=tuple(k.upper() for k in (sys.argv[3:] or ['HARRY','JOSEPH','IOSEPH','OSEPH','REVIVAL','WISDOM','RETURN']))
o=RapidOCR();cap=cv2.VideoCapture(src);fps=cap.get(5);W,H=int(cap.get(3)),int(cap.get(4))
tmp=dst+'.tmp.mp4';out=cv2.VideoWriter(tmp,cv2.VideoWriter_fourcc(*'mp4v'),fps,(W,H))
def hit(t): T=t.upper().replace(' ',''); return any(k in T for k in KW)
def bl(fr,x0,y0,x1,y1):
    x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1>x0 and y1>y0: fr[y0:y1,x0:x1]=cv2.GaussianBlur(fr[y0:y1,x0:x1],(0,0),18)
hold=None;age=99
while True:
    ok,fr=cap.read()
    if not ok: break
    r,_=o(fr);cur=[]
    for b,t,c in (r or []):
        if hit(t): xs=[p[0] for p in b];ys=[p[1] for p in b];cur.append((min(xs),min(ys),max(xs),max(ys)))
    if cur:
        hold=(int(min(c[0] for c in cur))-45,int(min(c[1] for c in cur))-35,int(max(c[2] for c in cur))+45,int(max(c[3] for c in cur))+70);age=0
    else: age+=1
    if hold and age<=6: bl(fr,*hold)
    out.write(fr)
out.release()
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i',src,'-map','0:v','-map','1:a?','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',dst],check=True)
os.remove(tmp)
cap=cv2.VideoCapture(dst);i=0;bad=0
while True:
    ok,fr=cap.read()
    if not ok: break
    if i%3==0: bad+=sum(1 for b,t,c in (o(fr)[0] or []) if hit(t))
    i+=1
subprocess.run(['ffmpeg','-v','error','-y','-ss','6','-i',dst,'-frames:v','1','-q:v','3',dst[:-4]+'-t6.jpg'])
print('OCR restante:',bad)
