import sys,re
from pypdf import PdfReader
for f in sys.argv[1:]:
    r=PdfReader(f); t=' '.join((p.extract_text() or '') for p in r.pages)
    cz=len(re.findall(r'[řěůŘĚŮ]',t)); sk=len(re.findall(r'[ôäĺľŕ]',t)); czw=len(re.findall(r'\b(jsou|které|není|také|může|jen)\b',t))
    print(f.split('/')[-1],'pags',len(r.pages),'chars',len(t),'cz_letras',cz,'cz_palabras',czw,'sk_letras',sk,'|',t[:160].replace('\n',' '))
