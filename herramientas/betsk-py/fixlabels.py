import sys,fitz,warnings
warnings.filterwarnings('ignore')
M={'KEYTAKEAWAY':'HLAVNÁ MYŠLIENKA','WATCHOUT':'POZOR','NOTE':'POZNÁMKA','TIP':'TIP','PROTIP':'TIP','REMEMBER':'ZAPAMÄTAJTE SI','IMPORTANT':'DÔLEŽITÉ','CHAPTER':'KAPITOLA','CONTENTS':'OBSAH','EXERCISE':'CVIČENIE'}
src,dst=sys.argv[1],sys.argv[2]
d=fitz.open(src); n=0
F='C:/Windows/Fonts/arialbd.ttf'
for p in d:
    todo=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).replace(' ','')
            if t in M and M[t]!=t.replace(' ',''):
                s=l['spans'][0]; todo.append((fitz.Rect(l['bbox']),M[t],s['size'],s['color']))
    if not todo: continue
    pix=p.get_pixmap(dpi=72)
    for r,new,sz,col in todo:
        x=max(0,min(pix.width-1,int(r.x0)-2)); y=max(0,min(pix.height-1,int((r.y0+r.y1)/2)))
        bg=[c/255 for c in pix.pixel(x,y)][:3]
        p.add_redact_annot(r,fill=bg)
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)
    for r,new,sz,col in todo:
        c=((col>>16)&255)/255,((col>>8)&255)/255,(col&255)/255
        p.insert_text((r.x0,r.y1-1.5),' '.join(new) if len(new)<10 else new,fontsize=sz,fontfile=F,fontname='ab',color=c)
        n+=1
d.save(dst,garbage=3,deflate=True); print('rotulos',n)
