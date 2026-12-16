# emph.py in out k [gain_db]: Tonhoehen-Kontur um Faktor k spreizen (PSOLA) + betonte Silben lauter
import sys, numpy as np, soundfile as sf, parselmouth
from parselmouth.praat import call
inp,out,k=sys.argv[1],sys.argv[2],float(sys.argv[3]); G=float(sys.argv[4]) if len(sys.argv)>4 else 2.5
a,sr=sf.read(inp,dtype='float64')
snd=parselmouth.Sound(a,sr)
man=call(snd,'To Manipulation',0.01,70,350)
pt=call(man,'Extract pitch tier')
n=call(pt,'Get number of points')
T=np.array([call(pt,'Get time from index',i+1) for i in range(n)]); F=np.array([call(pt,'Get value at index',i+1) for i in range(n)])
st=12*np.log2(F)
# lokale Referenz: gleitender Median 2.5 s (Satzmelodie bleibt, Akzente werden groesser), plus globale Spreizung schwaecher
ref=np.array([np.median(st[(T>t-1.25)&(T<t+1.25)]) for t in T]); gm=np.median(st)
new=gm+(ref-gm)*(1+(k-1)*0.5)+(st-ref)*k
new=np.clip(new,12*np.log2(75),12*np.log2(330))
call(pt,'Remove points between',0,snd.duration)
for t,v in zip(T,new): call(pt,'Add point',t,2**(v/12))
call([pt,man],'Replace pitch tier')
y=call(man,'Get resynthesis (overlap-add)').values[0]
# Lautstaerke-Betonung: Frames ueber lokaler Melodie lauter
fr=int(.01*sr); g=np.zeros(len(y))
dev=np.interp(np.arange(len(y))/sr,T,np.clip((new-np.interp(T,T,ref))/4,0,1))
gain_db=G*dev
w=np.hanning(int(.06*sr)); w/=w.sum(); gain_db=np.convolve(gain_db,w,'same')
y=y*10**(gain_db/20)
y=y/max(1e-9,abs(y).max())*min(abs(a).max()*1.05,0.95)
sf.write(out,y.astype(np.float32),sr)
