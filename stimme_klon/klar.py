# klar.py in out k r [gain_db]: WORLD-Neusynthese. k = Melodie-Spreizung, r = Rest-Hauchanteil (0..1, kleiner = klarer)
import sys, numpy as np, soundfile as sf, pyworld as pw
inp,out=sys.argv[1],sys.argv[2]; k=float(sys.argv[3]); r=float(sys.argv[4]); G=float(sys.argv[5]) if len(sys.argv)>5 else 3.0
x,sr=sf.read(inp,dtype='float64')
fp=5.0
f0,t=pw.harvest(x,sr,f0_floor=70,f0_ceil=350,frame_period=fp)
sp=pw.cheaptrick(x,f0,t,sr); ap=pw.d4c(x,f0,t,sr)
v=f0>0; st=np.zeros_like(f0); st[v]=12*np.log2(f0[v])
# lokale Melodie-Referenz (2.5 s) und globale Mitte
idx=np.where(v)[0]; ref=np.zeros_like(st)
for i in idx:
    w=idx[(idx>i-250)&(idx<i+250)]; ref[i]=np.median(st[w])
gm=np.median(st[v])
new=st.copy(); new[v]=gm+(ref[v]-gm)*(1+(k-1)*0.5)+(st[v]-ref[v])*k
new[v]=np.clip(new[v],12*np.log2(75),12*np.log2(330))
f0n=np.where(v,2**(new/12),0)
# Hauch reduzieren: in stimmhaften Frames Aperiodizitaet unter 6 kHz skalieren
fr=np.linspace(0,sr/2,ap.shape[1]); low=fr<6000
vv=v&(ap[:,fr<3000].mean(1)<0.6)  # nur klar stimmhafte Frames, Zischlaute bleiben
apn=ap.copy(); apn[np.ix_(vv,low)]=ap[np.ix_(vv,low)]*r
# Betonung: Frames ueber lokaler Melodie lauter
dev=np.zeros_like(st); dev[v]=np.clip((new[v]-ref[v])/4,0,1)
gdb=np.convolve(G*dev,np.hanning(13)/np.hanning(13).sum(),'same')
spn=sp*(10**(gdb/20))[:,None]**2
y=pw.synthesize(f0n,spn,apn,sr,fp)
y=y/max(1e-9,abs(y).max())*min(abs(x).max()*1.05,0.95)
sf.write(out,y.astype(np.float32),sr)
