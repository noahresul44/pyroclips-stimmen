import sys, numpy as np, soundfile as sf
def segs(p,mind=0.10):
    a,sr=sf.read(p,dtype='float32'); fr=int(.005*sr)
    db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7)
    sil=db<-60; out=[]; i=0; start=None
    while i<len(sil):
        if sil[i]:
            j=i
            while j<len(sil) and sil[j]: j+=1
            if (j-i)*fr/sr>=mind: out.append((i*fr/sr,j*fr/sr))
            i=j
        else: i+=1
    return out
for p in sys.argv[1:]:
    print(p, [(round(s,2),round(e,2)) for s,e in segs(p)])
