import sys, os
sys.path.insert(0,'.')
import zvlib, soundfile as sf, numpy as np, sherpa_onnx as s
src=open('brief/gen.py').read().split('# Aufruf')[0]; exec(src)
FILL=' And so.'
def cut_before_filler(a,sr):
    fr=int(.005*sr); db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7)
    sil=db<-60; gaps=[]; i=0
    while i<len(sil):
        if sil[i]:
            j=i
            while j<len(sil) and sil[j]: j+=1
            if (j-i)*fr/sr>=0.06: gaps.append((i,j))
            i=j
        else: i+=1
    gaps=[g for g in gaps if g[0]*fr/sr>0.5 and g[1]<len(sil)]  # nicht Anfang, nicht Dateiende
    if not gaps: return None
    i,j=gaps[-1]
    if len(a)/sr-j*fr/sr>1.2 or len(a)/sr-j*fr/sr<0.25: return None  # Fueller muss kurz sein
    return a[:i*fr+int(.03*sr)]
def gen3(out,text,speed):
    c=s.GenerationConfig(); c.reference_audio=P.tolist(); c.reference_sample_rate=PSR; c.reference_text=PT; c.speed=speed; c.num_steps=16
    c.tokens=[zvlib.ph(PT),[x for x in phfix(text+FILL) if x in zvlib.vocab]]
    a=zvlib.tts('distill',3.0).generate(text+FILL,c); a=np.array(a.samples,dtype=np.float32); sr=24000
    b=cut_before_filler(a,sr)
    sf.write(out.replace('brief/g/','brief/full/').replace('.wav','.full.wav'),a,sr)
    if b is not None: sf.write(out+'.tmp.wav',b,sr); os.replace(out+'.tmp.wav',out)
    return b is not None
sp=float(sys.argv[1]); takes=[int(x) for x in sys.argv[2].split(',')]; ids=[int(x) for x in sys.argv[3].split(',')]
for t in takes:
    for i in ids:
        out=f'brief/g/c{i:02d}_f{int(sp*100)}_{t}.wav'
        if os.path.exists(out) or os.path.exists(out.replace('brief/g/','brief/full/').replace('.wav','.full.wav')): continue
        print(out,gen3(out,C[i][0],sp),flush=True)
