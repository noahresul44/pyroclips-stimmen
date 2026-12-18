# Akustischer Vergleich: F0, Formanten F1-F4, Tempo (Silben/s Sprechzeit), Dynamik, CPPS, HNR, Atemanteil
import sys, numpy as np, soundfile as sf, parselmouth, subprocess
from parselmouth.praat import call
def load(p,t0=0,t1=None):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    return a[int(t0*24000):int(t1*24000) if t1 else None].astype(float)
def meas(p,t0=0,t1=None):
    a=load(p,t0,t1); sr=24000; s=parselmouth.Sound(a,sr)
    pi=s.to_pitch(time_step=.01,pitch_floor=70,pitch_ceiling=400); f0=pi.selected_array['frequency']
    fo=s.to_formant_burg(time_step=.01,max_number_of_formants=5,maximum_formant=5000)
    it=s.to_intensity(time_step=.01); 
    F=[[],[],[],[]]
    for k,t in enumerate(pi.xs()):
        if f0[k]>0 and it.get_value(t)>np.nanpercentile(it.values,60):
            for j in range(4):
                v=fo.get_value_at_time(j+1,t)
                if not np.isnan(v): F[j].append(v)
    fr=int(.01*sr); db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-9); rel=db-np.percentile(db,90)
    speech=(rel>-35).mean()*len(a)/sr
    # Silbenkerne: Intensitaetsspitzen in stimmhaften Bereichen
    iv=it.values[0]; pk=[k for k in range(2,len(iv)-2) if iv[k]==iv[k-2:k+3].max() and iv[k]>np.percentile(iv,35) and iv[k]-min(iv[max(0,k-8):k].min(),iv[k:k+8].min())>2]
    pc=call(call(s,'To PowerCepstrogram',60,0.002,5000,50),'Get CPPS',False,0.01,0.001,60,330,0.05,'Parabolic',0.001,0,'Exponential decay','Robust')
    h=s.to_harmonicity_cc(0.01,75,0.1,1.0).values[0]; h=h[h>-100]
    v=f0[f0>0]; sp=rel[rel>-35]
    pp=call(s,'To PointProcess (periodic, cc)',70,400); jit=call(pp,'Get jitter (local)',0,0,0.0001,0.02,1.3); shim=call([s,pp],'Get shimmer (local)',0,0,0.0001,0.02,1.3,1.6)
    return dict(F0=np.median(v),F0std=(12*np.log2(v/np.median(v))).std(),F1=np.median(F[0]),F2=np.median(F[1]),F3=np.median(F[2]),F4=np.median(F[3]),
                silben_s=len(pk)/speech,crest=np.percentile(sp,95)-np.percentile(sp,10),CPPS=pc,HNR=np.median(h),jitter=jit*100,shimmer=shim*100)
if __name__=='__main__':
    for arg in sys.argv[1:]:
        p,*r=arg.split('@'); t=[float(x) for x in r[0].split('-')] if r else [0,None]
        m=meas(p,*t); print(f'{arg[-26:]:26s} '+' '.join(f'{k} {v:.1f}' if abs(v)>=10 else f'{k} {v:.2f}' for k,v in m.items()),flush=True)
