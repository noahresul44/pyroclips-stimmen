# klar.py in out k r [gain_db]: WORLD-Neusynthese. k = Melodie-Spreizung, r = Rest-Hauchanteil (0..1, kleiner = klarer)
import sys, numpy as np, soundfile as sf, pyworld as pw
inp,out=sys.argv[1],sys.argv[2]; k=float(sys.argv[3]); r=float(sys.argv[4]); G=float(sys.argv[5]) if len(sys.argv)>5 else 3.0
DOWN=float(sys.argv[6]) if len(sys.argv)>6 else 0.8; FLOOR=float(sys.argv[7]) if len(sys.argv)>7 else 108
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
# Kontur glaetten (weniger Jitter = weniger rau), nur innerhalb stimmhafter Abschnitte
def medfilt(x,n):
    h=n//2; p=np.pad(x,h,mode='edge'); return np.array([np.median(p[i:i+n]) for i in range(len(x))])
sm=st.copy(); i=0
while i<len(v):
    if v[i]:
        j=i
        while j<len(v) and v[j]: j+=1
        if j-i>=5: sm[i:j]=np.convolve(medfilt(st[i:j],5),np.ones(3)/3,'same'); sm[i]=st[i]; sm[j-1]=st[j-1]
        i=j
    else: i+=1
st=sm
# nur nach oben spreizen (Akzente), nach unten nicht: tiefe Lagen klingen knarrig
d=st-ref; up=d>0
new=st.copy(); new[v]=ref[v]+np.where(up[v],d[v]*k,d[v]*DOWN)
g=ref-gm; new[v]+=np.where(g[v]>0,g[v]*(k-1)*0.5,0)
# weiche Untergrenze: alles unter FLOOR wird sanft angehoben
fl=12*np.log2(FLOOR); K=3.0; lo=v&(new<fl+K)
new[lo]=fl+K+(new[lo]-fl-K)*0.35
new[v]=np.clip(new[v],fl,12*np.log2(330))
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
