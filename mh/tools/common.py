import re, os
LAB = re.compile(r'^([HP]\d+):\s?(.*)$')
def parse(text):
    """-> lista ordenada de (unit, [(label, texto)])"""
    out=[]; cur=None
    for ln in text.split('\n'):
        if ln.startswith('@@ '):
            cur=(ln[3:].split('|')[0].strip(),[]); out.append(cur); continue
        if cur is None or not ln.strip(): continue
        m=LAB.match(ln)
        if m: cur[1].append([m.group(1),m.group(2).strip()])
        elif cur[1]: cur[1][-1][1]=(cur[1][-1][1]+' '+ln.strip()).strip()
    return out
