"""Converte 'Sl civ. 25' -> 'Sl 104:25' (só após abreviação de livro). Uso: romanfix.py texto_in -> texto_out (função fix())."""
import re
BK='Gn|Êx|Lv|Nm|Dt|Js|Jz|Rt|1Sm|2Sm|1Rs|2Rs|1Cr|2Cr|Ed|Ne|Et|Jó|Sl|Pv|Ec|Ct|Is|Jr|Lm|Ez|Dn|Os|Jl|Am|Ob|Jn|Mq|Na|Hc|Sf|Ag|Zc|Ml|Mt|Mc|Lc|Jo|At|Rm|1Co|2Co|Gl|Ef|Fp|Cl|1Ts|2Ts|1Tm|2Tm|Tt|Fm|Hb|Tg|1Pe|2Pe|1Jo|2Jo|3Jo|Jd|Ap'
V={'i':1,'v':5,'x':10,'l':50,'c':100}
def rom(t):
    r=0
    for i,ch in enumerate(t): r+= -V[ch] if i+1<len(t) and V[ch]<V[t[i+1]] else V[ch]
    return r
PAT=re.compile(r'\b(%s) ([ivxlc]+)(?:\.(?: (\d+(?:[-–]\d+)?)\b)?|(?=[,;:)]))'%BK)
def _r(m):
    return f"{m.group(1)} {rom(m.group(2))}" + (f":{m.group(3)}" if m.group(3) else ("." if m.group(0).endswith(".") else ""))
def fix(s): return PAT.sub(_r,s)
if __name__=='__main__':
    import sys,glob
    n=0
    for f in sorted(glob.glob('chunks/out_2*.txt')):
        t=open(f,encoding='utf-8').read(); n+=len(PAT.findall(t))
    print('ocorrências romanas após abreviação:',n)
    print(fix('Sl lxxxiii. 16; Gn ix. 19; Jz vi. 36-40; Is xiv. Ele'))
