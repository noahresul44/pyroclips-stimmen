# Hintergrund-Reste entfernen: UVR-Stimmspur, zurueck auf Original-Abtastrate, Pausen digital still, -14 LUFS.
import sys, subprocess, numpy as np, soundfile as sf, sherpa_onnx as s
src,dst=sys.argv[1],sys.argv[2]
a,sr=sf.read(src,dtype='float32'); mono=a if a.ndim==1 else a.mean(1)
sp=s.OfflineSourceSeparation(s.OfflineSourceSeparationConfig(model=s.OfflineSourceSeparationModelConfig(uvr=s.OfflineSourceSeparationUvrModelConfig(model='sep/UVR-MDX-NET-Voc_FT.onnx'),num_threads=4)))
o=sp.process(sr,np.ascontiguousarray(np.stack([mono,mono]))); v=np.array(o.stems[0].data).mean(0)
tmp=dst+'.uvr.wav'; sf.write(tmp,v,o.sample_rate)
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-af',f'aresample={sr}:resampler=soxr',tmp+'.r.wav'],check=True)
v,_=sf.read(tmp+'.r.wav',dtype='float32'); n=min(len(v),len(mono)); v=v[:n]; fr=int(.01*sr)
for i in range(0,n-fr,fr):
    if np.max(np.abs(mono[i:i+fr]))<1e-5: v[i:i+fr]=0
sf.write(tmp,v,sr)
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-af','loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89','-ar',str(sr),dst],check=True)
