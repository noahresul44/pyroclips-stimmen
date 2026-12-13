import sys, r14sent, soundfile as sf, numpy as np, sherpa_onnx as s, zvlib
def gen(out,text,speed,steps=16,prompt='pr/C'):
    p,psr=sf.read(prompt+'.wav',dtype='float32'); pt=open(prompt+'.txt').read().strip()
    c=s.GenerationConfig(); c.reference_audio=p.tolist(); c.reference_sample_rate=psr; c.reference_text=pt; c.speed=speed; c.num_steps=steps
    c.tokens=[zvlib.ph(pt),[x for x in r14sent.phfix(text) if x in zvlib.vocab]]
    a=zvlib.tts('distill',3.0).generate(text,c); sf.write(out,np.array(a.samples),a.sample_rate)
for job in sys.argv[1:]:
    g,sp,n=job.split(':'); g=int(g); sp=float(sp)
    for i in range(int(n)): gen(f'r14/g/g{g}_s{int(sp*100)}_{i}.wav',r14sent.G[g],sp); print(g,sp,i,flush=True)
