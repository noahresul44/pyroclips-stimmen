import sys, sherpa_onnx as s, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('m/kokoro-v1.0.onnx','m/voices-v1.0.bin')
d='zv/sherpa-onnx-zipvoice-distill-zh-en-emilia/'
vocab={l.split('\t')[0] for l in open(d+'tokens.txt',encoding='utf8').read().split('\n') if '\t' in l}
def ph(t):
    p=k.tokenizer.phonemize(t,'en-us'); miss={c for c in p if c not in vocab}
    if miss: print('fehlend',miss,file=sys.stderr)
    return [c for c in p if c in vocab]
cfg=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(zipvoice=s.OfflineTtsZipvoiceModelConfig(tokens=d+'tokens.txt',encoder=d+'text_encoder.onnx',decoder=d+'fm_decoder.onnx',vocoder='zv/vocos_24khz.onnx'),num_threads=4))
tts=s.OfflineTts(cfg)
p,psr=sf.read(sys.argv[5] if len(sys.argv)>5 else 'prompt.wav',dtype='float32')
pt=open(sys.argv[6] if len(sys.argv)>6 else 'prompt.txt').read().strip()
g=s.GenerationConfig(); g.reference_audio=p.tolist(); g.reference_sample_rate=psr; g.reference_text=pt
g.speed=float(sys.argv[3]); g.num_steps=int(sys.argv[4]); g.tokens=[ph(pt),ph(sys.argv[2])]
a=tts.generate(sys.argv[2],g)
sf.write(sys.argv[1],np.array(a.samples),a.sample_rate); print(sys.argv[1],round(len(a.samples)/a.sample_rate,2))
