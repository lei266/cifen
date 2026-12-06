"""从 ECDICT (MIT) 生成 data/words.json：取 tag 含 ielts 的词，去掉其他已收词的变形，按词频排序。
用法：curl -LO https://raw.githubusercontent.com/skywind3000/ECDICT/master/ecdict.csv && python3 scripts/build_words.py
"""
import csv, json, re
rows = {}
with open('ecdict.csv', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if 'ielts' in (r['tag'] or '').split():
            rows[r['word']] = r
LAB = [('p','过去式'),('d','过去分词'),('i','现在分词'),('3','三单'),('s','复数'),('r','比较级'),('t','最高级')]
out = []
for w, r in rows.items():
    ex = dict(p.split(':', 1) for p in (r['exchange'] or '').split('/') if ':' in p)
    if '0' in ex and ex['0'] != w and ex['0'] in rows:
        continue
    if not re.fullmatch(r"[A-Za-z][A-Za-z\-' ]*", w):
        continue
    lines = [l.strip() for l in r['translation'].split('\\n') if l.strip() and not l.strip().startswith('[')]
    forms = []
    for k, lab in LAB:
        if k in ex and ex[k] != w:
            for v in ex[k].split(','):
                if v and v not in [x[1] for x in forms]:
                    forms.append([lab, v])
    rank = int(r['frq'] or 0) or int(r['bnc'] or 0) or 99999
    out.append({'w': w, 'p': r['phonetic'], 'z': '；'.join(lines[:3])[:80], 'c': int(r['collins'] or 0),
                'o': int(r['oxford'] or 0), 'f': forms, 'r': rank})
out.sort(key=lambda x: x['r'])
for x in out:
    del x['r']
json.dump(out, open('data/words.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'words')
