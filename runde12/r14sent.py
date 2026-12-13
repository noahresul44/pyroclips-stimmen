import sys, zvlib, soundfile as sf, numpy as np, sherpa_onnx as s
G=["Have you ever heard a phone ring in a house where nobody lives?",
"Every evening at seven, the old Miller house rang. Once. Then silence.",
"So last Friday, I climbed the fence, walked up the porch, and pushed the door open.",
"The phone was on the floor, and it was still warm.",
"I picked it up, and a voice whispered my name.",
"Then it said: Don't turn around."]
def phfix(t):
    p=zvlib._k.tokenizer.phonemize(t,'en-us')
    return p.replace('lˈaɪvz','lˈɪvz').replace('ɔnðə','ɔn ðə').replace('hæv juː','hˈæv jˌuː')
def gen(out,text,steps=16,prompt='pr/C'):
    p,psr=sf.read(prompt+'.wav',dtype='float32'); pt=open(prompt+'.txt').read().strip()
    c=s.GenerationConfig(); c.reference_audio=p.tolist(); c.reference_sample_rate=psr; c.reference_text=pt; c.speed=1.0; c.num_steps=steps
    c.tokens=[zvlib.ph(pt),[x for x in phfix(text) if x in zvlib.vocab]]
    a=zvlib.tts('distill',3.0).generate(text,c); sf.write(out,np.array(a.samples),a.sample_rate)
if __name__=='__main__':
    n=int(sys.argv[1]); start=int(sys.argv[2]) if len(sys.argv)>2 else 0
    for gi,t in enumerate(G):
        print(gi,phfix(t),flush=True)
        for i in range(start,start+n): gen(f'r14/g/g{gi}_{i}.wav',t)
