import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'.')
from r14seg import segs
from fluss.chunks import C
best={int(k):v for k,v in json.load(open('fluss/best.json')).items()}
CAP=0.50; out=[]; info=[]; marks=[]; t=0.30
out.append(np.zeros(int(.30*24000),np.float32))
for i,(txt,gap) in enumerate(C):
    p='fluss/g/'+best[i]; a,sr=sf.read(p,dtype='float32'); fr=int(.005*sr)
    db=20*np.log10(np.array([np.sqrt((a[j:j+fr]**2).mean()) for j in range(0,len(a)-fr,fr)])+1e-7)
    nz=np.where(db>-60)[0]; s=nz[0]*fr; e=min(len(a),(nz[-1]+1)*fr+int(.02*sr))
    seg=a[s:e]
    for ps,pe in reversed([(x-s/sr,y-s/sr) for x,y in segs(p,0.08) if x*sr>s and y*sr<e]):
        L=pe-ps
        if L>CAP:
            m=int((ps+L/2)*sr); cut=int((L-CAP)*sr); seg=np.concatenate([seg[:m-cut//2],seg[m-cut//2+cut:]]); info.append(f'{i}: Pause {L:.2f}->{CAP}')
    marks.append((round(t,2),txt)); t+=len(seg)/sr+gap
    out.append(seg); out.append(np.zeros(int(gap*sr),np.float32))
out.append(np.zeros(int(.5*sr),np.float32))
y=np.concatenate(out); sf.write('fluss/asm.wav',y,sr)
open('fluss/zeiten.txt','w').write('\n'.join(f'{a:7.2f}s  {b}' for a,b in marks))
print('\n'.join(info)); print('Dauer',round(len(y)/sr,2))
