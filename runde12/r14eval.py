import sys, numpy as np, soundfile as sf, parselmouth, subprocess
def cut_count(a,sr):
    fr=int(.005*sr); db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7)
    idx=np.where(((db[1:]-db[:-1])<-25)&(db[:-1]>-45))[0]; return idx*fr/sr
def lives(a,sr):
    # erste Pause >=0.12 s nach 2 s Sprache: Ende von Satz 1
    fr=int(.01*sr); db=20*np.log10(np.array([np.sqrt((a[i:i+fr]**2).mean()) for i in range(0,len(a)-fr,fr)])+1e-7)
    on=np.argmax(db>-40); thr=db.max()-40; k=on+150
    while k<len(db) and not (db[k:k+12]<thr).all(): k+=1
    end=k*fr/sr
    snd=parselmouth.Sound(a[:int((end+.05)*sr)],sr); p=snd.to_pitch(time_step=.005)
    f0=p.selected_array['frequency']; t=p.xs(); v=np.where(f0>0)[0]
    # letzter stimmhafter Block vor Ende
    j=v[-1]; i=j
    while i-1 in v: i-=1
    t0,t1=t[i],t[j]; fm=snd.to_formant_burg(time_step=.005,max_number_of_formants=5,maximum_formant=5000)
    def F(n,x): return fm.get_value_at_time(n,x)
    d=t1-t0; s=t0+0.25*d; e=t0+0.55*d  # Vokalkern (nach /l/)
    f1=np.nanmedian([F(1,x) for x in np.linspace(s,e,8)]); f2a=np.nanmedian([F(2,x) for x in np.linspace(s,s+.2*d,4)]); f2b=np.nanmedian([F(2,x) for x in np.linspace(t0+.6*d,t0+.8*d,4)])
    return end,t0,t1,f1,f2a,f2b
if __name__=='__main__':
  for p in sys.argv[1:]:
      subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ac','1','-ar','24000','_e.wav'],check=True)
      a,sr=sf.read('_e.wav',dtype='float32'); c=cut_count(a,sr); L=lives(a,sr)
      print(f'{p:28s} Abbrueche {len(c)} {np.round(c,2).tolist()}  lives-Vokal {L[1]:.2f}-{L[2]:.2f}s F1 {L[3]:.0f} F2 {L[4]:.0f}->{L[5]:.0f}')
