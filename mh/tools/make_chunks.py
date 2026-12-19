import json, sys, os, glob
S=sys.argv[1]; T=int(sys.argv[2]) if len(sys.argv)>2 else 75000
src=json.load(open(S+'/mh/mh_src_ot.json'))
for f in glob.glob(S+'/mh/chunks/in_*.txt'): os.remove(f)
chunks=[]; cur=[]; sz=0   # cur: list of [unitid, blocks]
for u in src:
    part=1; ucur=None
    for b in u['blocks']:
        L=len(b[1])
        if sz+L>T and cur and sz>0:
            chunks.append(cur); cur=[]; sz=0; ucur=None
        if ucur is None:
            ucur=[f"{u['book']}.{u['chapter']}#{part}",[]]; part+=1; cur.append(ucur)
        ucur[1].append(b); sz+=L
start=212; cmap=[]
for i,c in enumerate(chunks):
    n=start+i; lines=[]
    for uid,b in c:
        lines.append(f'@@ {uid}')
        for k,(kind,t) in enumerate(b,1): lines.append(f'{kind}{k}: {t}')
    open(f'{S}/mh/chunks/in_{n:03d}.txt','w',encoding='utf-8').write('\n'.join(lines)+'\n')
    cmap.append([uid for uid,_ in c])
json.dump({'start':start,'chunks':cmap},open(S+'/mh/chunkmap_ot.json','w'))
print('lotes',len(chunks),'de',start,'a',start+len(chunks)-1)
