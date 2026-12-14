import sys, os, json, re, difflib
sys.path.insert(0,'.')
import numpy as np, soundfile as sf
src=open('brief/gen3.py').read().split('sp=float(sys.argv[1])')[0]; exec(src)
from r14pick import info
SUB={3:[("On the front, it just says:",.25),("To the bravest kid in town.",0)],
15:[("On day one, I ate the school meatloaf.",.35),("Twice.",.35),("The cook cried.",0)],
16:[("On day two, I petted Missus Grumble's cat.",.35),("The cat cried.",0)],
20:[("My hands were shaking.",.45),("Rrrrip!",0)],
21:[("And there, in wobbly old handwriting, it said:",0)],
23:[("He lives behind the hill.",.35),("Love, Joe.",.30),("Age nine.",0)],
25:[("Right then, it was noon.",.35),("The thunder came.",0)],
36:[("It says: Thanks, kid.",.30),("Same time tomorrow?",0)]}
NOC={(15,0),(16,0),(21,0),(23,1),(36,0)}
NOFILL={(20,1),(15,1),(23,1),(23,2)}
NUM={'9':'nine','mrs':'missus'}
def norm(t): return [NUM.get(x,x) for x in re.findall(r"[a-z0-9']+",t.lower().replace('-',' '))]
def ok(p,text):
    d=info(p); a,sr=sf.read(p,dtype='float32'); fr=int(.005*sr)
    db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7); nz=np.where(db>-60)[0]
    air=len(a)/sr-(nz[-1]+1)*fr/sr
    m=1.0 if 'Rrrrip' in text else difflib.SequenceMatcher(None,norm(text),norm(d['txt'])).ratio()
    good=d['n_cut']==0 and d['endlvl']<=-55 and air>=0.02 and m>=0.85 and ('Rrrrip' in text or norm(text)[-1] in norm(d['txt'])[-2:]) and len(norm(d['txt']))<=len(norm(text))+ (1 if 'Rrrrip' in text else 0)
    return good,d['sim'],f"c{d['n_cut']} e{d['endlvl']} m{m:.2f} '{d['txt']}'"
ids=[int(x) for x in sys.argv[1].split(',')]; N=int(sys.argv[2])
for i in ids:
    parts=[]
    for j,(t,gap) in enumerate(SUB[i]):
        best=None
        for k in range(N):
            p=f'brief/sub/c{i:02d}{chr(97+j)}_{k}.wav'
            if not os.path.exists(p):
                c=s.GenerationConfig(); c.reference_audio=P.tolist(); c.reference_sample_rate=PSR; c.reference_text=PT; c.speed=1.0; c.num_steps=16
                fl='' if (i,j) in NOFILL else FILL
                if (i,j) in NOFILL: c.speed=0.8
                ph_=phfix(t+fl)
                if (i,j) in NOC: ph_=ph_.replace(',','').replace(':','')
                c.tokens=[zvlib.ph(PT),[x for x in ph_ if x in zvlib.vocab]]
                a=np.array(zvlib.tts('distill',3.0).generate(t+fl,c).samples,dtype=np.float32)
                b=a if (i,j) in NOFILL else cut_before_filler(a,24000)
                if b is None: sf.write(p,np.zeros(100,np.float32),24000); print(i,j,k,'kein Schnitt'); continue
                sf.write(p,b,24000)
            if os.path.getsize(p)<1000: continue
            g,sm,desc=ok(p,t); print(i,chr(97+j),k,'OK' if g else '--',desc,flush=True)
            if g and (best is None or sm>best[0]): best=(sm,p)
            if g: break
        if best is None: print(i,chr(97+j),'KEIN guter Take'); parts=None; break
        a,sr=sf.read(best[1],dtype='float32'); fr=int(.005*sr)
        db=20*np.log10(np.array([np.sqrt((a[x:x+fr]**2).mean()) for x in range(0,len(a)-fr,fr)])+1e-7); nz=np.where(db>-60)[0]
        seg=a[nz[0]*fr:min(len(a),(nz[-1]+1)*fr+int(.02*sr))]
        parts+= [seg,np.zeros(int(gap*sr),np.float32)]
    if parts: sf.write(f'brief/g/c{i:02d}_m100_0.wav',np.concatenate([np.zeros(int(.05*24000),np.float32)]+parts+[np.zeros(int(.1*24000),np.float32)]),24000); print(i,'zusammengesetzt')
