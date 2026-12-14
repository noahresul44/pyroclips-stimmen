import sys, os
sys.path.insert(0,'.')
import zvlib, soundfile as sf, numpy as np, sherpa_onnx as s
from brief.chunks import C
def phfix(t):
    p=zvlib._k.tokenizer.phonemize(t,'en-us')
    return p.replace('lˈaɪvz','lˈɪvz').replace('ɔnðə','ɔn ðə').replace('ˌɑːɹɹˌɑːɹɹˈɑːɹɹˈɪp','ɹɹɹɹˈɪp')
P,PSR=sf.read('pr/C.wav',dtype='float32'); PT=open('pr/C.txt').read().strip()
def gen(out,text,speed):
    c=s.GenerationConfig(); c.reference_audio=P.tolist(); c.reference_sample_rate=PSR; c.reference_text=PT; c.speed=speed; c.num_steps=16
    c.tokens=[zvlib.ph(PT),[x for x in phfix(text) if x in zvlib.vocab]]
    a=zvlib.tts('distill',3.0).generate(text,c); sf.write(out+'.tmp.wav',np.array(a.samples),a.sample_rate); os.replace(out+'.tmp.wav',out)
# Aufruf: gen.py speed take_ids [chunk_ids]
sp=float(sys.argv[1]); takes=[int(x) for x in sys.argv[2].split(',')]
ids=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(C))
for t in takes:
    for i in ids:
        out=f'brief/g/c{i:02d}_s{int(sp*100)}_{t}.wav'
        if os.path.exists(out): continue
        gen(out,C[i][0],sp); print(out,flush=True)
