import sys, glob, numpy as np, soundfile as sf, parselmouth, subprocess, sherpa_onnx
from r14eval import cut_count
import simlib as sim
def resample_poly(a,u,d):
    sf.write('_rp.wav',a,24000); subprocess.run(['ffmpeg','-v','error','-y','-i','_rp.wav','-ar','16000','_rp16.wav'],check=True); return sf.read('_rp16.wav',dtype='float32')[0]
d='m/sherpa-onnx-whisper-small/'
enc=glob.glob(d+'*encoder.int8.onnx')[0]; dec=glob.glob(d+'*decoder.int8.onnx')[0]; tok=glob.glob(d+'*tokens.txt')[0]
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=enc,decoder=dec,tokens=tok,language='en',task='transcribe')
def asr(a,sr):
    a=np.concatenate([np.zeros(int(.5*sr),np.float32),a,np.zeros(int(1.5*sr),np.float32)])
    b=resample_poly(a,2,3).astype(np.float32); s=R.create_stream(); s.accept_waveform(16000,b); R.decode_stream(s); return s.result.text.strip()
def info(p):
    a,sr=sf.read(p,dtype='float32'); fr=int(.005*sr)
    db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7)
    nz=np.where(db>-60)[0]; last=nz[-1]
    endlvl=db[-3:].max()  # Pegel am Dateiende
    # Ausklang: Zeit von -30 dB bis -55 dB am Ende
    k=last
    while k>0 and db[k]<-30: k-=1
    decay=(last-k)*5
    c=cut_count(a,sr); f=parselmouth.Sound(a.astype(float),sr).to_pitch(time_step=.01,pitch_floor=65,pitch_ceiling=400).selected_array['frequency']; v=f[f>0]
    b=resample_poly(a,2,3).astype(np.float32); F=160; keep=np.concatenate([b[i:i+F] for i in range(0,len(b)-F,F) if 20*np.log10(np.sqrt((b[i:i+F]**2).mean())+1e-7)>-45]); sm=float(sim.emb(keep)@sim.R)
    return dict(n_cut=len(c),cuts=np.round(c,2).tolist(),endlvl=round(float(endlvl)),decay_ms=decay,f0end=round(float(np.median(v[-8:]))),f0med=round(float(np.median(v))),sim=round(sm,3),dur=round(len(a)/sr,2),txt=asr(a,sr))
if __name__=='__main__':
    for p in sys.argv[1:]: print(p.split('/')[-1], info(p),flush=True)
