import sys, parselmouth, numpy as np, soundfile as sf, subprocess
from parselmouth.praat import call
src,out,pm,fr,eq=sys.argv[1:6]
s=parselmouth.Sound(src)
r=call(s,"Change gender",75,500,float(fr),float(pm),1.0,1.0)
r=r*0.7 if False else r
r.scale_peak(0.8)
r.save('/tmp/claude-0/s/149637921193/scratchpad/_r6.wav','WAV')
subprocess.run(['ffmpeg','-v','error','-y','-i','_r6.wav','-af',eq+',loudnorm=I=-19.44:TP=-1.5:LRA=11,aresample=48000','-ac','1',out],check=True)
