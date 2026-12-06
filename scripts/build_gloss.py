"""Build data/gloss.json for the reader from ECDICT (MIT, https://github.com/skywind3000/ECDICT).
Usage: python scripts/build_gloss.py path/to/ecdict.csv
Keeps common and exam words with a short Chinese gloss; inflected forms map to their lemma."""
import csv,json,re,sys
csv.field_size_limit(10**9)
src=sys.argv[1] if len(sys.argv)>1 else 'ecdict.csv'
W={};F={}
def short(t):
    lines=[l for l in t.replace('\\n','\n').split('\n') if l and not l.startswith('[')]
    return re.sub(r'\s+',' ','；'.join(lines[:2]))[:48]
rows=list(csv.DictReader(open(src,encoding='utf-8')))
for r in rows:
    w=r['word']
    if not re.fullmatch(r"[a-z][a-z'-]*",w): continue
    bnc=int(r['bnc'] or 0);frq=int(r['frq'] or 0);tag=r['tag'] or ''
    keep=tag or (0<bnc<=20000) or (0<frq<=20000) or (r['collins'] not in ('','0')) or r['oxford']=='1'
    if not keep or not r['translation']: continue
    W[w]=[r['phonetic'] or '',short(r['translation']),1 if ('ielts' in tag and not (0<bnc<=1500)) else 0]
for r in rows:
    w=r['word']
    if w not in W or not r['exchange']: continue
    for part in r['exchange'].split('/'):
        if ':' not in part: continue
        k,v=part.split(':',1)
        if k in 'pdi3rts' and v and v not in W and re.fullmatch(r"[a-z][a-z'-]*",v): F.setdefault(v,w)
json.dump({'w':W,'f':F},open('data/gloss.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(W),'words',len(F),'forms')
