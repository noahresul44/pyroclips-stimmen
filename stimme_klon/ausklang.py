import soundfile as sf, numpy as np, sys
a,sr=sf.read(sys.argv[1],dtype='float32'); a=a.copy(); fr=int(.005*sr)
def env(x): return 20*np.log10(np.array([np.sqrt((x[i:i+fr]**2).mean()) for i in range(0,len(x)-fr,fr)])+1e-7)
db=env(a); idx=np.where(((db[1:]-db[:-1])<-25)&(db[:-1]>-45))[0]
n=int(.03*sr); L=int(.06*sr)
for j in idx:
    i=(j+1)*fr  # Beginn des Abfalls
    src=a[i-n:i][::-1].copy()
    zcr=(np.diff(np.sign(src))!=0).mean()*sr/2
    if zcr>2500:
        seg=a[i-n:i]*np.hanning(n); M=np.abs(np.fft.rfft(seg,L))
        rng=np.random.default_rng(int(i)); noise=np.fft.irfft(M*np.exp(1j*rng.uniform(0,2*np.pi,len(M))),L).astype(np.float32)
        noise*=np.sqrt((a[i-int(.01*sr):i]**2).mean())/ (np.sqrt((noise[:int(.01*sr)]**2).mean())+1e-9)
        noise*=np.exp(-np.linspace(0,5.8,L)); a[i:i+L]+=noise[:len(a)-i]; print('Zischlaut-Ausklang bei %.2fs'%(i/sr)); continue
    reps=int(np.ceil(L/n)); tail=np.concatenate([src if k%2==0 else src[::-1] for k in range(reps)])[:L]
    tail*=np.exp(-np.linspace(0,6.9,L))  # auf ca. -60 dB in 90 ms
    tail*=np.hanning(2*int(.004*sr))[int(.004*sr):].tolist()+[1]*0 if False else 1
    a[i:i+L]+=tail[:len(a)-i]
sf.write(sys.argv[2],a,sr)
db2=env(a); print('harte Abbrueche vorher',len(idx),'nachher',int((((db2[1:]-db2[:-1])<-25)&(db2[:-1]>-45)).sum()))
