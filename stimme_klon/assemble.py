import sys, soundfile as sf, numpy as np, subprocess
D=sys.argv[1]; SR=48000; starts=[0.874,3.150,6.870,10.986,13.485]; ends=[2.956,6.669,10.606,13.020,16.946]
segs=[]
for i in range(1,6):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/p{i}.wav','-ar',str(SR),'-ac','1',f'{D}/q{i}.wav'],check=True)
    a,_=sf.read(f'{D}/q{i}.wav',dtype='float32'); idx=np.where(np.abs(a)>0.01)[0]
    segs.append(a[max(idx[0]-int(.05*SR),0):idx[-1]+int(.08*SR)])
t=0.45; pos=[]
for i,a in enumerate(segs):
    if i>0: t=max(starts[i], pos[-1][1]+(starts[i]-ends[i-1]))
    pos.append((t,t+len(a)/SR)); t+=len(a)/SR
total=max(18.853,pos[-1][1]+1.9); full=np.zeros(int(total*SR),dtype=np.float32)
for (s,e),a in zip(pos,segs): st=int(s*SR); full[st:st+len(a)]+=a
sf.write(f'{D}/raw.wav',full,SR); print(D,[(round(s,2),round(e,2)) for s,e in pos],'total',round(total,2))
