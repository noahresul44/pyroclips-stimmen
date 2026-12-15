import sys, glob, re, json, difflib, numpy as np, soundfile as sf
sys.path.insert(0,'.')
from r14pick import info
from haus.chunks import C
NUM={'300':'threehundred','98':'ninetyeight','99':'ninetynine','100':'onehundred','8':'eight','1':'one','2':'two','4':'four','12':'midnight','60':'sixty','9':'nine','mr':'mister','mrs':'missus','1':'one','2':'two','3':'three','12':'twelve'}
def norm(t):
    t=t.lower().replace("’","'").replace('-',' ')
    w=re.findall(r"[a-z0-9']+",t); return [NUM.get(x,x) for x in w]
def air(p):
    a,sr=sf.read(p,dtype='float32'); fr=int(.005*sr)
    db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7)
    nz=np.where(db>-60)[0]; return len(a)/sr-(nz[-1]+1)*fr/sr
cache='haus/pick.json'
try: R=json.load(open(cache))
except Exception: R={}
for p in sorted(glob.glob('haus/g/c*_[sfm]*_*.wav')):
    k=p.split('/')[-1]
    if k in R: continue
    i=int(k[1:3]); d=info(p); d['air']=round(air(p),3)
    exp=norm(C[i][0]); got=norm(d['txt']); ex=[w for w in exp if w not in ('rrrrip','slurrrp')]; gt=[w for w in got if i!=19 or not w.startswith('r') or w in ex]
    d['match']=round(difflib.SequenceMatcher(None,''.join(ex),''.join(gt)).ratio(),3); d['extra']=max(0,len(''.join(got))-len(''.join(exp))-3)
    d={k2:(int(v) if isinstance(v,np.integer) else float(v) if isinstance(v,np.floating) else v) for k2,v in d.items()}
    d['ok']= bool((i==-1 and 'slurp' in d['txt'].lower() and d['n_cut']==0 and d['air']>=0.02) or (d['n_cut']==0 and d['endlvl']<=-55 and d['air']>=0.02 and d['match']>=0.9 and d['extra']==0))
    R[k]=d; json.dump(R,open(cache,'w'),indent=0)
best={}
for i in range(len(C)):
    ks=[k for k in R if int(k[1:3])==i]
    ok=[k for k in ks if R[k]['ok']]
    if ok: best[i]=max(ok,key=lambda k:R[k]['sim'])
    print(f"{i:02d} {'OK ' if ok else '---'} {best.get(i,'')}  "+'  '.join(f"{k[4:-4]}:{'+' if R[k]['ok'] else '-'}c{R[k]['n_cut']} e{R[k]['endlvl']} a{R[k]['air']:.2f} m{R[k]['match']}" for k in sorted(ks)))
json.dump({str(k):v for k,v in best.items()},open('haus/best.json','w'))
print('fehlend:',','.join(str(i) for i in range(len(C)) if i not in best))
