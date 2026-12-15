import sys, os
sys.argv=['x','0','0']
src=open('haus/autosub.py').read().split("ids=[int(x)")[0]; exec(src)
import numpy as np, soundfile as sf
def make2(t,p,fill,speed,phrep=None):
    c=s.GenerationConfig(); c.reference_audio=P.tolist(); c.reference_sample_rate=PSR; c.reference_text=PT; c.speed=speed; c.num_steps=16
    fl=FILL if fill else ''
    ph_=phfix(t+fl).replace(',','')
    if phrep: ph_=ph_.replace(*phrep)
    c.tokens=[zvlib.ph(PT),[x for x in ph_ if x in zvlib.vocab]]
    a=np.array(zvlib.tts('distill',3.0).generate(t+fl,c).samples,dtype=np.float32)
    b=cut_before_filler(a,24000) if fill else a
    sf.write(p,b if b is not None else np.zeros(100,np.float32),24000)
jobs={'3a':("Or in it.",[(True,1.0,None),(False,0.8,None),(False,0.9,None)]),
      '21b':("Thump.",[(True,1.0,None),(False,0.8,None),(True,0.9,('θˈʌmp','θθˈʌmp'))]),
      '37b':("Ninety-nine.",[(True,1.0,None),(True,0.9,None)])}
for key,(t,modes) in jobs.items():
    done=False
    for r in range(4):
        for mi,(fill,sp,rep) in enumerate(modes):
            p=f'haus/sub/x{key}_{mi}_{r}.wav'
            if not os.path.exists(p): make2(t,p,fill,sp,rep)
            if os.path.getsize(p)<1000: print(key,mi,r,'kein Schnitt',flush=True); continue
            g,sm,desc=ok(p,t)
            if key=='21b' and 'thump' not in desc.lower(): g=False
            print(key,mi,r,'OK' if g else '--',desc,flush=True)
            if g: os.system(f'cp {p} haus/sub/BEST_{key}.wav'); done=True; break
        if done: break
