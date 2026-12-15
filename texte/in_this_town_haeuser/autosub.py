import sys, os, re, difflib
sys.path.insert(0,'.')
import numpy as np, soundfile as sf
src=open('haus/gen3.py').read().split('sp=float(sys.argv[1])')[0]; exec(src)
from r14pick import info
from haus.chunks import C
NUM={'300':'threehundred','98':'ninetyeight','99':'ninetynine','100':'onehundred','8':'eight','1':'one','2':'two','4':'four','12':'midnight','mrs':'missus'}
def norm(t): return ''.join(NUM.get(x,x) for x in re.findall(r"[a-z0-9']+",t.lower().replace('-',' ')))
def split(t):
    parts=re.findall(r'[^.?!:]+[.?!:]',t)
    return [(p.strip(), .40 if p.strip().endswith(':') else .33) for p in parts]
def ok(p,text):
    d=info(p); a,sr=sf.read(p,dtype='float32'); fr=int(.005*sr)
    db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7); nz=np.where(db>-60)[0]
    air=len(a)/sr-(nz[-1]+1)*fr/sr
    special='Slurrrp' in text
    e,g=norm(text),norm(d['txt'])
    m=1.0 if special else difflib.SequenceMatcher(None,e,g).ratio()
    last=re.findall(r"[a-z']+",text.lower())[-1]
    strict=int((((db[1:]-db[:-1])<-20)&(db[:-1]>-52)).sum())
    good=strict==0 and d['n_cut']==0 and d['endlvl']<=-55 and air>=0.02 and m>=0.88 and len(g)<=len(e)+3 and (special or last in d['txt'].lower() or m>=0.99)
    return good,d['sim'],f"c{d['n_cut']} e{d['endlvl']} m{m:.2f} '{d['txt']}'"
def make(t,k,p):
    short=len(t.split())<=2
    c=s.GenerationConfig(); c.reference_audio=P.tolist(); c.reference_sample_rate=PSR; c.reference_text=PT; c.speed=0.8 if short else 1.0; c.num_steps=16
    fl='' if short else FILL
    ph_=phfix(t+fl)
    if not short: ph_=ph_.replace(',','')
    c.tokens=[zvlib.ph(PT),[x for x in ph_ if x in zvlib.vocab]]
    a=np.array(zvlib.tts('distill',3.0).generate(t+fl,c).samples,dtype=np.float32)
    b=a if short else cut_before_filler(a,24000)
    sf.write(p,b if b is not None else np.zeros(100,np.float32),24000)
ids=[int(x) for x in sys.argv[1].split(',')]; N=int(sys.argv[2])
for i in ids:
    parts=[]; subs=split(C[i][0])
    for j,(t,gap) in enumerate(subs):
        best=None
        bp=f'haus/sub/BEST_{i}{chr(97+j)}.wav'
        if os.path.exists(bp): best=(1.0,bp); print(i,chr(97+j),'BEST')
        for k in ([] if best else range(N)):
            p=f'haus/sub/c{i:02d}{chr(97+j)}_{k}.wav'
            if not os.path.exists(p): make(t,k,p)
            if os.path.getsize(p)<1000: print(i,chr(97+j),k,'kein Schnitt'); continue
            g,sm,desc=ok(p,t); print(i,chr(97+j),k,'OK' if g else '--',desc,flush=True)
            if g: best=(sm,p); break
        if best is None: print(i,chr(97+j),'KEIN guter Take'); parts=None; break
        a,sr=sf.read(best[1],dtype='float32'); fr=int(.005*sr)
        db=20*np.log10(np.array([np.sqrt((a[x:x+fr]**2).mean()) for x in range(0,len(a)-fr,fr)])+1e-7); nz=np.where(db>-60)[0]
        seg=a[nz[0]*fr:min(len(a),(nz[-1]+1)*fr+int(.02*sr))]
        parts+=[seg]+([np.zeros(int(gap*sr),np.float32)] if j<len(subs)-1 else [])
    if parts: sf.write(f'haus/g/c{i:02d}_m100_0.wav',np.concatenate([np.zeros(int(.05*24000),np.float32)]+parts+[np.zeros(int(.1*24000),np.float32)]),24000); print(i,'zusammengesetzt',flush=True)
