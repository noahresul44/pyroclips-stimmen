import soundfile as sf, numpy as np, sys
src,out=sys.argv[1],sys.argv[2]
a,sr=sf.read(src,dtype='float32')
# (Gap-Ende = Einsatz des naechsten Worts, Zielpause gesamt)
gaps=[((2.54,2.71),0.45),((4.86,4.95),0.35),((5.19,5.30),0.35),((5.87,6.03),0.50),((9.77,9.82),0.40),((12.14,12.19),0.40),((13.84,13.92),0.35)]
fr=int(.005*sr)
def quietest(s,e):
    best=None
    for i in range(int(s*sr),int(e*sr)-fr,fr//2):
        v=np.sqrt((a[i:i+fr]**2).mean())
        if best is None or v<best[0]: best=(v,i)
    return best[1]+fr//2
parts=[];prev=0;fade=int(.03*sr)
for (s,e),target in gaps:
    c=quietest(s+0.5*(e-s),e-0.005); add=max(target-(e-s),0)
    seg=a[prev:c].copy(); seg[-fade:]*=np.linspace(1,0,fade)**2
    parts.append(seg); parts.append(np.zeros(int(add*sr),dtype=np.float32)); prev=c
    nxt=a[c:c+fade].copy()
    a[c:c+fade]=nxt*np.linspace(0,1,fade)**2
    print(f'Pause bei {c/sr:.3f}s: {e-s:.2f}s -> {target:.2f}s, Pegel am Schnitt {20*np.log10(abs(a[c-fr:c+fr]).max()+1e-9):.0f} dBFS')
parts.append(a[prev:]); b=np.concatenate(parts); sf.write(out,b,sr); print('Laenge',round(len(b)/sr,2))
