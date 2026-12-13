import soundfile as sf, numpy as np
from r14seg import segs
takes=['g0_2','g1_s90_1','g2_s90_1','g3_0','g4_s90_0','g5_s80_2']
gaps=[0.40,0.40,0.35,0.35,0.30]   # Stille zwischen Saetzen (letzte Stimme -> naechste Stimme)
CAP=0.40                          # interne Pausen hoechstens so lang (nur digitale Stille wird gekuerzt)
out=[]; sr0=None; info=[]
for k,t in enumerate(takes):
    a,sr=sf.read(f'r14/g/{t}.wav',dtype='float32'); sr0=sr; fr=int(.005*sr)
    db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7)
    nz=np.where(db>-60)[0]; s=nz[0]*fr; e=min(len(a),(nz[-1]+1)*fr)
    seg=a[s:e]
    # interne Pausen kuerzen: nur innerhalb digitaler Stille (<-60 dB), Schnitt mitten in der Stille
    for ps,pe in reversed([(x-s/sr,y-s/sr) for x,y in segs(f'r14/g/{t}.wav',0.08) if x*sr>s and y*sr<e]):
        L=pe-ps
        if L>CAP:
            m=int((ps+L/2)*sr); cut=int((L-CAP)*sr); seg=np.concatenate([seg[:m-cut//2],seg[m-cut//2+cut:]])
            info.append(f'{t}: Pause {L:.2f}s -> {CAP}s')
    out.append(seg)
    if k<len(gaps): out.append(np.zeros(int(gaps[k]*sr),np.float32))
y=np.concatenate(out); sf.write('r14/asm.wav',y,sr0); print('\n'.join(info)); print('Sprachdauer',round(len(y)/sr0,2))
