import sys, os, re
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import parse
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n=sys.argv[1]
fi=f'{D}/chunks/in_{n}.txt'; fo=f'{D}/chunks/out_{n}.txt'
if not os.path.exists(fo): print('ERRO arquivo out_%s.txt inexistente'%n); sys.exit(1)
a=parse(open(fi,encoding='utf-8').read()); b=parse(open(fo,encoding='utf-8').read())
err=[]
if [u for u,_ in a]!=[u for u,_ in b]: err.append('unidades (@@) diferentes das do arquivo de entrada')
EN=set('the of and to in that is for he his with was they be it as not by on are this which but from have had their shall unto them who will all him you were we your has when there an what one'.split())
PT=set('de que e o a os as do da dos das em um uma para com não por se na no mas como ao seu sua ele ela são foi ser mais'.split())
BAN=[r'\bLord\b',r'\bshall\b',r'\bthou\b',r'\bthee\b',r'\bhath\b',r'\bunto\b',r'\bLORD\b']
def roman(t):
    v={'i':1,'v':5,'x':10,'l':50,'c':100}; r=0
    for i,ch in enumerate(t):
        r+= -v[ch] if i+1<len(t) and v[ch]<v[t[i+1]] else v[ch]
    return r
def nonlat(s): return Counter(c for c in s if ord(c)>0x370 and ord(c)<0x2000 and not c.isspace())
da=dict(a); db=dict(b)
for u in da:
    if u not in db: continue
    la=[x[0] for x in da[u]]; lb=[x[0] for x in db[u]]
    if la!=lb: err.append(f'{u}: rótulos H/P diferentes (esperado {len(la)} linhas, veio {len(lb)})'); continue
    for (l,ta),(_,tb) in zip(da[u],db[u]):
        ca=Counter(re.findall(r'\d+',ta)); cb=Counter(re.findall(r'\d+',tb))
        rom=Counter(str(roman(m)) for m in re.findall(r'\b([ivxlc]+)\b(?=[.,;:)]|\s*\d|$)',ta) if roman(m))
        miss=ca-cb; extra=cb-ca
        if miss or (extra-rom):
            err.append(f'{u} {l}: números diferentes: faltam {sorted(miss.elements())[:6]} / sobram {sorted((extra-rom).elements())[:6]}')
        if nonlat(ta)!=nonlat(tb): err.append(f'{u} {l}: grego/hebraico alterado')
        w=re.findall(r"[A-Za-z']+",tb.lower())
        if len(w)>=12:
            e=sum(x in EN for x in w)/len(w); p=sum(x in PT for x in w)/len(w)
            if e>0.12 and e>p: err.append(f'{u} {l}: parece inglês (taxa {e:.2f})')
        for bw in BAN:
            if re.search(bw,tb) and len(tb)>40: err.append(f'{u} {l}: palavra proibida "{bw}"'); break
        if len(ta)>=60:
            r=len(tb)/len(ta)
            if not 0.65<=r<=2.0: err.append(f'{u} {l}: tamanho fora da faixa (razão {r:.2f})')
if err:
    print('FALHOU %s: %d problemas'%(n,len(err)))
    for x in err[:25]: print(' -',x)
    sys.exit(1)
print('OK '+n)
