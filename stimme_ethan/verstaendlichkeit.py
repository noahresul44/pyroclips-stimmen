# Verstaendlichkeit unter Musik: Stimme + Ethans Musik-Stem bei mehreren SNR, strenger Erkenner, Wortgenauigkeit
import sys; sys.path.insert(0,'stimme_ethan'); import strict, numpy as np
T="In my town. Every shadow is an animal. Even the mayor's. He says his shadow is an eagle. It's a chicken. Grandpa's shadow is a turtle. It's still catching up from last Tuesday."
mus=strict.load('ethan/stem1.wav')
def acc(p):
    v=strict.load(p); r=[]
    for snr in (-8,-10,-12,-14):
        for off in (5,40,75):
            m=mus[int(off*16000):int(off*16000)+len(v)]
            vs=np.sqrt((v[np.abs(v)>1e-4]**2).mean()); ms=np.sqrt((m**2).mean())
            x=v+m*(vs/ms)*10**(-snr/20); x=x/np.abs(x).max()*0.9
            st=strict._r.create_stream(); st.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),x.astype(np.float32),np.zeros(8000,np.float32)])); strict._r.decode_stream(st)
            hw=strict.words(st.result.text); w=strict.words(T)
            import difflib; r.append(sum(b.size for b in difflib.SequenceMatcher(None,w,hw).get_matching_blocks())/len(w))
    return np.array(r).reshape(4,3).mean(1)
for p in sys.argv[1:]:
    a=acc(p); print(f'{p:24s} -8 {a[0]:.2f} -10 {a[1]:.2f} -12 {a[2]:.2f} -14 {a[3]:.2f}  Mittel {a.mean():.3f}',flush=True)
