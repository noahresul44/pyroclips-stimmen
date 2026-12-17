# Natuerlicher Ausklang: wo ein Wort abrupt in eine Pause abbricht (Modell schneidet das Wortende ab),
# wird das Wortende periodisch fortgesetzt und weich ausgeblendet, statt es vorher wegzublenden.
import numpy as np, soundfile as sf, sys
def env_db(a,sr,ms=2):
    fr=int(ms/1000*sr); n=len(a)//fr
    return 20*np.log10(np.sqrt((a[:n*fr].reshape(n,fr)**2).mean(1))+1e-7),fr
def period(seg,sr):
    seg=seg-seg.mean(); lo,hi=int(sr/400),int(sr/70)
    c=np.correlate(seg,seg,'full')[len(seg)-1:]; c/=c[0]+1e-12
    k=lo+int(np.argmax(c[lo:hi])); return k,c[k]
def fix(a,sr,maxext=0.09,report=False,lvl=-38,drop=30,mingap=0.04):
    a=a.copy(); db,fr=env_db(a,sr); out=[]; i=1
    while i<len(db)-20:
        # abrupt: von Sprachpegel um >=30 dB in <=8 ms, danach >=40 ms Stille (<-55 dB) = Pause, kein Plosiv
        if db[i-1]>lvl and db[i-1]-db[i:i+4].min()>=drop:
            k=i+int(np.argmin(db[i:i+4])); sil=k
            while sil<len(db) and db[sil]<-55: sil+=1
            gap=(sil-k)*fr/sr
            if gap>=mingap:
                s0=(i-1)*fr; pk=np.abs(a[max(0,s0-int(.02*sr)):s0]).max()
                env=np.convolve(np.abs(a[s0:k*fr+fr]),np.ones(int(.001*sr)),'same')/int(.001*sr)
                n0=s0+int(np.argmax(env<0.05*pk)) if (env<0.05*pk).any() else k*fr
                E=int(min(maxext,0.7*gap)*sr)
                T,conf=period(a[n0-int(.03*sr):n0],sr); voiced=conf>0.45
                src=a[n0-T:n0] if voiced else a[n0-int(.012*sr):n0]
                L=len(src); reps=int(np.ceil(E/L))+1
                if voiced: ext=np.tile(src,reps)[:E]
                else:
                    rng=np.random.default_rng(0); ext=np.concatenate([src[rng.permutation(L)] if r%2 else src[::-1] for r in range(reps)])[:E]
                t=np.arange(E)/sr; y=ext*np.exp(-t/(E/sr/4.5))   # bis ca. -40 dB
                z=np.zeros_like(y); acc=0.0
                for q in range(E):  # Ausklang wird dunkler, wie bei echter Stimme
                    al=0.15+0.85*np.exp(-q/(E/3)); acc=acc+al*(y[q]-acc); z[q]=acc
                a[n0:n0+E]=z+a[n0:n0+E]*0.0
                out.append((round(n0/sr,2),round(gap,2),'stimmhaft' if voiced else 'rauschen'))
                i=sil; continue
        i+=1
    return (a,out) if report else a
if __name__=='__main__':
    a,sr=sf.read(sys.argv[1],dtype='float32'); b,o=fix(a,sr,report=True); sf.write(sys.argv[2],b,sr); print(o)
