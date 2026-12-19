"""Lê o módulo SWORD MHC (zCom4) e gera mh_src.json (AT) + chunks in_NNN.txt (a partir do 212)."""
import struct, zlib, re, json, html, sys, os
import pysword.canons as C
S = sys.argv[1]
base = S + '/src/mhc/modules/comments/zcom4/mhc/'
def load(t):
    bzs=open(base+t+'.bzs','rb').read(); bzv=open(base+t+'.bzv','rb').read(); bzz=open(base+t+'.bzz','rb').read()
    blocks=[zlib.decompress(bzz[o:o+sz]) for o,sz,us in (struct.unpack('<III',bzs[i*12:i*12+12]) for i in range(len(bzs)//12))]
    ents=[struct.unpack('<III',bzv[i*12:i*12+12]) for i in range(len(bzv)//12)]
    return blocks,ents
blocks,ents=load('ot')
def raw(i):
    bl,off,sz=ents[i]; return (bl,off,sz), blocks[bl][off:off+sz].decode('utf8')
def conv(x):
    """OSIS -> lista de ('H'|'P', texto)"""
    out=[]; 
    x=re.sub(r'<title[^>]*>(.*?)</title>', lambda m:'\x01'+m.group(1)+'\x02', x, flags=re.S)
    x=re.sub(r'<div[^>]*type="x-p"[^>]*/>', '\x03', x)
    x=re.sub(r'<(lb|l|p)\b[^>]*/?>', '\x03', x)
    parts=re.split(r'(\x01.*?\x02)', x, flags=re.S)
    for p in parts:
        if p.startswith('\x01'):
            t=p[1:-1]; kind='H'
            segs=[t]
        else:
            kind='P'; segs=p.split('\x03')
        for sg in segs:
            sg=re.sub(r'<[^>]+>','',sg); sg=html.unescape(sg); sg=re.sub(r'\s+',' ',sg).strip()
            if sg and re.search(r'\w',sg): out.append((kind,sg))
    return out
src=[]; idx=2  # 0 = vazio, 1 = módulo; testamento já em 1
# estrutura: [0] test hdr, [1] módulo hdr -> livros começam em 2
for name,osis,_,chs in C.canons['kjv']['ot']:
    seen=set(); bi=idx; idx+=1  # book header
    units=[]
    for c,nv in enumerate(chs,1):
        keys=[idx]; idx+=1; keys+=list(range(idx,idx+nv)); idx+=nv
        if c==1: keys=[bi]+keys
        blks=[]
        for k in keys:
            key,t=raw(k)
            if key in seen or key[2]==0: continue
            seen.add(key); blks+=conv(t)
        units.append((c,blks))
    for c,b in units: src.append({'book':osis,'chapter':c,'blocks':b})
print('idx final',idx,len(ents))
json.dump(src,open(S+'/mh/mh_src_ot.json','w'),ensure_ascii=False)
tot=sum(len(t) for u in src for _,t in u['blocks']); print('capítulos',len(src),'caracteres',tot)
