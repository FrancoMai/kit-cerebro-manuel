import os,re,sys,json,shutil
H=r'~'
OUT=sys.argv[1]   # carpeta version-franco dentro del clon
SKIPDIR={'turnos','__pycache__','node_modules','perfil','logs','.git','chrome-ojos','synced','emilkowalski-skills'}
BADNAME=re.compile(r'(publicar-kit-limpio|\.env|\.bak|\.respaldo|\.png$|\.jpg$|\.jpeg$|\.mp4$|\.mp3$|\.pdf$|\.zip$|\.log$|\.lock$|\.pyc$|\.kit-origen|^cmd-.*\.js$|\.webp$|\.gif$|\.wav$|\.ttf$|\.otf$|\.woff|tokens?\.json$|plan\.json$|paginas-por-dominio\.json$)',re.I)
MAXSZ=250_000
srcs=[(os.path.join(H,'herramientas'),'herramientas'),
      (os.path.join(H,'.claude','skills'),'claude/skills'),
      (os.path.join(H,'.claude','commands'),'claude/commands'),
      (os.path.join(H,'cerebro','.claude','agents'),'claude/agents'),
      (os.path.join(H,'cerebro','04-lecciones'),'cerebro/04-lecciones')]
single=[(os.path.join(H,'cerebro','CLAUDE.md'),'cerebro/CLAUDE.md')]
# nombres de ofertas / tiendas / marcas (se arma de _staging + lista fija)
OFER=['sabidur[ií]a oculta','sabiduria-oculta','sabiduria oculta','saggezza nascosta','ukryta m[aą]dro[sś][cć]','fegato','h[ií]gado graso','higado-graso','rodilla','dolor-articular','articolazioni','menopausia','pressione alta','pressione-alta','sue[nñ]o beb[eé]','sueno-bebe','habla ni[nñ]os','lettura fluida','nuggets?y?','pan sin gluten','sin gluten','calma canina','biblia del esqueje','esqueje','<TU_LLC>','emprende ?con ?sabidur[ií]a','emprende argentina','good living today','pecado ?club','pecadoclub','nutritionsolved',
 'skjultvisdom','katkettyviisaus','doldvisdom','kakusaretachie','yincang-zhihui','sagessecachee','verborgeneweisheit','rejtettbolcsesseg','kryfisofia','skryta-moudrost','skryta','impultienda\\.ar','whop','hawkins','pixel pan','pixel nuggetsy','tyler','sabidur[ií]a','sagesse','pecado','emprende[ -]?global','emprende','h[ií]gado','liver','tienda francesa','pan(?=[ -]?pl\b)','dislexia','ni[nñ]os? it']
OFER_RE=re.compile('('+'|'.join(OFER)+')',re.I)
P=[]
def sub(pat,rep,flags=0): P.append((re.compile(pat,flags),rep))
sub(r'https?://[^\s)"\'`<>\]]*(?:impultienda|\.shop|whop\.com|myshopify)[^\s)"\'`<>\]]*','<URL>',re.I)
sub(r'(sk-[A-Za-z0-9_-]{16,}|AIza[0-9A-Za-z_-]{20,}|eyJ[A-Za-z0-9_-]{20,}|EAA[A-Za-z0-9]{30,}|ghp_\w{20,}|xox[bp]-[\w-]+)','TU_CLAVE_SECRETA')
sub(r'(?i)((?:api[_-]?key|secret|passw(?:or)?d|token|bearer)\s*[:=]\s*["\']?)[A-Za-z0-9_\-\.]{20,}',r'\1TU_CLAVE_SECRETA')
sub(r'[\w.+-]+@[\w-]+\.[\w.-]+','<EMAIL>')
sub(r'\d{13,}','TU_ID')
sub(r'(?<![\w])[0-9a-fA-F]{32,}(?![\w])','TU_CLAVE_SECRETA')
sub(r'~','C:\\Users\\TU_USUARIO',re.I)
sub(r'/Users/franc','/Users/TU_USUARIO',re.I)
sub(r'OFER','<TU_OFERTA>')
sub(r'<TU_LLC>|3082013','<TU_EMPRESA>',re.I)
sub(r'(?i)lautaro[ -]cuvalo','el-creador-del-kit')
sub(r'(?i)(?<![a-z])(lautaro|lauti|cuvalo)(?![a-z])','el-creador-del-kit')
sub(r'(?i)(?<![a-z])franco(?![a-z])','el-dueno')
sub(r'(?i)(?<![a-z])(luca|lucas)(?![a-z])','el-mentor')
sub(r'(?i)(?<![a-z])(juampi|enzo|anila|nahue|tyler)(?![a-z])','otra-persona')
BEN=re.compile(r'(schemas\.|registry\.npmjs|w3\.org|github\.com|opencollective|purl\.org|apache\.org|dublincore|googleapis|gstatic|tidelift|openoffice|claude\.ai|anthropic|python\.org|nodejs\.org|remotion\.dev|creativecommons|facebook\.com|stripe\.com|apimart|openverse|sheetjs|localhost|127\.0\.0\.1|example|ejemplo|whatwg|fonts\.|microsoft\.com|google\.com|tiktok\.com|youtube\.com|instagram\.com)',re.I)
DOM=re.compile(r'(https?://)([\w.-]+\.[a-z]{2,})([^\s)"\'`<>]*)',re.I)
def doms(m):
    return m.group(0) if BEN.search(m.group(2)) else m.group(1)+'TU-DOMINIO.ejemplo'
def clean(t):
    for rx,rep in P:
        if rep=='<TU_OFERTA>': t=OFER_RE.sub(rep,t)
        else: t=rx.sub((lambda m,r=rep: m.expand(r) if chr(92)+'1' in r else r),t)
    t=DOM.sub(doms,t)
    return t
n=0;skipped=[]
def put(src,dest):
    global n
    try: d=open(src,'rb').read()
    except: return
    if b'\0' in d[:2000]: return
    t=clean(d.decode('utf8','replace'))
    # los mismos nombres de archivo tambien se limpian
    dest=OFER_RE.sub('tu-oferta',dest); dest=re.sub(r'(?i)(?<![a-z])(franco|luca|lautaro)(?![a-z])','x',dest)
    p=os.path.join(OUT,dest.replace('/',os.sep)); os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,'w',encoding='utf8',newline='\n').write(t); n+=1
for root,dest in srcs:
    for dp,dn,fn in os.walk(root):
        dn[:]=[d for d in dn if d not in SKIPDIR and not d.startswith('.')]
        for f in fn:
            if BADNAME.search(f): continue
            p=os.path.join(dp,f)
            try: sz=os.path.getsize(p)
            except: continue
            if sz>MAXSZ or sz==0: skipped.append(p); continue
            if not re.search(r'\.(md|py|js|ps1|sh|json|txt|html|css|yml|yaml|cjs|mjs|ts|tsx)$',f,re.I): skipped.append(p); continue
            rel=os.path.relpath(p,root).replace(chr(92),'/')
            put(p,dest+'/'+rel)
for s,dest in single: put(s,dest)
print('escritos',n,'omitidos',len(skipped))
