"""Prepare your own reading material for the reader (reader/index.html).

  # 1) text -> JSON (plain .txt or .docx; blank line between paragraphs, short lines become headings)
  python scripts/reader_build.py text my.txt --id my-text --title "My text" --lang en -o my-text.json

  # 2) optional: align recordings to paragraphs (needs: pip install faster-whisper numpy; ffmpeg)
  python scripts/reader_build.py align my-text.json part1.mp3 part2.mp3 -o my-text.audio.json

Then open the reader, choose 导入 → the .json files (and the mp3 files). Nothing is uploaded anywhere.
Only publish texts and recordings you have the right to share."""
import argparse,json,re,sys,difflib,subprocess,os

def blocks_from_txt(path):
    raw=open(path,encoding='utf-8-sig').read().replace('\r','')
    return [re.sub(r'\s*\n\s*',' ',b).strip() for b in re.split(r'\n\s*\n',raw) if b.strip()]

def blocks_from_docx(path):
    import docx  # pip install python-docx
    out=[]
    for p in docx.Document(path).paragraphs:
        t=p.text.strip()
        if not t: continue
        out.append(('#'+t) if (p.style.name or '').lower().startswith(('heading','title')) else t)
    return out

def is_heading(b):
    if b.startswith('#'): return True
    return len(b)<=80 and not re.search(r'[.;:?!。；：？！」”"\')\]]$',b)

def cmd_text(a):
    bl=blocks_from_docx(a.src) if a.src.lower().endswith('.docx') else blocks_from_txt(a.src)
    secs=[]
    for b in bl:
        if is_heading(b): secs.append({'h':b.lstrip('#').strip(),'lv':1 if secs else 0,'p':[]})
        else:
            if not secs: secs.append({'h':a.title,'lv':0,'p':[]})
            secs[-1]['p'].append(b)
    secs=[s for s in secs if s['p']]
    for s in secs: s['hint']=[None]*len(s['p']); s['pair']=None
    out={'id':a.id,'title':a.title,'lang':a.lang,'secs':secs}
    if a.source: out['source']=a.source
    json.dump(out,open(a.o,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(a.o,len(secs),'sections',sum(len(s['p']) for s in secs),'paragraphs')

def cmd_align(a):
    import numpy as np
    from faster_whisper import WhisperModel
    T=json.load(open(a.text,encoding='utf-8'))
    norm=lambda w:re.sub(r"[^a-z0-9à-ÿñ]","",w.lower())
    m=WhisperModel(a.model,device='cpu',compute_type='int8')
    keys=[(si,pi) for si,s in enumerate(T['secs']) for pi in range(len(s['p']))]
    done=set();para={};tracks=[]
    for tr,f in enumerate(a.audio):
        raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
        segs,_=m.transcribe(np.frombuffer(raw,np.int16).astype(np.float32)/32768,beam_size=1,vad_filter=True,word_timestamps=True,language=T.get('lang'))
        aw=[];at=[];dur=0
        for s in segs:
            dur=s.end
            for w in s.words:
                n=norm(w.word)
                if n: aw.append(n);at.append(w.start)
        cand=[k for k in keys if k not in done];tw=[];own=[]
        for ci,(si,pi) in enumerate(cand):
            for w in T['secs'][si]['p'][pi].split():
                n=norm(w)
                if n: tw.append(n);own.append(ci)
        mt={}
        for x,y,sz in difflib.SequenceMatcher(None,tw,aw,autojunk=False).get_matching_blocks():
            for d in range(sz): mt[x+d]=y+d
        starts={}
        for ci in range(len(cand)):
            idx=[x for x,o in enumerate(own) if o==ci];hit=[x for x in idx if x in mt]
            if idx and len(hit)/len(idx)>=0.5: starts[ci]=max(0,round(at[mt[hit[0]]]-(hit[0]-idx[0])*0.35-0.2,2))
        ks=sorted(starts)
        for n,ci in enumerate(ks):
            end=starts[ks[n+1]] if n+1<len(ks) else round(dur+0.5,2)
            si,pi=cand[ci];para[f'{si}|{pi}']=[tr,starts[ci],end];done.add(cand[ci])
        tracks.append({'src':os.path.basename(f),'title':os.path.splitext(os.path.basename(f))[0]})
        print(f,len(ks),'paragraphs aligned',file=sys.stderr)
    json.dump({'text':T['id'],'tracks':tracks,'para':para},open(a.o,'w',encoding='utf-8'),ensure_ascii=False)
    print(a.o,len(para),'of',len(keys),'paragraphs have audio')

p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);sp=p.add_subparsers(dest='cmd',required=True)
t=sp.add_parser('text');t.add_argument('src');t.add_argument('--id',required=True);t.add_argument('--title',required=True);t.add_argument('--lang',default='en');t.add_argument('--source');t.add_argument('-o',required=True)
al=sp.add_parser('align');al.add_argument('text');al.add_argument('audio',nargs='+');al.add_argument('--model',default='base.en');al.add_argument('-o',required=True)
a=p.parse_args();{'text':cmd_text,'align':cmd_align}[a.cmd](a)
