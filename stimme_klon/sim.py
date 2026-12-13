import sys, sherpa_onnx as s, soundfile as sf, numpy as np, subprocess
cfg=s.SpeakerEmbeddingExtractorConfig(model='spk/wespeaker_en_voxceleb_resnet34.onnx',num_threads=4)
ex=s.SpeakerEmbeddingExtractor(cfg)
def load(p):
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ac','1','-ar','16000','_sim.wav'],check=True)
    a,_=sf.read('_sim.wav',dtype='float32'); return a
def emb(a):
    st=ex.create_stream(); st.accept_waveform(16000,a); st.input_finished(); e=np.array(ex.compute(st)); return e/np.linalg.norm(e)
ref=load('ref_stem0.wav'); 
R=np.mean([emb(ref[int(t*16000):int((t+8)*16000)]) for t in range(20,130,8)],axis=0); R/=np.linalg.norm(R)
# Kontrolle: Referenz gegen sich selbst (andere Abschnitte) und V2-Originalsprecher
for p in sys.argv[1:]:
    print(f'{p:40s} Aehnlichkeit {float(emb(load(p))@R):.3f}')
