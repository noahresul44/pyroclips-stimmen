# regie.py proj: pro Abschnitt Stimmung -> Tempo, Lage, Lautstaerke, Betonung, Pause davor
import sys, json, subprocess, numpy as np, soundfile as sf
proj=sys.argv[1]; sys.path.insert(0,'.')
C=__import__(proj+'.chunks',fromlist=['C']).C; R=json.load(open(f'{proj}/regie.json'))
M={ # tempo, halbtoene, dB, betonung
 'geheim':(0.96,-0.8,-1.5,1.6), 'spannung':(0.97,-0.5,-1.0,1.8), 'normal':(1.0,0,0,1.8),
 'lustig':(1.05,0.4,0,1.9), 'persoenlich':(1.0,-0.3,-0.5,1.7), 'entschlossen':(1.02,0.2,0.5,1.9),
 'enthuellung':(0.97,0.2,1.0,2.1), 'staunen':(1.0,0.3,0.5,2.0), 'warm':(1.03,0.3,0,1.9)}
best=json.load(open(f'{proj}/best.json'))
def trim(a,sr):
    fr=int(.005*sr); db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7); nz=np.where(db>-60)[0]
    return a[nz[0]*fr:min(len(a),(nz[-1]+1)*fr+int(.02*sr))]
out=[np.zeros(int(.3*24000),np.float32)]; t=.3; marks=[]
for i,(txt,gap) in enumerate(C):
    r=R[str(i)]; tm,sh,gd,k=M[r['m']]
    a,sr=sf.read(f'{proj}/g/'+best[str(i)],dtype='float32'); sf.write('_rg_in.wav',trim(a,sr),sr)
    subprocess.run(['python3','emph3.py','_rg_in.wav','_rg_e.wav',str(k),'3.5','235',str(sh)],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i','_rg_e.wav','-af',f'atempo={tm},volume={gd}dB','-ar','24000','_rg_t.wav'],check=True)
    seg,_=sf.read('_rg_t.wav',dtype='float32')
    pre=r.get('pause',0)
    if pre: out.append(np.zeros(int(pre*sr),np.float32)); t+=pre
    marks.append((round(t,2),r['m'],txt)); out.append(seg); t+=len(seg)/sr
    g=min(gap,r.get('gap',0.48)); out.append(np.zeros(int(g*sr),np.float32)); t+=g
y=np.concatenate(out+[np.zeros(int(.4*24000),np.float32)])
pk=abs(y).max(); y=y/pk*0.95 if pk>0.95 else y
sf.write(f'{proj}/regie.wav',y,24000)
open(f'{proj}/zeiten_regie.txt','w').write('\n'.join(f'{a:7.2f}s  [{m}]  {b}' for a,m,b in marks)); print('Dauer',round(len(y)/24000,1))
