import json, re, os, sys, html
sys.path.insert(0, '/home/claude/build2')
from romanfix import fix
S='/tmp/claude-0/-home-claude/e2c6af26-6eb3-550f-a43d-4e50397da08f/scratchpad/mh'
sys.path.insert(0, S+'/tools')
from common import parse
SRC='/mnt/user-data/attachments/e2c6af26-6eb3-550f-a43d-4e50397da08f/5bc45b33-BibliaDeep-teste-mobile.html'
OUT='/home/claude/build2/BibliaDeep-teste-mobile-v2.html'
ABBR={'Gen':'gn','Exod':'ex','Lev':'lv','Num':'nm','Deut':'dt','Josh':'js','Judg':'jz','Ruth':'rt','1Sam':'1sm','2Sam':'2sm','1Kgs':'1rs','2Kgs':'2rs','1Chr':'1cr','2Chr':'2cr','Ezra':'ed','Neh':'ne','Esth':'et','Job':'jó','Ps':'sl','Prov':'pv','Eccl':'ec','Song':'ct','Isa':'is','Jer':'jr','Lam':'lm','Ezek':'ez','Dan':'dn','Hos':'os','Joel':'jl','Amos':'am','Obad':'ob','Jonah':'jn','Mic':'mq','Nah':'na','Hab':'hc','Zeph':'sf','Hag':'ag','Zech':'zc','Mal':'ml'}
NOMES={'gn':'Gênesis','ex':'Êxodo','lv':'Levítico','nm':'Números','dt':'Deuteronômio'}
import subprocess
cmap=json.load(open(S+'/chunkmap_ot.json')); start=cmap['start']; chunks=cmap['chunks']
valid=set()
for i in range(len(chunks)):
    n=start+i
    if os.path.exists(f'{S}/chunks/out_{n}.txt'):
        r=subprocess.run(['python3','-I',S+'/tools/validate.py',str(n)],capture_output=True,text=True)
        if r.stdout.startswith('OK'): valid.add(n)
# capítulo -> chunks que o compõem
chap_chunks={}
for i,c in enumerate(chunks):
    for u in c:
        k=u.split('#')[0]; chap_chunks.setdefault(k,set()).add(start+i)
complete={k for k,v in chap_chunks.items() if v<=valid}
SRCLINE='Matthew Henry — Comentário (1706–1721, domínio público), tradução para o português'
chapters={}
for n in sorted(valid):
    p=parse(open(f'{S}/chunks/out_{n}.txt',encoding='utf-8').read())
    for u,lines in p:
        k=u.split('#')[0]
        if k not in complete: continue
        bk,ch=k.split('.'); parts=chapters.setdefault((ABBR[bk],int(ch)),[])
        for l,v in lines:
            v=html.escape(fix(v),quote=False)
            parts.append(f'<strong>{v}</strong><br>' if l.startswith('H') else f'{v}<br><br>')
books={}
for (ab,ch),parts in chapters.items():
    books.setdefault(ab,{})[str(ch)]={'s':SRCLINE,'t':re.sub(r'(<br>)+$','',''.join(parts))}
s=open(SRC,encoding='utf-8').read()
a=s.find('const __EMB=')+len('const __EMB=')
obj,end=json.JSONDecoder().raw_decode(s[a:])
# limpeza de títulos repetidos no NT
dup=0
DUP=re.compile(r'(<strong>[^<]+</strong><br>)(?:\1)+')
for k in list(obj):
    if k.startswith('mh/'):
        d=json.loads(obj[k])
        for c,v in d.items():
            t,n=DUP.subn(r'\1',v['t']); dup+=n; v['t']=t
        obj[k]=json.dumps(d,ensure_ascii=False,separators=(',',':'))
for ab,d in books.items():
    obj['mh/%s.json'%ab]=json.dumps(d,ensure_ascii=False,separators=(',',':'))
new='{\n'+',\n'.join('%s:%s'%(json.dumps(k,ensure_ascii=False),json.dumps(v,ensure_ascii=False)) for k,v in obj.items())+'\n}'
s=s[:a]+new+s[a+end:]
mhb=sorted(k[3:-5] for k in obj if k.startswith('mh/'))
s,c=re.subn(r'const MH_BOOKS=\[[^\]]*\]','const MH_BOOKS='+json.dumps(mhb),s); assert c==1,c
# textos
ot=[ab for ab in ['gn','ex','lv','nm','dt'] if ab in books]
nomes={ab:NOMES[ab] for ab in ot}
ult=max(((ab,max(int(x) for x in books[ab])) for ab in books),key=lambda t:list(ABBR.values()).index(t[0])) if books else None
rep=[('Comentário de Matthew Henry (Novo Testamento), em edições de domínio público traduzidas para o português. O comentário do Antigo Testamento chega em breve',
      'Comentário de Matthew Henry (Novo Testamento e parte do Antigo, Pentateuco, Josué, Juízes, Rute, 1 e 2 Samuel e início de 1 Reis), em edições de domínio público traduzidas para o português. O restante do Antigo Testamento chega em breve'),
     ('disponível para o Novo Testamento; o Antigo Testamento será adicionado em breve.','disponível para o Novo Testamento e parte do Antigo Testamento (Pentateuco até o início de 1 Reis); o restante será adicionado em breve.'),
     ('Comentário de Matthew Henry (Novo Testamento),','Comentário de Matthew Henry (Novo Testamento e parte do Antigo),')]
for o,nw in rep:
    c=s.count(o); print('texto',c,o[:50]); 
    if c: s=s.replace(o,nw)
open(OUT,'w',encoding='utf-8').write(s)
print('capítulos OT incluídos:',len(chapters),'livros:',sorted(books),'títulos duplicados removidos:',dup,'tamanho MB',round(os.path.getsize(OUT)/1e6,1))
json.dump({ab:sorted(int(x) for x in d) for ab,d in books.items()},open('/home/claude/build2/cobertura.json','w'))
