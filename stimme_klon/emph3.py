# emph2.py in out k [gain_db] [fmax]: natuerliche Stimme (kein Vokoder), Betonung nur nach oben per PSOLA, nichts nach unten
import sys, numpy as np, soundfile as sf, parselmouth
from parselmouth.praat import call
inp,out,k=sys.argv[1],sys.argv[2],float(sys.argv[3]); G=float(sys.argv[4]) if len(sys.argv)>4 else 3.0; FMAX=float(sys.argv[5]) if len(sys.argv)>5 else 230; SH=float(sys.argv[6]) if len(sys.argv)>6 else 0.0
a,sr=sf.read(inp,dtype='float64'); snd=parselmouth.Sound(a,sr)
man=call(snd,'To Manipulation',0.01,70,350); pt=call(man,'Extract pitch tier')
n=call(pt,'Get number of points')
T=np.array([call(pt,'Get time from index',i+1) for i in range(n)]); F=np.array([call(pt,'Get value at index',i+1) for i in range(n)])
st=12*np.log2(F); ref=np.array([np.median(st[(T>t-1.25)&(T<t+1.25)]) for t in T])
d=st-ref; new=st+np.where(d>0,d*(k-1),0)
cap=12*np.log2(FMAX); hi=new>cap-2; new[hi]=np.minimum(new[hi],cap-2+(new[hi]-cap+2)*0.3)
new=np.maximum(new,st)+SH  # nie tiefer als vorher, dann Lage verschieben
call(pt,'Remove points between',0,snd.duration)
for t,v in zip(T,new): call(pt,'Add point',t,2**(v/12))
call([pt,man],'Replace pitch tier')
y=call(man,'Get resynthesis (overlap-add)').values[0]
dev=np.interp(np.arange(len(y))/sr,T,np.clip((new-ref)/4,0,1))
w=np.hanning(int(.06*sr)); w/=w.sum(); y=y*10**(np.convolve(G*dev,w,'same')/20)
y=y/max(1e-9,abs(y).max())*min(abs(a).max()*1.05,0.95)
sf.write(out,y.astype(np.float32),sr)
