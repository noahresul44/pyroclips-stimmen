import sherpa_onnx as s, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
_k=Kokoro('m/kokoro-v1.0.onnx','m/voices-v1.0.bin')
M={'distill':'zv/sherpa-onnx-zipvoice-distill-zh-en-emilia/','full':'zv/sherpa-onnx-zipvoice-zh-en-emilia/'}
_t={}
def tts(m,g):
    key=(m,g)
    if key not in _t:
        d=M[m]; _t[key]=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(zipvoice=s.OfflineTtsZipvoiceModelConfig(tokens=d+'tokens.txt',encoder=d+'text_encoder.onnx',decoder=d+'fm_decoder.onnx',vocoder='zv/vocos_24khz.onnx',guidance_scale=g),num_threads=8)))
    return _t[key]
vocab={l.split('\t')[0] for l in open(M['full']+'tokens.txt',encoding='utf8').read().split('\n') if '\t' in l}
def ph(t): return [c for c in _k.tokenizer.phonemize(t,'en-us') if c in vocab]
def gen(out,text,m='distill',g=3.0,steps=8,prompt='pr/B',speed=1.0):
    p,psr=sf.read(prompt+'.wav',dtype='float32'); pt=open(prompt+'.txt').read().strip()
    c=s.GenerationConfig(); c.reference_audio=p.tolist(); c.reference_sample_rate=psr; c.reference_text=pt; c.speed=speed; c.num_steps=steps; c.tokens=[ph(pt),ph(text)]
    a=tts(m,g).generate(text,c); sf.write(out,np.array(a.samples),a.sample_rate); return len(a.samples)/a.sample_rate
