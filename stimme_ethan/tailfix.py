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
def _stretch(seg,sr,f):
    import parselmouth
    from parselmouth.praat import call
    snd=parselmouth.Sound(seg.astype(float),sr); man=call(snd,'To Manipulation',0.005,75,400)
    dt=call('Create DurationTier','d',0,snd.duration); call(dt,'Add point',0,f); call([dt,man],'Replace duration tier')
    return np.array(call(man,'Get resynthesis (overlap-add)').values[0],dtype=np.float32)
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
                # natuerlicher Ausklang per PSOLA-Dehnung des echten Wortendes (keine kuenstliche Periodenschleife,
                # die klang als roboterhafter Nachklang): letzte 50 ms werden gedehnt und klingen weich aus
                W=int(.05*sr); src=a[n0-W:n0]
                ext=_stretch(src,sr,(W+E)/W)[:W+E]
                env=np.ones(len(ext)); t=np.arange(len(ext)-W)/sr; env[W:]=np.exp(-t/(max(t[-1],1e-3)/4.5)) if len(t) else 1
                ext=ext*env; cf=int(.008*sr); ext[:cf]=a[n0-W:n0-W+cf]*np.linspace(1,0,cf)+ext[:cf]*np.linspace(0,1,cf)
                a[n0-W:n0-W+len(ext)]=ext; voiced=True
                out.append((round(n0/sr,2),round(gap,2),'stimmhaft' if voiced else 'rauschen'))
                i=sil; continue
        i+=1
    return (a,out) if report else a
if __name__=='__main__':
    a,sr=sf.read(sys.argv[1],dtype='float32'); b,o=fix(a,sr,report=True); sf.write(sys.argv[2],b,sr); print(o)

def cleanpauses(a,sr,thr=-48,keep_after=0.09,keep_before=0.03,minlen=0.08,report=False):
    """Pausen sauber machen: in jeder Pause (Pegel < thr dBFS, mind. minlen) bleiben nur der Ausklang des
    vorigen Wortes (keep_after, weich ausgeblendet) und der Ansatz des naechsten (keep_before, weich eingeblendet);
    dazwischen echte Stille. Entfernt Rausch-, Klick- und Atemreste des Modells, die nach der Lautheits-Anhebung hoerbar waeren."""
    a=a.copy(); fr=int(.005*sr); n=len(a)//fr
    db=20*np.log10(np.sqrt((a[:n*fr].reshape(n,fr)**2).mean(1))+1e-9)
    db=np.convolve(db,np.ones(3)/3,'same'); s=db<thr; i=0; out=[]
    while i<n:
        if s[i]:
            j=i
            while j<n and s[j]: j+=1
            if (j-i)*fr>=minlen*sr:
                z0=i*fr+(int(keep_after*sr) if i>0 else 0); z1=j*fr-(int(keep_before*sr) if j<n else 0)
                if z1>z0:
                    fo=min(int(.03*sr),z0-i*fr) if i>0 else 0
                    if fo>0: a[z0-fo:z0]*=np.linspace(1,0,fo)**2
                    a[z0:z1]=0
                    fi=min(int(.01*sr),len(a)-z1)
                    if j<n and fi>0: a[z1:z1+fi]*=np.linspace(0,1,fi)
                    out.append((round(z0/sr,2),round(z1/sr,2)))
            i=j
        else: i+=1
    return (a,out) if report else a

# Rest des Hilfsworts ('And so.') nach dem Satzende erkennen: kurze Insel nach >=0,18 s Stille
def tail_island(a,sr,mingap=0.18,maxisl=0.3):
    fr=int(.01*sr); db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-9)
    sp=np.where(db>-45)[0]
    if len(sp)<2: return None
    # letzte Insel
    end=sp[-1]; k=len(sp)-1
    while k>0 and sp[k]-sp[k-1]<=int(mingap*100): k-=1
    if k==0: return None
    isl=(end-sp[k]+1)/100; gap=(sp[k]-sp[k-1])/100
    return (sp[k-1]+1)*fr if isl<=maxisl else None
def cut_island(a,sr):
    c=tail_island(a,sr)
    if c is None: return a
    b=a[:c].copy(); n=min(int(.02*sr),len(b)); b[-n:]*=np.linspace(1,0,n); return b
