# Satzmelodie natuerlich verstaerken: Hochpunkte der vorhandenen Melodie werden angehoben (nie abgesenkt),
# PSOLA-Klang wird NUR dort eingeblendet, wo sich die Tonhoehe wirklich aendert; sonst bleibt der Originalklang
# (volle Neusynthese kostete Klarheit). Aufruf: python3 melodie.py in out [k=1.5] [fmax=300]
import sys, numpy as np, soundfile as sf, parselmouth
from parselmouth.praat import call
def apply(a,sr,k=1.5,fmax=300,gain=1.5):
    snd=parselmouth.Sound(a.astype(float),sr); man=call(snd,'To Manipulation',0.01,70,400); pt=call(man,'Extract pitch tier')
    n=call(pt,'Get number of points')
    if n<5: return a
    T=np.array([call(pt,'Get time from index',i+1) for i in range(n)]); F=np.array([call(pt,'Get value at index',i+1) for i in range(n)])
    st=12*np.log2(F); ref=np.array([np.median(st[(T>t-1.25)&(T<t+1.25)]) for t in T])
    d=st-ref; new=st+np.where(d>0,d*(k-1),0); cap=12*np.log2(fmax); hi=new>cap-2; new[hi]=np.minimum(new[hi],cap-2+(new[hi]-cap+2)*0.3); new=np.maximum(new,st)
    call(pt,'Remove points between',0,snd.duration)
    for t,v in zip(T,new): call(pt,'Add point',t,2**(v/12))
    call([pt,man],'Replace pitch tier'); y=np.array(call(man,'Get resynthesis (overlap-add)').values[0])[:len(a)]
    if len(y)<len(a): y=np.pad(y,(0,len(a)-len(y)))
    t=np.arange(len(a))/sr; ch=np.interp(t,T,new-st,left=0,right=0)       # Halbtoene Anhebung
    w=np.clip(ch/0.4,0,1); win=np.hanning(int(.04*sr)); win/=win.sum(); w=np.convolve(w,win,'same')
    out=a*(1-w)+y*w
    g=np.convolve(np.clip(ch/3,0,1)*gain,win,'same'); out=out*10**(g/20)  # leicht lauter, wo die Stimme steigt
    return (out/max(1e-9,np.abs(out).max())*min(np.abs(a).max()*1.05,0.95)).astype(np.float32)
if __name__=='__main__':
    a,sr=sf.read(sys.argv[1],dtype='float32'); k=float(sys.argv[3]) if len(sys.argv)>3 else 1.5; fm=float(sys.argv[4]) if len(sys.argv)>4 else 300
    sf.write(sys.argv[2],apply(a,sr,k,fm),sr)
